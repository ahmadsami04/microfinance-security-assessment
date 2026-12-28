FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV DATABASE_PATH=/app/data/lending.db

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/
COPY scripts/ ./scripts/

RUN mkdir -p /app/data

EXPOSE 8080

CMD ["sh", "-c", "python -m scripts.generate_sample_data && exec gunicorn --bind 0.0.0.0:8080 --workers 2 app.main:app"]
