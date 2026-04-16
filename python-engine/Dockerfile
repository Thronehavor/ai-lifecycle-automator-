FROM python:3.10-slim

WORKDIR /app

# Install build dependencies for FAISS
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Expose port and run Gunicorn with Uvicorn workers for zero-gravity scaling
EXPOSE 8000
CMD ["gunicorn", "-k", "uvicorn.workers.UvicornWorker", "-w", "4", "main:app", "-b", "0.0.0.0:8000"]
