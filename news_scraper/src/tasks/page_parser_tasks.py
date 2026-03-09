import requests

from src.config.celery_config import celery_app
from src.config.load_env import MAX_RETRIES, DEFAULT_RETRY_DELAY, RATE_LIMIT
from src.logging.logger import logger


@celery_app.task(
    bind=True,
    max_retries=int(MAX_RETRIES),
    default_retry_delay=int(DEFAULT_RETRY_DELAY),
    rate_limit=RATE_LIMIT
)
def parse_page(self, payload: dict):

    try:

        article = payload.get("article")
        url = article.get("link")

        logger.info("Fetching article: %s", url)

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        raw_html = response.text

        article["raw_html"] = raw_html

        logger.info("Successfully fetched page")

        # Later you will publish to parsed_articles queue
        # publisher.publish(article)

        return article

    except Exception as e:

        logger.error("Error fetching page: %s", str(e))
        raise self.retry(exc=e)