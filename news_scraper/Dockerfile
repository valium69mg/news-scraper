# news_scraper/Dockerfile
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy requirements first for caching
COPY requirements.txt .

# Install dependencies including uvicorn
RUN pip install --no-cache-dir -r requirements.txt

# Copy the source code
COPY src/ ./src/

ENV PYTHONPATH=/app

CMD ["python", "-m", "src.consumer.rss_consumer"]