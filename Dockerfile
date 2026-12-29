FROM python:3.12-slim

WORKDIR /app

ARG APP_VERSION=1.0

ENV APP_ENV=development

RUN echo "Building version: $APP_VERSION"

COPY main.py .

CMD ["python", "main.py"]