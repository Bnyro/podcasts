from string_utils import parse_duration
from time import mktime
from datetime import datetime
import typing as t

from feedparser.util import FeedParserDict
import feedparser
from models import Episode


class PodcastRSSLoader:
    feed_url: str

    def __init__(self, feed_url: str):
        self.feed_url = feed_url

    def _to_episode(self, entry: dict[str, t.Any]) -> Episode:
        published_date = None
        if entry.get("published_parsed"):
            published_date = datetime.fromtimestamp(mktime(entry["published_parsed"]))

        return Episode(
            stream_url=entry["enclosures"][0]["href"],
            title=entry["title"],
            description=entry.get("description", ""),
            author=entry.get("author", ""),
            published_date=published_date,
            duration_secs=parse_duration(entry.get("duration") or entry.get("itunes_duration")),
        )

    def load_feed(self) -> list[Episode]:
        doc: FeedParserDict = feedparser.parse(self.feed_url)
        return [self._to_episode(entry) for entry in doc.entries]
