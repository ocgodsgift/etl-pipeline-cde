FROM postgres:13-alpine

COPY init.sql /docker-entrypoint-initdb.d/
COPY data/sample_data.csv /data/