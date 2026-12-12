FROM python:3.14-slim

LABEL org.opencontainers.image.source=https://github.com/Hendersor/haunted-house

ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY main.py ./
COPY haunted_house/ haunted_house/

WORKDIR /saves

CMD ["python", "/app/main.py"]

