"""Writes docs/how-to-run.md, .html and .pdf of a project: every step from an empty computer to the finished result.

All three say the same. The HTML is made from the same parts as the Markdown, and the PDF is printed from the HTML by Chrome or Chromium.
"""

import contextlib
import fcntl
import os
import re
import shutil
import signal
import subprocess
import tempfile
import time
from html import escape
from pathlib import Path

REPO = "https://github.com/jk-boot-up/ai.git"
BRANCH = "draft"                           # where the finished projects are; empty when they are on the main branch
BROWSERS = ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium", "google-chrome", "chromium", "chromium-browser")
STYLE = """
:root { color-scheme: light dark; --bg: #fff; --text: #1e293b; --soft: #475569; --line: #cbd5e1; --box: #f1f5f9; --link: #0369a1; }
@media (prefers-color-scheme: dark) { :root { --bg: #0f172a; --text: #e2e8f0; --soft: #94a3b8; --line: #334155; --box: #1e293b; --link: #38bdf8; } }
@page { size: A4; margin: 17mm 16mm; }
body { margin: 0; background: var(--bg); color: var(--text); font: 16px/1.55 system-ui, sans-serif; }
main { max-width: 46rem; margin: 0 auto; padding: 2rem 1.25rem 4rem; }
h1 { font-size: 1.8rem; line-height: 1.2; margin: 0 0 .4rem; } h2 { font-size: 1.2rem; margin: 1.7rem 0 .4rem; break-after: avoid; }
p, li { overflow-wrap: anywhere; } a { color: var(--link); }
pre { background: var(--box); border: 1px solid var(--line); border-radius: 6px; padding: .7rem .9rem; font-size: .84rem; line-height: 1.45; white-space: pre-wrap; overflow-wrap: anywhere; break-inside: avoid; }
code { font-family: ui-monospace, Menlo, Consolas, monospace; } p code, li code, td code { background: var(--box); padding: .1em .3em; border-radius: 4px; font-size: .9em; }
table { border-collapse: collapse; width: 100%; font-size: .93rem; } th, td { border: 1px solid var(--line); padding: .4rem .55rem; text-align: left; vertical-align: top; } tr { break-inside: avoid; }
blockquote { margin: 1rem 0; padding: .6rem 1rem; border: 1px solid var(--line); border-radius: 6px; background: var(--box); }
@media print { body { font-family: Helvetica, Arial, sans-serif; font-size: 11pt; } code, pre { font-family: Courier, monospace; } :root { color-scheme: light; --bg: #fff; --text: #1e293b; --soft: #475569; --line: #cbd5e1; --box: #f1f5f9; --link: #0369a1; } main { padding: 0; } }
"""


