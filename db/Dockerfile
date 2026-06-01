# --- Dockerfile DB ---
FROM postgres:17-alpine

ENV POSTGRES_DB=blog_db
ENV POSTGRES_USER=postgres
ENV POSTGRES_PASSWORD=Samsung$1234

COPY init.sql /docker-entrypoint-initdb.d/

EXPOSE 5432

