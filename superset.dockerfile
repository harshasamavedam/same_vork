FROM apache/superset:latest
USER root
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        && apt-get clean && \
    rm -rf /var/lib/apt/lists/*

RUN uv pip install --no-cache-dir psycopg2-binary openpyxl

USER superset

# CMD ["/app/docker-entrypoint.sh"]