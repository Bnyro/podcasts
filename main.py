from types import TracebackType
from components import episode_row, podcast_row
from starlette.responses import FileResponse

from fasthtml.common import (
    H2,
    H3,
    A,
    Article,
    Button,
    Div,
    Form,
    Input,
    Link,
    P,
    Section,
    Style,
    fast_app,
    serve,
    Audio,
    Fragment,
    Socials,
    Fieldset,
    Favicon,
    Main,
    Footer,
    H1,
    Title,
    Body,
    Span,
    Img,
)
from starlette.exceptions import HTTPException

from database import PAGE_SIZE, Database
from podcast_rss_loader import PodcastRSSLoader

GIT_URL = "https://github.com/Bnyro/podcasts"


# adapted from Titled helper method
def FullPage(title: str = "FastHTML app", *args, cls="container", **kwargs):
    """Add header and footer to page."""
    return Title(title), Body(
        Main(H1(title), *args, cls=cls, **kwargs),
        Footer(
            A(Img(src=public.to(fname="github", ext="svg"), style="height: 1.5rem"), href=GIT_URL),
            Span("AGPL-3.0 ©", style="margin-left: 0.7rem"),
            style="text-align: center",
        ),
    )


def http_exception_handler(_req, exc: Exception):
    # pretty-print HTTP errors with HTML instead of showing just plaintext
    if isinstance(exc, HTTPException):
        return FullPage(f"Status {exc.status_code}", P(f"{exc.detail}"))

    return FullPage("Internal Server Error", P(exc))


exception_handlers = {404: http_exception_handler, 500: http_exception_handler}

style = Style("a { text-decoration: none }")
pico_link = Link(rel="stylesheet", href="https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.pink.min.css")
favicon = Favicon("/public/favicon.png", "/public/favicon.png")


app, rt = fast_app(pico=False, hdrs=(style, pico_link, favicon), exception_handlers=exception_handlers)


@rt("/public/{fname:path}.{ext:static}")
def public(fname: str, ext: str):
    """Serve static files from `./public`."""
    return FileResponse(f'public/{fname}.{ext}')


def search_bar(query: str = ""):
    """Search bar component."""
    return Form(
        Fieldset(Input(type="text", name="q", value=query), Button("Search"), role="group"),
        action=search,
        method="GET",
    )


@rt
def index():
    """Home page."""
    return FullPage("Podcasts", search_bar())


@rt
def search(q: str, page: int = 1):
    """Search page."""
    return FullPage(
        f"Search - {q}",
        search_bar(q),
        Section(hx_swap="innerHTML", hx_trigger="load", hx_get=search_results.to(q=q, page=page)),
    )


@rt
def search_results(q: str, page: int = 1):
    """Partial page to list search results."""
    with Database() as db:
        podcasts = db.search(q, page)
        return Fragment(
            Div(
                A(podcast_row(p, public.to(fname="podcast-placeholder", ext="png")), href=podcast.to(id=p.id))
                for p in podcasts
            ),
            Button(
                "Load more",
                id="load-more",
                hx_target="#load-more",
                hx_swap="outerHTML",
                hx_get=search_results.to(q=q, page=page + 1),
                style="display: block; margin: auto",
            )
            if len(podcasts) == PAGE_SIZE
            # end of pagination reached
            else None,
        )


@rt
def podcast(id: int):
    """Podcast page."""
    with Database() as db:
        podcast = db.get_podcast(id)
        return (
            Socials(title=podcast.title, site_name="", description=podcast.description, image=podcast.imageUrl),
            FullPage(
                podcast.title,
                Div(
                    podcast_row(podcast, public.to(fname="podcast-placeholder", ext="png"), detailed=True),
                    Div(id="player-container"),
                    Section(
                        H2("Episodes"),
                        Div(hx_get=podcast_episodes.to(url=podcast.url), hx_trigger="load", hx_swap="innerHTML"),
                    ),
                ),
            ),
        )


@rt
def player(title: str, url: str):
    """Partial page to load the player."""
    return Article(H3(title), Audio(src=url, controls="", autoplay="", style="width: 100%"))


@rt
def podcast_episodes(url: str):
    """Partial page to load the episodes of a podcast."""
    episodes = PodcastRSSLoader(url).load_feed()
    return Div(episode_row(e, player.to(url=e.stream_url, title=e.title)) for e in episodes)


serve()
