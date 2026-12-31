"""Every chapter and project of the Java course, read from ai-java/PLAN.md, which is the one place where they are listed."""

import re

from catalogue import ROOT

FORMS = {"plain Java": "plain Java", "LangChain4j or another usual library": "with a library", "Spring AI": "with Spring AI", "one form": "one form"}
ROW = re.compile(r"^\| `([\w-]+)` \| ([^|]+) \| ([^|]+) \| \[[^\]]+\]\(\.\./([^)]+)\) \|$", re.M)


def chapters():
    """[(folder, title, about, [(project, example, form, the Python project with the theory)])]"""
    text = (ROOT / "ai-java/PLAN.md").read_text()
    out = []
    for part in text.split("\n### ")[1:]:
        title, _, body = part.partition("\n")
        about, folder = re.search(r"^(.+?) Folder `([\w-]+)/`", body, re.M).groups()
        out.append((folder, title, about, ROW.findall(body)))
    return out


def projects():
    """The same tuples as catalogue.projects(): chapter folder, project, chapter title, topic, example, form."""
    for folder, title, _, rows in chapters():
        for name, example, form, _ in rows:
            yield folder, name, title, re.sub(r"-v\d$", "", name), example, form


def theory(folder, name):
    return next(row[3] for f, _, _, rows in chapters() if f == folder for row in rows if row[0] == name)
