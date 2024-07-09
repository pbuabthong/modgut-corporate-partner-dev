FROM python:3.11-slim

WORKDIR /app
RUN addgroup python && adduser --gecos "" --disabled-password --uid=9001 --ingroup=python python

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH="." \
    PATH="${PATH}:/home/python/.local/bin"

RUN apt-get update \
    && apt-get install -y \
        curl \
        dumb-init \
        gcc \
        libpq-dev \
        python3-dev \
    && chown -R python:python /app

RUN curl -sSL https://install.python-poetry.org | POETRY_HOME="/home/python/.local" python3 -
ENV PATH="/home/python/.poetry/bin:${PATH}"

COPY --chown=python:python poetry.lock pyproject.toml /app/
RUN poetry config virtualenvs.create false \
    && poetry install --no-interaction --no-ansi

RUN chown python:python /app/
