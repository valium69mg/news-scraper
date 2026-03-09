# news_fetcher/Dockerfile
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy requirements first for caching
COPY requirements.txt .

# Install dependencies including uvicorn
RUN pip install --no-cache-dir -r requirements.txt

# Copy the source code
COPY src/ ./src/

# Expose FastAPI port
EXPOSE 8000

# Run uvicorn when container starts
CMD ["uvicorn", "src.app:app", "--host", "0.0.0.0", "--port", "8000"]