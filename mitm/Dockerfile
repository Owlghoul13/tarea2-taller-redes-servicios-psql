FROM python:3.12-slim
RUN apt-get update && apt-get install -y iptables iproute2 tcpdump \
    build-essential libnetfilter-queue-dev && \
    pip install scapy NetfilterQueue psycopg2-binary matplotlib
WORKDIR /work