def parts(folder, m, printed, chapter_number):
    """The document as a list of (kind, content): h, p, code, out, table, list, note."""
    deep = chapter_number >= 5 or getattr(m, "DEEP", False)
    where = "%s/%s/%s" % (folder.parent.parent.name, folder.parent.name, folder.name)
    bigger, before = getattr(m, "BIGGER", None), getattr(m, "BEFORE", [])
    out, count = [], [0]

    def head(text):
        count[0] += 1
        out.append(("h", "%d. %s" % (count[0], text)))

    out.append(("p", "This page leads you from an empty computer to the finished result. If you have run another project of this course before, go straight to the step \"Go to the project\"."))
    if bigger:
        out.append(("note", "**Needs a bigger machine.** " + " ".join(bigger.split()) + " On a small computer, the commands below still work and show the part that fits."))
    head("What you need")
    out.append(("list", ["A computer with macOS or Linux. On Windows, use WSL, or the commands at the end of this page.",
                         "8 GB of memory, and about %s of free disk space for the libraries." % ("6 GB" if deep else "1 GB"),
                         "Python, best the release named in `SPEC.md`, and Git. Check both like this:"]))
    out.append(("code", "python3 --version\ngit --version"))
    head("Get the course")
    out.append(("code", "git clone %s%s\ncd ai" % ("--branch %s " % BRANCH if BRANCH else "", REPO)))
    head("Set it up, once for all projects")
    out.append(("code", "./setup.sh deep" if deep else "./setup.sh"))
    out.append(("p", "It makes a folder `.venv` with Python and the libraries, and changes nothing else on your computer." +
                (" The word `deep` adds the large libraries for neural networks. This download takes a while." if deep else "")))
    head("Go to the project")
    out.append(("code", "cd %s" % where))
    for title, text, command in before:
        head(title)
        out.append(("p", " ".join(text.split())))
        if command:
            out.append(("code", command))
    head("Run the demo")
    out.append(("code", "./run.sh"))
    out.append(("p", "It begins like this. The whole output is in the file `expected-output.txt`."))
    out.append(("out", "\n".join(printed.split("\n\n")[0].rstrip().splitlines()[:14])))
    head("Run the tests")
    out.append(("code", "./test.sh"))
    out.append(("p", "The last line has to end with `passed`, and must not mention `failed`. The tests also check that the demo prints exactly what the documents say."))
    head("Watch and listen")
    out.append(("p", "Open the file `docs/animation.html` in your browser. Press Play. One switch turns the audio on and off, another one chooses a light, a medium or a dark theme."))
    out.append(("code", "open docs/animation.html        # macOS\nxdg-open docs/animation.html    # Linux"))
    head("Change something")
    out.append(("p", "Open `demo.py`, change a number, and run the demo again. The test of the demo now fails, and that is right: the output is no longer the one from the documents. This brings the original back:"))
    out.append(("code", "git restore ."))
    out.append(("p", "More ideas, with answers, are in `README.md` under \"Try it yourself\"."))
    out.append(("h", "If something goes wrong"))
    trouble = [("`.venv/bin/python: No such file or directory`", "The setup is missing. Go to the top folder `ai`, and run `%s`." % ("./setup.sh deep" if deep else "./setup.sh")),
               ("`ModuleNotFoundError`", "The libraries are missing or old. Run the setup again; it only adds what is missing."),
               ("`Permission denied`", "Type `bash run.sh`, or allow it once with `chmod +x run.sh test.sh`."),
               ("The numbers differ a little", "Another processor or another release of a library can round differently. Compare the releases in the folder `requirements`."),
               ("The computer becomes very slow", "Close other programs, above all browsers with many tabs, and run one project at a time.")]
    out.append(("table", (("What you see", "What to do"), trouble + list(getattr(m, "TROUBLE", [])))))
    out.append(("h", "On Windows without WSL"))
    out.append(("p", "In PowerShell, from the folder `ai`. These commands are the same steps written out; the course itself was tested on macOS only."))
    back = "\\".join([".."] * 3)
    out.append(("code", "python -m venv .venv\n.venv\\Scripts\\pip install -r requirements\\base.txt" + ("\n.venv\\Scripts\\pip install -r requirements\\deep.txt" if deep else "") +
                "\ncd %s\n%s\\.venv\\Scripts\\python demo.py\n%s\\.venv\\Scripts\\python -m pytest -q" % (where.replace("/", "\\"), back, back)))
    return out


def markdown(title, subtitle, content):
    out = ["# How to run: %s" % title, "", "**%s**" % subtitle, ""]
    for kind, c in content:
        if kind == "h":
            out.append("## " + c)
        elif kind == "p":
            out.append(c)
        elif kind == "note":
            out.append("> " + c)
        elif kind == "list":
            out += ["- " + t for t in c]
        elif kind in ("code", "out"):
            out += ["```" + ("bash" if kind == "code" else "text"), c, "```"]
        else:
            out += ["| " + " | ".join(c[0]) + " |", "| " + " | ".join("---" for _ in c[0]) + " |", *("| " + " | ".join(t.replace("|", "\\|") for t in row) + " |" for row in c[1])]
        out.append("")
    return "\n".join(out + ["The same page as [HTML](how-to-run.html) and as [PDF](how-to-run.pdf). [Back to the project](../README.md)", ""])


