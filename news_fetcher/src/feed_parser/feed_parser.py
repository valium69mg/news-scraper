import feedparser
from src.logging.logger import logger


class FeedParserService:

    def parse(self, base_url: str, search_term: str) -> list[dict]:
        url = base_url + search_term.replace(" ", "+")
        logger.info("Starting RSS feed parse: %s", url)

        try:
            feed = feedparser.parse(url)
        except Exception as e:
            logger.error("Failed to fetch or parse RSS feed: %s | Error: %s", url, str(e))
            raise

        if feed.bozo:
            # bozo indicates parsing problem
            logger.warning("Feed parsing detected errors (bozo=True) for %s", url)

        if not feed.entries:
            logger.warning("No entries found in feed: %s", url)
            return []

        articles = []

        for entry in feed.entries:
            try:
                articles.append({
                    "title": entry.get("title"),
                    "link": entry.get("link"),
                    "published": entry.get("published"),
                    "summary": entry.get("summary"),
                })
            except Exception as e:
                logger.warning("Failed to parse entry: %s | Error: %s", entry, str(e))
                continue

        logger.info("Parsed %d articles from feed: %s", len(articles), url)

        return articles