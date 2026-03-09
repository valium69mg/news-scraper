from dotenv import load_dotenv
import os

load_dotenv()

RATE_LIMIT = os.getenv("RATE_LIMIT")
RABBITMQ_URL = os.getenv("RABBITMQ_URL")
ORIGIN_QUEUE_NAME = os.getenv("ORIGIN_QUEUE_NAME")
MAX_RETRIES = os.getenv("MAX_RETRIES")
DEFAULT_RETRY_DELAY = os.getenv("DEFAULT_RETRY_DELAY")
DESTINY_QUEUE_NAME = os.getenv("DESTINY_QUEUE_NAME")