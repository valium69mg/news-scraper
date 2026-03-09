import pika
import json

from src.tasks.page_parser_tasks import parse_page
from src.config.load_env import RABBITMQ_URL, ORIGIN_QUEUE_NAME
from src.logging.logger import logger


class RSSConsumer:

    def __init__(self):
        params = pika.URLParameters(RABBITMQ_URL)

        self.connection = pika.BlockingConnection(params)
        self.channel = self.connection.channel()

        self.channel.queue_declare(queue=ORIGIN_QUEUE_NAME, durable=True)

    def callback(self, ch, method, properties, body):

        try:
            payload = json.loads(body)

            logger.info("Received RSS payload")

            articles = payload.get("articles", [])

            for article in articles:

                task_payload = {
                    "search_term": payload.get("search_term"),
                    "article": article
                }

                parse_page.delay(task_payload)

            logger.info("Queued %d parsing tasks", len(articles))

            ch.basic_ack(delivery_tag=method.delivery_tag)

        except Exception as e:
            logger.error("Consumer error: %s", str(e))
            ch.basic_nack(delivery_tag=method.delivery_tag)

    def start(self):

        logger.info("Waiting for RSS messages...")

        self.channel.basic_consume(
            queue=ORIGIN_QUEUE_NAME,
            on_message_callback=self.callback
        )

        self.channel.start_consuming()


if __name__ == "__main__":
    consumer = RSSConsumer()
    consumer.start()