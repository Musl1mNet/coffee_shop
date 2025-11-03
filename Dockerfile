FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /code

RUN apt-get update \
    && apt-get install -y build-essential libpq-dev curl netcat-openbsd gcc

COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chmod +x /code/entrypoints/*.sh
RUN ls -l /code/entrypoints/

ENTRYPOINT ["/code/entrypoints/web-entrypoint.sh"]
