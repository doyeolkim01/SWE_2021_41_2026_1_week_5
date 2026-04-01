FROM ubuntu:22.04

WORKDIR /app

RUN apt-get update && apt-get install -y python3 && apt-get clean

CMD ["python3", "/app/bind_mount/ishappy.py"]