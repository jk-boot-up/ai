"""Cleans a pile of web pages, by hand: take the text out, throw away rubbish and repetitions, and black out private things."""

import re
import zlib

PAGES = {
    "bread": "<html><nav>Home | Shop | Login</nav><h1>Bread at home</h1><p>Mix flour, water, salt and yeast in a bowl. Let the dough rest for two hours, "
             "until it has doubled. Then bake it in a very hot oven for forty minutes.</p><footer>Accept cookies</footer></html>",
    "bread copy": "<html><p>Bread at home. Mix flour, water, salt and yeast in a bowl. "
                  "Let the dough rest for two hours, until it has doubled. "
                  "Then bake it in a very hot oven for about forty minutes!</p><p>Share this page</p></html>",
    "bicycle": "<html><script>track(1)</script><p>A bicycle chain needs oil from time to time. Wipe it with a dry cloth first, "
               "and then put one drop on every link. "
               "Turn the pedals, and wipe off what is too much.</p></html>",
    "shouting": "<html><h1>BUY NOW!!! BEST PRICE!!!</h1><p>CHEAP CHEAP CHEAP!!! CLICK HERE!!! WIN $$$ 100% FREE $$$!!! "
                "ORDER TODAY AND GET ONE FOR FREE!!! ONLY FOR YOU AND ONLY FOR A SHORT TIME!!!</p></html>",
    "looping": "<html><p>" + "best shoes cheap shoes " * 25 + "</p></html>",
    "short": "<html><p>Page not found</p></html>",
    "list": "<html><p>a1 | b2 | c3 | 4711 | 0815 | x-99 | 12:30 | 17,5 | #44 | 99/3 | 2:1 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17</p></html>",
    "forum": "<html><p>My tomatoes had brown spots last summer. A neighbour told me to water them only at the roots, and never on the leaves. "
             "It helped! Write to me at anna.berg@example.org or call 0171 2345678 if you want some seeds.</p></html>",
    "german": "<html><p>Der Zug nach Hamburg steht heute auf Gleis sieben. "
              "Bitte achten Sie auf den Abstand zwischen dem Zug und der Kante, "
              "und lassen Sie die Leute zuerst aussteigen.</p></html>",
    "exam": "<html><p>Question seven of the reading exam: "
            "which animal in the story of the lake was the first one to notice that the ice had melted?</p></html>",
}
COMMON = {"the", "and", "a", "of", "to", "in", "is", "it", "for", "on", "that", "was", "with", "me", "at", "one"}
EXAM = "which animal in the story of the lake was the first one to notice that the ice had melted?"


def text_of(page: str) -> str:
    """Throws away programs, menus and everything in angle brackets."""
    page = re.sub(r"<(script|style|nav|footer)>.*?</\1>", " ", page, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", page)).strip()


def words(text: str) -> list[str]:
    return re.findall(r"[a-zäöüß]+", text.lower())


def complaint(text: str) -> str | None:
    """The first reason to throw a text away, or None if it is good."""
    w = words(text)
    if len(w) < 15:
        return "too short, or hardly any words"
    if sum(c.isupper() for c in text) > 0.3 * sum(c.isalpha() for c in text):
        return "it shouts"
    if len(zlib.compress(text.encode())) < 0.35 * len(text):
        return "always the same"                          # what can be packed very small says little
    if sum(x in COMMON for x in w) < 0.15 * len(w):
        return "another language, or no sentences"
    return None


def pieces(text: str, n: int = 4) -> set[tuple[str, ...]]:
    """All groups of four words in a row."""
    w = words(text)
    return {tuple(w[i : i + n]) for i in range(len(w) - n + 1)}


def alike(a: str, b: str) -> float:
    """The share of word groups that both have in common."""
    p, q = pieces(a), pieces(b)
    return len(p & q) / max(len(p | q), 1)


def without_private(text: str) -> str:
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]*\w", "[mail]", text)
    return re.sub(r"\b\d[\d /-]{6,}\d\b", "[phone]", text)


def clean(pages: dict[str, str], secret: list[str], too_alike: float = 0.5) -> tuple[dict[str, str], dict[str, str]]:
    """The whole washing line. Returns what is good, and why the others were thrown away."""
    good: dict[str, str] = {}
    away: dict[str, str] = {}
    for name, page in pages.items():
        t = text_of(page)
        why = complaint(t)
        if not why and any(len(pieces(t) & pieces(s)) > 3 for s in secret):
            why = "it gives the exam away"
        if not why:
            twin = next((n for n, g in good.items() if alike(t, g) > too_alike), None)
            why = f"almost the same as {twin}" if twin else None
        if why:
            away[name] = why
        else:
            good[name] = without_private(t)
    return good, away
