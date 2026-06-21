# Podcasts
This is an alternative frontend for the data from <https://podcastindex.org>.

## Installation
The only current installation method is to use Docker Compose.

```sh
docker compose up
```

## Development
The app is built using [FastHTML](https://fastht.ml), [HTMX](https://htmx.org) and [PicoCSS](https://picocss.com).

### Preparing the Database
- Download the SQLite database from <https://podcastindex.org> and decompress it into `podcastindex_feeds.db`.
- Run the script for generating the fulltext search index: `./generate_db_index.sh`.

### Running
The recommended way is to use [uv](https://docs.astral.sh/uv/).

Once you installed it, simply run
```sh
uv sync
```
to download all Python dependencies.

Then, you can start the app in hot reload mode:
```sh
uv run main.py
```
