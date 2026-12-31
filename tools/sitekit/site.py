#!/usr/bin/env python3
"""Builds the website's front page, index.html, from SPEC.md and the projects that are in this repository.

    python3 tools/sitekit/site.py            write index.html
    python3 tools/sitekit/site.py check      only say whether index.html is up to date, and whether something is missing

A project has a card as soon as its folder has a README.md. Everything else in SPEC.md is shown as planned.
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
GITHUB = "https://github.com/jk-boot-up/ai"
COURSES = [("ai-python", "Python"), ("ai-java", "Java")]
TOPIC = re.compile(r"^\| `(\d\d-[a-z0-9-]+)` \| ([^|]+) \| ([^|]+) \|$", re.M)
e = html.escape


def plain(text):
    return re.sub(r"\*\*|`", "", re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", " ".join(text.split())))


def readable(slug):
    words = re.sub(r"^\d+-", "", slug).replace("-", " ")
    return words[0].upper() + words[1:]


def chapters():
    """Section 14 of SPEC.md: number, title, one sentence, folder and topics of each chapter."""
    text = (ROOT / "SPEC.md").read_text(encoding="utf-8")
    topics = re.split(r"^## .*All topics.*$", text, flags=re.M)[1]
    topics = re.split(r"^## ", topics, flags=re.M)[0]
    result = []
    for part in re.split(r"^### ", topics, flags=re.M)[1:]:
        title, _, body = part.partition("\n")
        folder = re.search(r"Folder `([^`/]+)/`", body)
        if folder:
            about = plain(body.strip().split("\n\n")[0]).partition(" Folder ")[0]
            result.append((re.sub(r"^\d+\. ", "", title.strip()), about, folder.group(1), TOPIC.findall(body)))
    planned = re.search(r"\*\*All\*\* \| \*\*(\d+)\*\* \| \*\*(\d+)\*\*", text)
    goal = plain(re.search(r"\*\*The goal:\*\* (.+?)\n\n", text, re.S).group(1))
    return result, int(planned.group(1)), int(planned.group(2)), goal[0].upper() + goal[1:]


def projects(folder):
    """The projects of one chapter, in every language."""
    return [(p.parent.relative_to(ROOT).as_posix(), language) for course, language in COURSES
            for p in sorted((ROOT / course / folder).glob("*/README.md"))]


def card(path, language, examples):
    text = re.sub(r"```.*?```", "", (ROOT / path / "README.md").read_text(encoding="utf-8"), flags=re.S)
    name = path.rpartition("/")[2]
    title = plain(text.strip().splitlines()[0].lstrip("# "))
    idea = next((p for p in text.split("\n\n")[1:] if p.strip() and p.strip()[0] not in "#|>!-<["), "")
    example = examples.get(re.sub(r"-v\d+$", "", name), "")
    links = []
    if (ROOT / path / "docs/animation.html").exists():
        links.append('<a class="go" href="%s/docs/animation.html" aria-label="Watch %s">▶ Watch</a>' % (path, e(title)))
    links.append('<a href="%s/tree/main/%s" aria-label="Code of %s">Code</a>' % (GITHUB, path, e(title)))
    return '<article class="card"><h3>%s</h3><p>%s</p>%s<p class="kind">%s</p><div class="links">%s</div></article>' % (
        e(title), e(plain(idea)), '<p class="scene">%s</p>' % e(example) if example else "", language, "".join(links))


def build():
    parts, topics, planned, goal = chapters()
    ready, plan, paths = [], [], []
    for title, about, folder, rows in parts:
        examples = {slug: example for slug, example, _ in rows}
        here = projects(folder)
        done = {re.sub(r"-v\d+$", "", p.rpartition("/")[2]) for p, _ in here}
        paths += [p for p, _ in here]
        if here:
            ready.append('<section class="cat"><h2>%s</h2><p class="sub">%s</p><div class="cards">%s</div></section>' % (
                e(title), e(about), "\n".join(card(p, language, examples) for p, language in here)))
        items = "".join('<li>%s%s: <span>%s</span></li>' % (e(readable(slug)), " (ready)" if slug in done else "", e(example)) for slug, example, _ in rows)
        plan.append('<details><summary>%s</summary><p>%s</p><ul>%s</ul></details>' % (e(title), e(about), items))
    if paths:
        state = "The course is still growing: %d of about %d planned projects are ready." % (len(paths), planned)
        if len(paths) >= planned:
            state = "The course in Python is complete: all %d projects are ready." % len(paths)
        found = ('<h2>Ready now</h2>\n<label for="find" class="sub">Find a project</label>\n<input id="find" type="search" autocomplete="off">\n'
                 '<p id="none" role="status" hidden>Nothing found. Try a shorter word.</p>\n' + "\n".join(ready))
    else:
        state = "The course is just beginning: no project is ready yet. This page shows the plan, and each project appears here when it is finished."
        found = ""
    page = (pathlib.Path(__file__).parent / "template.html").read_text(encoding="utf-8")
    for key, value in {"__STATE__": e(state), "__GOAL__": e(goal), "__CHAPTERS__": str(len(parts)), "__TOPICS__": str(topics),
                       "__GITHUB__": GITHUB, "__READY__": found, "__PLAN__": "\n".join(plan)}.items():
        page = page.replace(key, value)
    return page, paths, sum(len(rows) for *_, rows in parts), topics


def main():
    page, paths, listed, topics = build()
    there = {p.parent.relative_to(ROOT).as_posix() for course, _ in COURSES for p in ROOT.glob(course + "/[0-9][0-9]-*/[0-9][0-9]-*/README.md")}
    problems = ["its chapter is not in SPEC.md: " + p for p in sorted(there - set(paths))]
    if listed != topics:
        problems.append("SPEC.md promises %d topics, but its tables have %d" % (topics, listed))
    problems += ["a link of the front page leads nowhere: " + h for h in sorted(set(re.findall(r'href="([^"#:]+)"', page))) if not (ROOT / h).exists()]
    out = ROOT / "index.html"
    if sys.argv[1:] == ["check"]:
        if not out.exists() or out.read_text(encoding="utf-8") != page:
            problems.append("index.html is old: run python3 tools/sitekit/site.py")
    else:
        out.write_text(page, encoding="utf-8")
    print("\n".join(problems) or "%d projects ready, %d topics planned, all listed" % (len(paths), topics))
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
