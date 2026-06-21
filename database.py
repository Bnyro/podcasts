# Database preprocessing (source: https://forum.xojo.com/t/sqlite-fts5-how-to-stay-in-sync-virtual-table-with-the-database/55938/5)
# Useful FTS5 info: https://sqlite.org/fts5.html
#
# - CREATE VIRTUAL TABLE podcastsFTS USING FTS5(id UNINDEXED, title, description, itunesAuthor);
# - INSERT INTO podcastsFTS(id, title, description, itunesAuthor) SELECT id, title, description, itunesAuthor FROM podcasts;
# - SELECT *, rank FROM podcastsFTS(query, 'bm25(0, 1, 0.5, 0.7)') ORDER BY RANK LIMIT 10; (ranks description < author < title)


from models import Podcast
import sqlite3


DATABASE_PATH = "podcastindex_feeds.db"
PAGE_SIZE = 10


class Database:
    def __enter__(self) -> "Database":
        self.con = sqlite3.connect(DATABASE_PATH)
        return self

    def __exit__(self, _exception_type, _exception_value, _exception_traceback):
        self.con.close()  # ty:ignore[unresolved-attribute]
        self.con = None

    def _fix_podcast(self, podcast: Podcast) -> Podcast:
        # placeholder from podcast index
        if podcast.imageUrl == "/images/frontend/feed-banner.png":
            podcast.imageUrl = ""

        return podcast

    def search(self, query: str, page: int) -> list[Podcast]:
        # Search podcasts using FTS5 (https://sqlite.org/fts5.html) and rank the results using BM25
        # Ranking: Title > Author > Description - additionally take popularity score into account
        cur = self.con.cursor().execute(  # ty:ignore[unresolved-attribute]
            "SELECT podcasts.* FROM podcastsFTS(:query, 'bm25(0, 1, 0.5, 0.7)') JOIN podcasts ON podcasts.id = podcastsFTS.id ORDER BY RANK - popularityScore LIMIT :page_size OFFSET :offset",
            {"query": query, "offset": (page - 1) * PAGE_SIZE, "page_size": PAGE_SIZE},
        )

        return [self._fix_podcast(Podcast(*p)) for p in cur.fetchall()]

    def get_podcast(self, id: int) -> Podcast:
        cur = self.con.cursor().execute(  # ty:ignore[unresolved-attribute]
            "SELECT * FROM podcasts WHERE id = :id", {"id": id}
        )
        p = cur.fetchone()
        if not p:
            raise ValueError(f"unknown podcast id: {id}")

        return Podcast(*p)
