from generator_factory import ConcreteGeneratorFactory, generate_and_export_all_events
from generator_config import OutputMode, GeneratorConfig
import pathlib
import time
import random
import os
from dotenv import load_dotenv

load_dotenv()

KAFKA_BROKER_LOCALHOST = os.environ.get("KAFKA_BROKER_LOCALHOST")
KAFKA_TOPIC_NAME = os.environ.get("TOPIC_NAME")
if __name__ == "__main__":
    csv_config = GeneratorConfig(
    output_mode=OutputMode.CSV,
    csv_export_folder=pathlib.Path("../../e-commerce-user-events")
)
    kafka_config = GeneratorConfig(
        output_mode=OutputMode.KAFKA,
        kafka_bootstrap_servers=KAFKA_BROKER_LOCALHOST,
        kafka_topic=KAFKA_TOPIC_NAME
    )
    factory = ConcreteGeneratorFactory(kafka_config)

    while True:        
        generate_and_export_all_events(factory)

        time.sleep(float(random.uniform(0, 4)))
    
