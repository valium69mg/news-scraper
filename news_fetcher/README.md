# Project for Scrapping Google News

## 1.- Activate the environment

```bash
.\venv\Scripts\activate
```

## 2.- Install requirements

```bash
pip install -r requirements.txt
```

## 3.- Run the program

```py
uvicorn src.app:app --reload --host 0.0.0.0 --port 8000
```

## 4.- Run celery workers

```py
celery -A src.config.celery_config.celery_app worker --loglevel=info --concurrency=1
```
