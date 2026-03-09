from celery import Celery
from dotenv import load_dotenv
import os

load_dotenv()

REDIS_BROKER_URL = os.getenv("REDIS_BROKER_URL")
REDIS_BACKEND_URL = os.getenv("REDIS_BACKEND_URL")

celery_app = Celery(
    "page_parser_tasks",
    broker=REDIS_BROKER_URL,
    backend=REDIS_BACKEND_URL,
    include=["src.tasks.page_parser_tasks"]
)