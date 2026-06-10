FROM python:3.12-alpine

ENV PYTHONUNBUFFERED=1

RUN apk add --no-cache uv postgresql-client curl

WORKDIR  /app

COPY pyproject.toml uv.lock /app/.
RUN uv sync

COPY app/ ./app/
COPY tests/ ./tests/
COPY entrypoint.sh .
COPY dbfiles/ ./dbfiles/
COPY scripts/ ./scripts/
RUN chmod +x entrypoint.sh

ENTRYPOINT ["sh", "entrypoint.sh"]
