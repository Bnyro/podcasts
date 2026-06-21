from typing import Iterable, TypeVar
from io import StringIO
from html.parser import HTMLParser


def parse_duration(duration: str | None) -> int | None:
    """Parse a given duration string into its seconds."""
    if not duration:
        return None
    if ":" not in duration:
        return int(duration)

    mul_factors = [1, 60, 60 * 60, 60 * 60 * 24]
    parts_asc = reversed([p for p in duration.split(":")])
    return sum(int(p) * mul_factors[i] for i, p in enumerate(parts_asc))


T = TypeVar("T")


def intersperse_non_null(iterable: Iterable[T], delimiter: T) -> Iterable[T]:
    """
    E.g. intersperse(["a", "b", "c"], "-") = ["a", "-", "b", "-", "c"]
    """
    try:
        it = iter(iterable)
        first_el = next(it)
        while first_el is None:
            first_el = next(it)
        yield first_el

        for el in it:
            if el is None:
                continue

            yield delimiter
            yield el
    except StopIteration:
        return


# Source - https://stackoverflow.com/a/925630
class MLStripper(HTMLParser):
    def __init__(self):
        super().__init__()
        self.reset()
        self.strict = False
        self.convert_charrefs = True
        self.text = StringIO()

    def handle_data(self, data):
        self.text.write(data)

    def get_data(self):
        return self.text.getvalue()


def strip_tags(html: str) -> str:
    """Remove all HTML tags, only retain the text."""
    s = MLStripper()
    s.feed(html)
    return s.get_data()
