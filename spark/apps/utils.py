from pyspark.sql import SparkSession
import pyspark.sql.functions as F
import psycopg2
from psycopg2.extras import execute_values

def createSparkSession(appName):
    spark = SparkSession.builder.appName(appName)\
    .config("spark.jars", "/opt/real-time-spark/spark/resources/postgresql-42.7.2.jar") \
    .config("spark.driver.extraClassPath", "/opt/real-time-spark/spark/resources/postgresql-42.7.2.jar") \
    .config("spark.executor.extraClassPath", "/opt/real-time-spark/spark/resources/postgresql-42.7.2.jar") \
    .getOrCreate()

    return spark

def subscribe_csv_stream(spark, schema, file_dir):
    df = spark \
    .readStream \
    .option("header", "true") \
    .option("maxFilesPerTrigger", 10) \
    .schema(schema) \
    .csv(file_dir)

    return df


def transform_data(df, event_type):
    if event_type == "purchase":
        df = df.withColumn("date_purchased", 
                                                        F.to_timestamp(F.col("date_purchased"), "dd-MM-yyyy, HH:mm:ss"))
        df = df.withColumnRenamed("date_purchased", "event_date")
    else:
        df = df.withColumn("date_viewed", 
                                                        F.to_timestamp(F.col("date_viewed"), "dd-MM-yyyy, HH:mm:ss"))
        df = df.withColumnRenamed("date_viewed", "event_date")
        df = df.withColumn("quantity", F.lit(None))
    df = df.withColumn("customer_name", 
                                                        F.concat(F.col("customer_surname"), F.lit(" "), F.col("customer_firstname")))
    df = df.drop('customer_surname', 'customer_firstname')

    df = df.select("event_type", "product_name", "unit_price", "customer_name", "event_date", "quantity")

    return df

def write_to_postgres(batch_df, batch_id, output_sink):
    batch_df.write.jdbc(
        url=output_sink.get('url'),
        table="event_log",
        mode="append",
        properties=output_sink.get('properties')
    )

def write_to_postgres_2(batch_df, batch_id, output_sink):
    """
    Write batch to Postgres using UPSERT (ON CONFLICT DO UPDATE)
    """

    # Convert Spark DataFrame to Pandas for efficient batch insert
    pdf = batch_df.toPandas()

    # Connection parameters
    conn = psycopg2.connect(
        dbname=output_sink['dbname'],
        user=output_sink['properties']['user'],
        password=output_sink['properties']['password'],
        host="postgres_db",
        port=output_sink.get('port', 5432)
    )
    cursor = conn.cursor()

    # Example: assume table 'event_log' has a primary key on ('event_type', 'product_name', 'customer_name', 'event_date')
    insert_query = """
        INSERT INTO event_log (event_type, product_name, unit_price, customer_name, event_date, quantity)
        VALUES %s
        ON CONFLICT (event_type, product_name, customer_name, event_date, quantity) 
        DO UPDATE SET
            unit_price = EXCLUDED.unit_price,
            quantity = EXCLUDED.quantity,
            event_date = EXCLUDED.event_date
    """

    # Convert DataFrame rows to list of tuples
    values = [tuple(x) for x in pdf.to_numpy()]

    # Execute batch upsert
    execute_values(cursor, insert_query, values)
    conn.commit()
    cursor.close()
    conn.close()

def writeStream(df, output_sink):
    query = df.writeStream \
    .foreachBatch(lambda batch_df, batch_id: write_to_postgres_2(batch_df, batch_id, output_sink)) \
    .outputMode("append") \
    .trigger(processingTime="5 seconds") \
    .option("checkpointLocation", "/opt/real-time-spark/tmp/checkpoints") \
    .start()

    return query