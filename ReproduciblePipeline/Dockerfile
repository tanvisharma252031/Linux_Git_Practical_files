FROM python:3.12.8-slim

WORKDIR /app

RUN pip install poetry==2.5.2

ENV POETRY_NO_INTERACTION=1
ENV POETRY_VIRTUALENVS_CREATE=false

COPY pyproject.toml poetry.lock ./

RUN poetry install --only main --no-root

COPY app/ ./app/

CMD ["python", "app/main.py"]
