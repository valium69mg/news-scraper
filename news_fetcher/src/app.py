from fastapi import FastAPI
from pydantic import BaseModel
from src.tasks.rss_tasks import fetch_and_publish_rss

app = FastAPI()

class SearchRequest(BaseModel):
    term: str

@app.post("/search")
def search_rss(req: SearchRequest):
    task = fetch_and_publish_rss.delay(req.term)
    return {"message": "Task queued", "task_id": task.id}