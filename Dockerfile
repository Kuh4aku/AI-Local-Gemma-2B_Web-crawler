FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /app/db /app/pipelines /app/templates

EXPOSE 8001
# Perintah default (akan ditimpa oleh docker-compose untuk mode dev)
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8001", "--reload"]