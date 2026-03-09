import pika
import json
from src.logging.logger import logger
from src.config.load_env import RABBITMQ_URL, QUEUE_NAME

class RabbitMQPublisher:
    def __init__(self, url=RABBITMQ_URL, queue=QUEUE_NAME):
        self.queue = queue
        params = pika.URLParameters(url)
        self.connection = pika.BlockingConnection(params)
        self.channel = self.connection.channel()
        self.channel.queue_declare(queue=self.queue, durable=True)

    def publish(self, message: dict):
        body = json.dumps(message)
        self.channel.basic_publish(
            exchange='',
            routing_key=self.queue,
            body=body,
            properties=pika.BasicProperties(
                delivery_mode=2  # make message persistent
            )
        )
        logger.info("Published message to queue %s", self.queue)

    def close(self):
        self.connection.close()