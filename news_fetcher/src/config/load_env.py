from dotenv import load_dotenv
import os

load_dotenv()

GOOGLE_URL = os.getenv("GOOGLE_URL")
RATE_LIMIT = os.getenv("RATE_LIMIT")
RABBITMQ_URL = os.getenv("RABBITMQ_URL")
QUEUE_NAME = os.getenv("QUEUE_NAME")
MAX_RETRIES = os.getenv("MAX_RETRIES")
DEFAULT_RETRY_DELAY = os.getenv("DEFAULT_RETRY_DELAY")