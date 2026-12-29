FROM python:3.12-slim

WORKDIR /app

COPY data.tar.gz /copied/

ADD data.tar.gz /extracted/

CMD ["bash"]