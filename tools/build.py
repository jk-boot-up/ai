"""Makes everything of a project that is not written by hand, and checks the project.

    python tools/build.py <project folder>...     demo output, README.md, docs/, pictures, animation, voice
    python tools/build.py --check                 checks every finished project
    python tools/build.py --redraw <folder>...     only pictures and page, after pictures.py or page.html has changed
    python tools/build.py --index                 only the index of the course

A project is finished only if its tests pass, its demo prints the same twice, it stays inside the limits for
memory and time, every step has a voice, and no rule for the wording is broken.
"""

import ast
import fcntl
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from html import escape
from pathlib import Path

import catalogue
import howto
import pictures
from catalogue import FORMS, ROOT

COURSE, LANGUAGE = ROOT / "ai-python", "python"      # tools/javabuild.py sets these for the Java course
VOICE_HOME = Path(os.environ.get("VOICE_HOME") or Path.home() / ".cache/ai-course-voice")
CLIPS_FROM = "https://jk-boot-up.github.io/ai-voices/"       # tools/voices.py makes what is there
VOICES = [["amy", "Amy (American)"]]          # one recorded voice takes about 230 MB there; the list also has the voices of the device
OLD_VOICE = Path.home() / ".cache/videokit"          # an installation of the same voice, used if it is there
NUMBERED = re.compile(r"(?i)\b(1st|2nd|3rd|first|second|third|fourth) (demo|act)\b|\b(demo|act) (\d|one|two|three)\b|\bTODO\b|"
                      r"\bversion \d|\bv[1-4]\b|\b(Python|Java|Gradle) \d|\b(NumPy|PyTorch|scikit-learn|pandas|LangChain4j|Spring AI|Spring Boot|Lucene) \d")
# The narration has to be clear without the picture: no signs that cannot be spoken, and no pointing at the screen.
UNSPOKEN = re.compile(r"[=<>*^_{}\[\]|/\\%#~`$€→]|\w\(|\be\.g\.|\bi\.e\.|\betc\b")
POINTING = re.compile(r"(?i)\b(as (you|we) (can )?see|you can see|we see here|look at the (picture|screen|chart|figure)|shown here|(on|in) (the|this) (screen|picture|chart|figure|slide|animation)|"
                      r"(on|to) the (left|right)( side)? (of|there) (the )?(screen|picture)|the (red|green|blue|amber|yellow|purple) (one|line|dot|box|bar|point|cell|part)s?|see (above|below)|this (line|dot|box|bar|arrow) here)\b")
LIMITS = {"small": (1000, 60), "model": (2500, 90)}  # megabytes, seconds


def fail(where, text):
    raise SystemExit("build: %s: %s" % (where, text))


