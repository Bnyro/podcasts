FROM ghcr.io/astral-sh/uv:alpine
COPY . .


# install system dependencies
RUN apk add curl sqlite \
  # install python dependencies
  && uv sync

# download database from podcastindex.org, unextract to "podcastindex_feeds.db"
RUN curl -O https://public.podcastindex.org/podcastindex_feeds.db.tgz -H "User-Agent: podcast-lister/0.1.0" \
  && tar xvf podcastindex_feeds.db.tgz \
  && rm podcastindex_feeds.db.tgz \
  # create SQLite FTS5 virtual table for faster text search
  && ./generate_db_index.sh


CMD ["uv", "run", "uvicorn", "main:app", "--host", "0.0.0.0"]
EXPOSE 8000