def inline(text):
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", escape(text, quote=False))
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text))


def html(title, subtitle, content):
    out = []
    for kind, c in content:
        if kind == "h":
            out.append("<h2>%s</h2>" % inline(c))
        elif kind == "p":
            out.append("<p>%s</p>" % inline(c))
        elif kind == "note":
            out.append("<blockquote>%s</blockquote>" % inline(c))
        elif kind == "list":
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(t) for t in c))
        elif kind in ("code", "out"):
            out.append("<pre><code>%s</code></pre>" % escape(c, quote=False))
        else:
            row = lambda cells, tag: "<tr>%s</tr>" % "".join("<%s>%s</%s>" % (tag, inline(t), tag) for t in cells)
            out.append("<table>%s%s</table>" % (row(c[0], "th"), "".join(row(r, "td") for r in c[1])))
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            "<title>How to run: %s</title>\n<style>%s</style>\n</head>\n<body>\n<main>\n<h1>How to run: %s</h1>\n<p><strong>%s</strong></p>\n%s\n</main>\n</body>\n</html>\n"
            % (escape(title), STYLE, escape(title), escape(subtitle), "\n".join(out)))


def complete(path):
    """Is this a whole PDF, down to its last line?"""
    data = path.read_bytes() if path.exists() else b""
    return data.startswith(b"%PDF") and data.rstrip().endswith(b"%%EOF")


def pdf(source, target):
    """Prints a page. Only one browser at a time, with an empty profile of its own, so that nobody's own browser is touched.

    The browser is closed as soon as the PDF is complete: on a busy machine it can hang for a minute while it closes by itself.
    """
    browser = next((b for b in BROWSERS if shutil.which(b) or Path(b).exists()), None)
    if not browser:
        raise RuntimeError("no Chrome or Chromium found to print the PDF")
    with (Path(tempfile.gettempdir()) / "ai-course-pdf.lock").open("w") as lock, tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        fcntl.flock(lock, fcntl.LOCK_EX)
        made = Path(tmp) / "page.pdf"
        command = [browser, "--headless=new", "--disable-gpu", "--no-first-run", "--disable-extensions", "--disable-background-networking", "--user-data-dir=" + str(Path(tmp) / "profile"),
                   "--no-pdf-header-footer", "--disable-pdf-tagging", "--print-to-pdf=" + str(made), source.as_uri()]
        running = subprocess.Popen(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        try:
            end = time.monotonic() + 90
            while not complete(made) and running.poll() is None and time.monotonic() < end:
                time.sleep(0.1)
        finally:
            with contextlib.suppress(ProcessLookupError, PermissionError):
                os.killpg(running.pid, signal.SIGKILL)      # only the browser started here, and its helpers
            running.wait()
        if not complete(made):
            raise RuntimeError("the PDF was not made")
        shutil.copyfile(made, target)


def write(folder, m, printed, chapter_number):
    """Writes all three. The PDF is only printed again if the page has changed."""
    docs, content = folder / "docs", parts(folder, m, printed, chapter_number)
    docs.mkdir(exist_ok=True)
    (docs / "how-to-run.md").write_text(markdown(m.TITLE, m.SUBTITLE, content))
    page, new = docs / "how-to-run.html", html(m.TITLE, m.SUBTITLE, content)
    if not page.exists() or page.read_text() != new or not (docs / "how-to-run.pdf").exists():
        (docs / "how-to-run.pdf").unlink(missing_ok=True)
        page.write_text(new)
        pdf(page, docs / "how-to-run.pdf")


LINK = "- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)"


def link(readme):
    """Adds the line to a README that does not have it yet, below the animation."""
    lines = readme.read_text().split("\n")
    if LINK not in lines:
        at = next(i for i, line in enumerate(lines) if line.startswith("- **[The animation]"))
        readme.write_text("\n".join(lines[:at + 1] + [LINK] + lines[at + 1:]))