def run_demo(pdir):
    """What the demo prints, the most memory it takes in megabytes, and its seconds."""
    command = ["/usr/bin/time", "-l" if sys.platform == "darwin" else "-v", sys.executable, "demo.py"]
    done = subprocess.run(command, cwd=pdir, capture_output=True, text=True, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONHASHSEED": "0"})
    if done.returncode:
        fail(pdir.name, "the demo fails:\n" + done.stderr[-3000:])
    if sys.platform == "darwin":
        memory = int(re.search(r"(\d+)\s+maximum resident", done.stderr).group(1)) / 1e6
        real, user, system = (float(re.search(r"([\d.]+) " + word, done.stderr).group(1)) for word in ("real", "user", "sys"))
        seconds = min(real, user + system)          # waiting for other programs on a busy machine is not the fault of the demo
    else:
        memory = int(re.search(r"Maximum resident set size \(kbytes\): (\d+)", done.stderr).group(1)) / 1e3
        seconds = sum(float(t) * k for t, k in zip(re.search(r"m:ss\): ([\d:.]+)", done.stderr).group(1).split(":")[::-1], (1, 60, 3600)))
    noise = [t for t in done.stderr.split("\n") if "Warning" in t]
    if noise:
        fail(pdir.name, "the demo warns: " + noise[0])
    return done.stdout.rstrip() + "\n", memory, seconds


def sections(text):
    out = {}
    for part in text.strip("\n").split("\n\n"):
        head, *lines = part.split("\n")
        if head.startswith(" ") or not lines:
            fail("demo", "a part of the output needs a heading and lines: %r" % part[:60])
        out[head] = [t[2:] if t.startswith("  ") else t for t in lines]
    return out


def load_story(pdir):
    sys.path.insert(0, str(pdir))
    before = set(sys.modules)
    try:
        spec = importlib.util.spec_from_file_location("story", pdir / "story.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.STEPS = module.steps()
    finally:
        sys.path.pop(0)
        for name in set(sys.modules) - before:       # another project may have files of the same name
            if getattr(sys.modules[name], "__file__", None) and str(pdir) in str(sys.modules[name].__file__):
                del sys.modules[name]
    return module


def printed(s, parts, where):
    if s.heading not in parts:
        fail(where, "the demo prints no part %r; it has %s" % (s.heading, list(parts)))
    lines = parts[s.heading]
    for want in s.show or []:
        if not any(want in t for t in lines):
            fail(where, "the demo does not print %r under %r" % (want, s.heading))
    return [t for t in lines if not s.show or any(w in t for w in s.show)]


def check_speech(m, where):
    """The rules of SPEC.md for listening without looking."""
    for s in m.STEPS:
        for rule, what in ((UNSPOKEN, "cannot be spoken"), (POINTING, "points at the picture"), (NUMBERED, "is numbered or a version")):
            bad = rule.search(s.say)
            if bad:
                fail(where, "narration of %r: %r %s" % (s.title, bad.group(), what))
        longest = max(re.split(r"(?<=[.!?:]) ", s.say), key=lambda t: len(t.split()))
        if len(longest.split()) > 30:
            fail(where, "narration of %r: too long a sentence: %s" % (s.title, longest))
        if not 25 <= len(s.say.split()) <= 170:
            fail(where, "narration of %r has %d words" % (s.title, len(s.say.split())))
    if "sum up" not in m.STEPS[-1].say.lower():
        fail(where, "the last step has to sum up")


def sources(pdir):
    return sorted(p for p in pdir.glob("*.py") if p.name not in ("story.py", "demo.py") and not p.name.startswith("test_"))


def code_of(pdir, name):
    for path in sources(pdir):
        text = path.read_text()
        for node in ast.walk(ast.parse(text)):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.name == name.split(".")[-1]:
                first = min([node.lineno] + [d.lineno for d in node.decorator_list])
                lines = text.split("\n")[first - 1:node.end_lineno]
                return path.name, path.name, "\n".join(t[node.col_offset:] for t in lines)
    fail(pdir.name, "no function or class %r for the README" % name)


def first_words(path):
    doc = ast.get_docstring(ast.parse(path.read_text())) or fail(path, "has no description at the top")
    return " ".join(doc.split("\n\n")[0].split())


def files(pdir):
    """The files that the README explains: name, link, first words."""
    return [(p.name, p.name, first_words(p)) for p in [*sources(pdir), pdir / "demo.py", *sorted(pdir.glob("test_*.py"))]]


def table(head, rows):
    cell = lambda t: str(t).replace("|", "\\|")
    return ["| %s |" % " | ".join(head), "| %s |" % " | ".join("---" for _ in head)] + ["| %s |" % " | ".join(map(cell, r)) for r in rows]


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60]


def documents(pdir, m, text, memory, seconds):
    parts, where = sections(text), pdir.name
    every = [p for p in catalogue.projects()]
    me = next(p for p in every if p[:2] == (pdir.parent.name, pdir.name))
    _, _, chapter, topic, example, form = me
    images = pdir / "docs" / "images"
    shutil.rmtree(images, ignore_errors=True)
    images.mkdir(parents=True)
    names, story, data = {}, ["# %s: the story" % m.TITLE, "", "**%s**" % m.SUBTITLE, "",
                              "This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.", ""], []
    for s in m.STEPS:
        name = slug(s.title)
        names[name] = names.get(name, 0) + 1
        s.file = name + ("" if names[name] == 1 else "-" + chr(96 + names[name])) + ".svg"
        (images / s.file).write_text(pictures.file_svg(s.picture))
        lines = printed(s, parts, where)
        story += ["## %s" % s.title, "", "![%s](images/%s)" % (escape(s.caption or s.title).replace("[", "(").replace("]", ")"), s.file), ""]
        story += (["*%s*" % s.caption.replace("*", "\\*"), ""] if s.caption else []) + [s.say, "", "```text", *lines, "```", ""]
        data.append(dict(title=s.title, say=s.say, caption=s.caption, svg=pictures.svg(s.picture), printed=lines))
    story += ["## Everything the demo prints", "", "```text", text.rstrip(), "```", "", "[Back to the project](../README.md)", ""]
    (pdir / "docs" / "explained.md").write_text("\n".join(story))
    page(pdir, m, data)

    out = ["# %s" % m.TITLE, "", "**%s**" % m.SUBTITLE, ""]
    if getattr(m, "BIGGER", None):
        out += ["> **Needs a bigger machine.** " + " ".join(m.BIGGER.split()), ""]
    hero = m.STEPS[getattr(m, "HERO", 0)]
    out += ["![%s](docs/images/%s)" % (escape(hero.caption or hero.title), hero.file), ""]
    out += [" ".join(p.split()) + "\n" for p in m.ABOUT.strip().split("\n\n")]
    out += ["- **[The story, step by step](docs/explained.md)**, with a picture for each step",
            "- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme."
            " Open it from a copy of the repository on your computer.", "",
            "## Run it", "", "```bash", "./run.sh     # the demo", "./test.sh    # the tests, which also check what the demo prints", "```", "",
            "The demo took %s and about %d MB of memory on a computer with 8 GB."
            % ("less than a second" if seconds < 1 else "about %d second%s" % (round(seconds), "" if round(seconds) == 1 else "s"), round(memory, -1) or 10), ""]
    out += ["## New words", "", *table(("Word", "What it means"), [("**%s**" % a, b) for a, b in m.WORDS]), ""]
    out += ["## Best, average and worst case", "", *table(("", "Best", "Average", "Worst"), m.CASES), ""]
    if getattr(m, "NOTE", None):
        out += [" ".join(m.NOTE.split()), ""]
    out += ["## The code", ""]
    last = None
    for name in m.CODE:
        file, link, source = code_of(pdir, name)
        out += (["From [%s](%s):" % (file, link), ""] if file != last else []) + ["```" + LANGUAGE, source, "```", ""]
        last = file
    out += table(("File", "What is in it"), [("[%s](%s)" % (name, link), words) for name, link, words in files(pdir)]) + [""]
    out += ["## Common mistakes", "", *table(("The mistake", "What to do"), m.MISTAKES), ""]
    out += ["## When to use it, and when not", "", *["- **Yes:** " + t for t in m.USE], *["- **No:** " + t for t in m.AVOID], ""]
    out += ["## Try it yourself", ""]
    for n, (question, answer) in enumerate(m.EXERCISES, 1):
        out += ["%d. %s" % (n, question), "", "   <details><summary>Answer</summary>", "", "   " + answer.strip().replace("\n", "\n   "), "", "   </details>", ""]
    if m.SOURCES:
        out += ["## Sources", "", *["- " + t for t in m.SOURCES], ""]
    same = [p for p in every if p[3] == topic]
    if len(same) > 1:
        out += ["## The same, written in another way", ""]
        out += ["- [%s](../%s): %s" % (p[1], p[1], FORMS[p[5]]) if (pdir.parent / p[1]).exists() else "- %s: %s, not written yet" % (p[1], FORMS[p[5]])
                for p in same if p[1] != pdir.name] + [""]
    out += ["---", "", "%s. [All projects](../../index.md)" % chapter, ""]
    (pdir / "README.md").write_text("\n".join(out))
    guide(pdir, m, text)
    for what, words in (("README", "\n".join(out)), ("story", "\n".join(story))):
        words = re.sub(r"\[[^\]]*\]\([^)]*\)|- [\w-]+-v\d: ", "", words)
        bad = NUMBERED.search(words)
        if bad:
            fail(where, "%s says %r near %r" % (what, bad.group(), words[max(0, bad.start() - 40):bad.end() + 30]))


def page(pdir, m, data):
    """The animation: tools/page.html, filled with the steps and with the list of voices."""
    fill = dict(TITLE=escape(m.TITLE), SUBTITLE=escape(m.SUBTITLE), CLIPS="%s/%s" % (pdir.parent.name, pdir.name), FROM=CLIPS_FROM, VOICES=json.dumps(VOICES),
                STEPS=json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    html = Path(__file__).with_name("page.html").read_text()
    (pdir / "docs" / "animation.html").write_text(re.sub(r"__(%s)__" % "|".join(fill), lambda t: fill[t.group(1)], html))


def redraw(pdir):
    """Only makes the pictures and the page again, after tools/pictures.py or page.html has become better. Nothing is run, and no text changes."""
    names, m = {}, load_story(pdir)
    data = json.loads(re.search(r"const STEPS = (\[.*\]);\n", (pdir / "docs/animation.html").read_text()).group(1))
    if [s.title for s in m.STEPS] != [d["title"] for d in data]:
        fail(pdir.name, "the story has changed: build the project")
    for s, d in zip(m.STEPS, data, strict=True):
        name = slug(s.title)
        names[name] = names.get(name, 0) + 1
        file = pdir / "docs/images" / (name + ("" if names[name] == 1 else "-" + chr(96 + names[name])) + ".svg")
        d["svg"] = pictures.svg(s.picture)
        if not file.exists():
            fail(pdir.name, "there is no %s: build the project" % file.name)
        file.write_text(pictures.file_svg(s.picture))
    page(pdir, m, data)


def guide(pdir, m, text):
    """How to run it, step by step, as Markdown, HTML and PDF."""
    howto.write(pdir, m, text, int(pdir.parent.name[:2]))
    howto.link(pdir / "README.md")


def speak(pdir, m):
    """Puts the narration into the queue. The clips are made afterwards by speak_queue, with one copy of the voice for all projects."""
    folder = pdir / "docs" / "audio"
    jobs = [(s.say, str(folder / ("step-%d.m4a" % n))) for n, s in enumerate(m.STEPS, 1)]
    (VOICE_HOME / "queue").mkdir(parents=True, exist_ok=True)
    (VOICE_HOME / "queue" / (pdir.parent.name + "--" + pdir.name + ".json")).write_text(json.dumps(jobs))


def speak_queue():
    """Speaks everything that waits in the queue. Only one of these runs at a time, because the voice needs memory."""
    old = OLD_VOICE / "venv/bin/python"
    python = old if old.exists() else VOICE_HOME / "venv/bin/python"
    if not python.exists():
        fail("voice", "not installed; run tools/voice-setup.sh")
    env = {**os.environ, **({"PIPER_MODELS": str(OLD_VOICE / "models/piper")} if old.exists() else {})}
    with (VOICE_HOME / "lock").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        waiting = [(f, json.loads(f.read_text())) for f in sorted((VOICE_HOME / "queue").glob("*.json"))]
        if not waiting:
            return
        for _, jobs in waiting:
            folder = Path(jobs[0][1]).parent
            shutil.rmtree(folder, ignore_errors=True)
            folder.mkdir(parents=True)
        jobs = [job for _, part in waiting for job in part]
        done = subprocess.run([str(python), str(Path(__file__).with_name("voice.py")), str(VOICE_HOME)], input=json.dumps(jobs), capture_output=True, text=True, env=env)
        missing = [target for _, target in jobs if not Path(target).exists()]
        if missing:
            fail("voice", "%d clips are missing:\n%s" % (len(missing), done.stderr[-1500:]))
        for f, part in waiting:
            if json.loads(f.read_text()) == part:
                f.unlink()
        print("spoken: %d projects, %s new clips" % (len(waiting), done.stdout.strip()))


def scripts(pdir):
    for name, what, command in (("run.sh", "Runs the demo.", "demo.py"), ("test.sh", "Runs the tests.", "-m pytest -q")):
        path = pdir / name
        path.write_text('#!/usr/bin/env bash\n# %s ./setup.sh at the top of the repository has to be run once before.\ncd "$(dirname "$0")"\n'
                        'exec ../../../.venv/bin/python %s "$@"\n' % (what, command))
        path.chmod(0o755)


DEMO_TEST = '''"""The demo has to print exactly what the documents and the animation quote."""

import subprocess
import sys
from pathlib import Path


def test_the_demo_prints_what_the_documents_quote():
    here = Path(__file__).parent
    done = subprocess.run([sys.executable, "demo.py"], cwd=here, capture_output=True, text=True, check=True)
    assert done.stdout == (here / "expected-output.txt").read_text()
'''


def build(pdir):
    pdir = Path(pdir).resolve()
    if not [t for t in pdir.glob("test_*.py") if t.name != "test_demo.py"]:
        fail(pdir.name, "has no tests of its own")
    scripts(pdir)
    (pdir / "test_demo.py").write_text(DEMO_TEST)
    subprocess.run([sys.executable, "-m", "ruff", "check", "-q", "--fix", "--config", str(ROOT / "ruff.toml"), str(pdir)], capture_output=True)
    text, memory, seconds = run_demo(pdir)
    (pdir / "expected-output.txt").write_text(text)
    m = load_story(pdir)
    check_speech(m, pdir.name)
    most = LIMITS[getattr(m, "SIZE", "small")]
    if memory > most[0] or seconds > most[1]:
        fail(pdir.name, "too heavy: %d MB and %d seconds" % (memory, seconds))
    if NUMBERED.search(text):
        fail(pdir.name, "the demo says %r" % NUMBERED.search(text).group())
    documents(pdir, m, text, memory, seconds)
    done = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=pdir, capture_output=True, text=True)
    if done.returncode:
        fail(pdir.name, "tests fail:\n" + done.stdout[-3500:])
    lint = subprocess.run([sys.executable, "-m", "ruff", "check", "-q", "--config", str(ROOT / "ruff.toml"), str(pdir)], capture_output=True, text=True)
    if lint.returncode:
        fail(pdir.name, "ruff:\n" + lint.stdout[-2500:])
    speak(pdir, m)
    print("%-46s %s, %d steps, %.1f s, %d MB" % (pdir.name, done.stdout.strip().split("\n")[-1].split(" in ")[0], len(m.STEPS), seconds, memory))


def finished(pdir):
    return (pdir / "docs" / "animation.html").exists() and (pdir / "README.md").exists()


def index():
    every = list(catalogue.projects())
    ready = [p for p in every if finished(COURSE / p[0] / p[1])]
    out = ["# AI in Python: all projects", "", "In learning order. **%d of %d projects are finished.** What every project has to be is in [SPEC.md](../SPEC.md)." % (len(ready), len(every)), ""]
    for a, (folder, title, about, _) in enumerate(catalogue.CHAPTERS, 1):
        out += ["## %d. %s" % (a, title), "", about, "", "| Project | Worked example | How | |", "| --- | --- | --- | --- |"]
        for p in every:
            if p[0] == "%02d-%s" % (a, folder):
                path = "%s/%s" % p[:2]
                done = p in ready
                bigger = done and "Needs a bigger machine" in (COURSE / path / "README.md").read_text()
                out.append("| %s | %s | %s | %s |" % ("[%s](%s/README.md)" % (p[1], path) if done else p[1], p[4], FORMS[p[5]],
                           "[story](%s/docs/explained.md) · [animation](%s/docs/animation.html)%s" % (path, path, " · needs a bigger machine" if bigger else "") if done else "planned"))
        out.append("")
    COURSE.mkdir(exist_ok=True)
    (COURSE / "index.md").write_text("\n".join(out))
    spec = ROOT / "SPEC.md"
    topics = {p[3] for p in every} - {p[3] for p in every if p not in ready}
    spec.write_text(re.sub(r"\| Topics finished \| \d+ of", "| Topics finished | %d of" % len(topics), spec.read_text()))
    return len(ready), len(every)


def check():
    bad, n, clips = [], 0, 0
    for p in catalogue.projects():
        pdir = COURSE / p[0] / p[1]
        if not pdir.exists():
            continue
        n += 1
        if not finished(pdir):
            bad.append("%s is not finished" % p[1])
            continue
        html = (pdir / "docs/animation.html").read_text()
        steps = json.loads(re.search(r"const STEPS = (\[.*\]);\n", html).group(1))
        clips += len(list(pdir.glob("docs/audio/step-*.m4a")))
        if len(list(pdir.glob("docs/audio/step-*.m4a"))) != len(steps):
            bad.append("%s: a step has no voice" % p[1])
        if not all(t in html for t in ("Audio: off", 'id="voice"', "☀ Light", "◐ Medium", "☾ Dark")):
            bad.append("%s: no audio switch, voices or themes" % p[1])
        for kind in ("md", "html", "pdf"):
            if not (pdir / "docs" / ("how-to-run." + kind)).exists():
                bad.append("%s: no how-to-run.%s" % (p[1], kind))
        for doc in (pdir / "README.md", pdir / "docs/explained.md", *pdir.glob("docs/how-to-run.md")):
            words = re.sub(r"```.*?```", "", doc.read_text(), flags=re.S)
            bad += ["%s: broken link %s" % (p[1], link) for link in re.findall(r"\]\(([^)\s]+)\)", words)
                    if not link.startswith("http") and not (doc.parent / link).exists()]
    print("\n".join(bad))
    print("%d projects, %d spoken steps, %d problems" % (n, clips, len(bad)))
    return not bad


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["--redraw"]:
        for folder in map(lambda f: Path(f).resolve(), args[1:]):
            redraw(folder)
        sys.exit(0)
    if args == ["--check"]:
        sys.exit(not check())
    if args[:1] == ["--guide"]:                     # only the page about running it, without running it again
        for folder in map(lambda f: Path(f).resolve(), args[1:]):
            guide(folder, load_story(folder), (folder / "expected-output.txt").read_text())
        sys.exit()
    if args == ["--voice"]:
        sys.exit(speak_queue())
    folders = [a for a in args if not a.startswith("--")]
    for folder in folders:
        build(folder)
    if "--index" in args or not folders:
        print("%d of %d projects are finished" % index())
