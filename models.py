from datetime import datetime
from dataclasses import dataclass


# 1:1 translation of podcastindex database scheme
@dataclass
class Podcast:
    id: int
    url: str
    title: str
    lastUpdate: int
    link: str
    lastHttpStatus: int
    dead: int
    contentType: str
    itunesId: int
    originalUrl: str
    itunesAuthor: str
    itunesOwnerName: str
    explicit: int
    imageUrl: str
    itunesType: str
    generator: str
    newestItemPubdate: int
    language: str
    oldestItemPubdate: int
    episodeCount: int
    popularityScore: int
    priority: int
    createdOn: int
    updateFrequency: int
    chash: str
    host: str
    newestEnclosureUrl: str
    podcastGuid: str
    description: str
    category1: str
    category2: str
    category3: str
    category4: str
    category5: str
    category6: str
    category7: str
    category8: str
    category9: str
    category10: str
    newestEnclosureDuration: int

    def categories(self) -> list[str]:
        cs = [
            self.category1,
            self.category2,
            self.category3,
            self.category4,
            self.category5,
            self.category6,
            self.category7,
            self.category8,
            self.category9,
            self.category10,
        ]

        return [c for c in cs if c]


@dataclass
class Episode:
    stream_url: str
    title: str
    description: str
    author: str
    published_date: datetime | None
    duration_secs: int | None
