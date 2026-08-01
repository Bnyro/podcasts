FROM ghcr.io/astral-sh/uv:alpine
COPY . .


# install system dependencies
RUN apk add curl sqlite \
  # install python dependencies
  && uv sync

# download database from podcastindex.org, unextract to "podcastindex_feeds.db"
ADD --unpack=true https://public.podcastindex.org/podcastindex_feeds.db.tgz podcastindex_feeds.db
# create SQLite FTS5 virtual table for faster text search
RUN ./generate_db_index.sh


CMD ["uv", "run", "uvicorn", "main:app", "--host", "0.0.0.0"]
EXPOSE 8000
