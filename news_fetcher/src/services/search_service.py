from src.feed_parser.feed_parser import FeedParserService
from src.queue.rabbitmq_publisher import RabbitMQPublisher
from src.config.load_env import GOOGLE_URL
from src.logging.logger import logger

class SearchService:
    def __init__(self, publisher: RabbitMQPublisher, base_url: str = GOOGLE_URL):
        self.publisher = publisher
        self.base_url = base_url
        self.parser = FeedParserService()

    def search_and_publish(self, term: str) -> dict:
        """
        Search the RSS feed for a term, and publish results to RabbitMQ.
        Returns a summary dictionary.
        """
        try:
            articles = self.parser.parse(self.base_url, term)

            if not articles:
                logger.info("No articles found for term: %s", term)
                return {"message": "No articles found", "count": 0}

            payload = {"search_term": term, "articles": articles}
            self.publisher.publish(payload)

            logger.info("Published %d articles to queue for term: %s", len(articles), term)
            return {"message": f"Published {len(articles)} articles to queue", "count": len(articles)}

        except Exception as e:
            logger.error("Search and publish failed for term %s: %s", term, str(e))
            return {"message": "Error occurred", "error": str(e)}