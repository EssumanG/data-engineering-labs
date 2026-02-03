FROM apache/spark:3.5.8-scala2.12-java11-python3-r-ubuntu


USER root
RUN apt-get update && apt-get install -y python3 python3-pip pandas


ENV SPARK_HOME=/opt/spark
ENV PATH=$SPARK_HOME/bin:$PATH

WORKDIR /app