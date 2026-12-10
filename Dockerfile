FROM python:3.14-slim

ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY main.py ./
COPY haunted_house/ haunted_house/

WORKDIR /saves

CMD ["python", "/app/main.py"]

