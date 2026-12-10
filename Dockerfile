FROM python:3.14-slim

WORKDIR /app

COPY main.py ./
COPY haunted_house/ haunted_house/

CMD ["python", "main.py"]

