FROM python:3.11-slim AS builder

ENV POETRY_VERSION=1.8.3
ENV POETRY_HOME="/opt/poetry"
ENV PATH="$POETRY_HOME/bin:$PATH"
ENV POETRY_VIRTUALENVS_CREATE=false

RUN apt-get update && apt-get install -y curl && \
    curl -sSL https://install.python-poetry.org | python3 - && \
    poetry --version

WORKDIR /app
COPY pyproject.toml poetry.lock ./

RUN poetry install
FROM python:3.11-slim
COPY --from=builder /app /app

RUN pip install fastapi && pip install uvicorn
WORKDIR /app
COPY ./src ./src

EXPOSE 8000
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]

