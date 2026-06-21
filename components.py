from datetime import timedelta
from string_utils import strip_tags, intersperse_non_null
from models import Episode, Podcast
from fasthtml.common import *


def episode_row(e: Episode, player_url: str):
    return Article(
        Div(
            Hgroup(
                H3(strip_tags(e.title)),
                P(
                    intersperse_non_null(
                        [
                            Time(e.published_date.strftime("%B %d, %Y"), datetime=e.published_date.strftime("%Y-%m-%d"))
                            if e.published_date
                            else None,
                            "Duration: " + str(timedelta(seconds=e.duration_secs)) if e.duration_secs else None,
                        ],
                        Span(" - "),
                    )
                ),
            ),
            P(strip_tags(e.description)),
        ),
        Div(
            Button(
                "Play",
                hx_get=player_url,
                hx_swap="innerHTML",
                hx_target="#player-container",
            ),
            A("Download", role="button", href=e.stream_url),
            style="display: flex; gap: 1rem",
        ),
    )


def podcast_row(p: Podcast, fallback_image: str, detailed: bool = False):
    categories = p.categories()
    return Article(
        Img(
            src=p.imageUrl if p.imageUrl else fallback_image,
            alt=p.title,
            style="max-width: 20%; object-fit: contain;",
        ),
        Div(
            Hgroup(
                H3(strip_tags(p.title)),
                P(
                    intersperse_non_null(
                        [
                            strip_tags(p.itunesAuthor) if p.itunesAuthor else None,
                            ", ".join(categories) if categories else None,
                        ],
                        Span(" - "),
                    )
                ),
            ),
            P(strip_tags(p.description)),
            style="flex-grow: 1",
        ),
        A("View RSS", role="button", href=p.url) if detailed else None,
        style="display: flex; gap: 1rem; align-items: flex-start;",
    )
