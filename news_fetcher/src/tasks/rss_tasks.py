from src.config.celery_config import celery_app
from src.feed_parser.feed_parser import FeedParserService
from src.queue.rabbitmq_publisher import RabbitMQPublisher
from src.config.load_env import GOOGLE_URL, MAX_RETRIES, DEFAULT_RETRY_DELAY, RATE_LIMIT
from src.logging.logger import logger

@celery_app.task(bind=True, max_retries=int(MAX_RETRIES), default_retry_delay=int(DEFAULT_RETRY_DELAY), rate_limit=RATE_LIMIT)
def fetch_and_publish_rss(self, term: str):
    from src.queue.rabbitmq_publisher import RabbitMQPublisher
    from src.feed_parser.feed_parser import FeedParserService
    from src.logging.logger import logger
    parser = FeedParserService()

    try:
        logger.info("Fetching RSS for term: %s", term)
        articles = parser.parse(GOOGLE_URL, term)
        if not articles:
            logger.warning("No articles found for term: %s", term)
            return {"term": term, "count": 0}

        payload = {"search_term": term, "articles": articles}

        # Open connection just for this publish
        publisher = RabbitMQPublisher()
        try:
            publisher.publish(payload)
        finally:
            publisher.close()  # close immediately

        logger.info("Published %d articles for term: %s", len(articles), term)
        return {"term": term, "count": len(articles)}

    except Exception as e:
        logger.error("Error fetching RSS for term %s: %s", term, str(e))
        raise self.retry(exc=e)