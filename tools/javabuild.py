"""The same as build.py, for the projects of the Java course.

    python tools/javabuild.py <project folder>...            demo output, README.md, docs/, pictures, animation, voice
    python tools/javabuild.py --check | --index              checks every project | only the index
    python tools/javabuild.py --redraw <project folder>...   only pictures and page

Written by hand are src/main/java, src/test/java, build.gradle and story.py. The story, the pictures and the rules for the wording are those of build.py.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

import build
import howto
import javacatalogue
from catalogue import ROOT

COURSE = ROOT / "ai-java"
LIMITS = {"small": (450, 60), "model": (700, 90)}   # megabytes of the whole Java process, seconds
build.COURSE, build.LANGUAGE, build.catalogue, build.FORMS = COURSE, "java", javacatalogue, javacatalogue.FORMS


def package(pdir):
    return re.sub(r"^\d+-|-v\d$", "", pdir.name).replace("-", "")


def sources(pdir):
    """Everything except the demo, which the README names last."""
    return sorted(p for p in pdir.glob("src/main/java/**/*.java") if p.name != "Demo.java")


def skip(text, i):
    """The end of the string, character or comment that begins at i, or i itself."""
    for start, end in (('"""', '"""'), ("//", "\n"), ("/*", "*/")):
        if text.startswith(start, i):
            return text.index(end, i + len(start)) + len(end)
    if text[i] in "\"'":
        j = i + 1
        while text[j] != text[i]:
            j += 2 if text[j] == "\\" else 1
        return j + 1
    return i


def body_end(text, i):
    """The place behind the brace or the semicolon that ends the declaration which begins at i."""
    depth = 0
    while i < len(text):
        j = skip(text, i)
        if j > i:
            i = j
            continue
        depth += {"{": 1, "}": -1}.get(text[i], 0)
        i += 1
        if (text[i - 1] == "}" and not depth) or (text[i - 1] == ";" and not depth):
            return i
    raise ValueError("no end")


def code_of(pdir, name):
    """A class ("Neuron") or a method ("Neuron.learn"), with the comment above it."""
    owner, _, method = name.partition(".")
    for path in sources(pdir):
        if path.stem != owner:
            continue
        text = path.read_text()
        want = (r"^([ ]*)(?:[\w<>\[\], .?@]+ )?%s\([^;=]*?\)[^;=]*?\{" % method) if method else r"^([ ]*)(?:public |final |sealed |abstract )*(?:class|record|interface|enum) %s\b" % owner
        found = re.search(want, text, re.M)
        if found:
            start, end = found.start(), body_end(text, found.end() - 1 if method else found.end())
            above = text[:start].split("\n")[:-1]
            while above and re.match(r"\s*(/\*\*|\*|@|//)", above[-1]):
                start -= len(above.pop()) + 1
            pad = found.group(1)
            return path.name, str(path.relative_to(pdir)), "\n".join(t.removeprefix(pad) for t in text[start:end].split("\n"))
    build.fail(pdir.name, "no class or method %r for the README" % name)


def first_words(path):
    """The first sentence of the comment above the class."""
    found = re.search(r"/\*\*(.*?)\*/\s*(?:@[^\n]+\n\s*)*(?:public |final |sealed |abstract )*(?:class|record|interface|enum) ", path.read_text(), re.S)
    if not found:
        build.fail(path, "has no description above the class")
    text = " ".join(re.sub(r"^\s*\* ?", "", t, flags=re.M) for t in found.group(1).split("\n"))
    return re.sub(r"\{@\w+ ([^}]+)\}", r"`\1`", " ".join(text.split("<p>")[0].split()))


def files(pdir):
    every = [*sources(pdir), *pdir.glob("src/main/java/**/Demo.java"), *sorted(pdir.glob("src/test/java/**/*.java"))]
    return [(p.name, str(p.relative_to(pdir)), first_words(p)) for p in every]


DEMO_TEST = '''package course.%s;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.io.ByteArrayOutputStream;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import org.junit.jupiter.api.Test;

/** The demo has to print exactly what the documents and the animation quote. */
class DemoTest {

    @Test
    void theDemoPrintsWhatTheDocumentsQuote() throws Exception {
        PrintStream before = System.out;
        var printed = new ByteArrayOutputStream();
        try (var out = new PrintStream(printed, true, StandardCharsets.UTF_8)) {
            System.setOut(out);
            Demo.main(new String[0]);
        } finally {
            System.setOut(before);
        }
        String text = printed.toString(StandardCharsets.UTF_8).replace(System.lineSeparator(), "\\n").stripTrailing();
        assertEquals(Files.readString(Path.of("expected-output.txt")).stripTrailing(), text);
    }
}
'''


def gradle(pdir, *tasks):
    path = ":%s:%s:" % (pdir.parent.name, pdir.name)
    done = subprocess.run([str(COURSE / "gradlew"), "--console=plain", "-q", *(path + t for t in tasks)], cwd=COURSE, capture_output=True, text=True)
    if done.returncode:
        build.fail(pdir.name, "gradle %s:\n%s" % (" ".join(tasks), (done.stdout + done.stderr)[-4500:]))
    return done.stdout


def scripts(pdir):
    for name, what, task in (("run.sh", "Runs the demo.", "run"), ("test.sh", "Runs the tests.", "test --rerun")):
        path = pdir / name
        path.write_text('#!/usr/bin/env bash\n# %s\ncd "$(dirname "$0")"\nexec ../../gradlew -q --console=plain %s\n' % (what, task))
        path.chmod(0o755)
    test = pdir / "src/test/java/course" / package(pdir) / "DemoTest.java"
    test.write_text(DEMO_TEST % package(pdir))


def run_demo(pdir):
    gradle(pdir, "installDist")
    program = pdir / "build/install" / package(pdir) / "bin" / package(pdir)
    done = subprocess.run(["/usr/bin/time", "-l", str(program)], cwd=pdir, capture_output=True, text=True, env={k: v for k, v in os.environ.items() if k != "LIVE"})
    if done.returncode:
        build.fail(pdir.name, "the demo fails:\n" + done.stderr[-3000:])
    memory = int(re.search(r"(\d+)\s+maximum resident", done.stderr).group(1)) / 1e6
    real, user, system = (float(re.search(r"([\d.]+) " + word, done.stderr).group(1)) for word in ("real", "user", "sys"))
    noise = [t for t in done.stderr.split("\n") if re.search(r"WARN|SLF4J|Exception", t)]
    if noise:
        build.fail(pdir.name, "the demo warns: " + noise[0])
    return done.stdout.rstrip() + "\n", memory, min(real, user + system)


def parts(folder, m, printed, _chapter):
    """How to run it: the same page as for Python, with the steps of the Java course."""
    where = "ai-java/%s/%s" % (folder.parent.name, folder.name)
    out, count = [], [0]

    def head(text):
        count[0] += 1
        out.append(("h", "%d. %s" % (count[0], text)))

    out.append(("p", 'This page leads you from an empty computer to the finished result. If you have run another Java project of this course before, go straight to the step "Go to the project".'))
    head("What you need")
    out.append(("list", ["A computer with macOS or Linux. On Windows, use WSL, or the commands at the end of this page.",
                         "8 GB of memory, and about 1 GB of free disk space for Java, Gradle and the libraries.",
                         "Git, and any Java from 17 on to start Gradle. If it is not the release that the course uses, Gradle fetches that one by itself. Check both like this:"]))
    out.append(("code", "java -version\ngit --version"))
    head("Get the course")
    out.append(("code", "git clone %s\ncd ai" % howto.REPO))
    head("Go to the project")
    out.append(("code", "cd %s" % where))
    for title, text, command in getattr(m, "BEFORE", []):
        head(title)
        out.append(("p", " ".join(text.split())))
        if command:
            out.append(("code", command))
    head("Run the demo")
    out.append(("code", "./run.sh"))
    out.append(("p", "The very first time, Gradle fetches itself and the libraries. That can take a few minutes. Then it begins like this. The whole output is in the file `expected-output.txt`."))
    out.append(("out", "\n".join(printed.split("\n\n")[0].rstrip().splitlines()[:14])))
    head("Run the tests")
    out.append(("code", "./test.sh"))
    out.append(("p", "The last line has to say `0 failed`. The tests also check that the demo prints exactly what the documents say."))
    head("Watch and listen")
    out.append(("p", "Open the file `docs/animation.html` in your browser. Press Play. One switch turns the audio on and off, and two lists choose the voice and a light, a medium or a dark theme."))
    out.append(("code", "open docs/animation.html        # macOS\nxdg-open docs/animation.html    # Linux"))
    head("Change something")
    out.append(("p", "Open `src/main/java/course/%s/Demo.java`, change a number, and run the demo again. The test of the demo now fails, and that is right: "
                "the output is no longer the one from the documents. This brings the original back:" % package(folder)))
    out.append(("code", "git restore ."))
    out.append(("p", "To work in IntelliJ IDEA or Eclipse, open the folder `ai-java` as a Gradle project. More ideas, with answers, are in `README.md` under \"Try it yourself\"."))
    out.append(("h", "If something goes wrong"))
    trouble = [("`Unable to locate a Java Runtime`", "Java is missing. Install a current one, for example from adoptium.net."),
               ("`Permission denied`", "Type `bash run.sh`, or allow it once with `chmod +x run.sh test.sh ../../gradlew`."),
               ("`Could not resolve` a library", "The first run needs the internet. After that, the project also runs without it."),
               ("The computer becomes very slow", "Close other programs, and stop the helper of Gradle with `../../gradlew --stop`.")]
    out.append(("table", (("What you see", "What to do"), trouble + list(getattr(m, "TROUBLE", [])))))
    out.append(("h", "On Windows without WSL"))
    out.append(("p", "In PowerShell, from the folder `ai`. The course itself was tested on macOS only."))
    out.append(("code", "cd %s\n..\\..\\gradlew.bat -q run\n..\\..\\gradlew.bat test" % where.replace("/", "\\")))
    return out


def documents(pdir, m, text, memory, seconds):
    """The README also leads to the theory, which is in the Python course."""
    build_documents(pdir, m, text, memory, seconds)
    theory = javacatalogue.theory(pdir.parent.name, pdir.name)
    if not (ROOT / theory / "docs/animation.html").exists():
        theory = next(str(p.parent.parent.relative_to(ROOT)) for p in sorted((ROOT / theory).glob("*/docs/animation.html")))
    title = (ROOT / theory / "README.md").read_text().split("\n")[0].lstrip("# ")
    readme = pdir / "README.md"
    line = "- **The theory behind it, in the Python course:** [%s](../../../%s/README.md), also as [an animation](../../../%s/docs/animation.html)" % (title, theory, theory)
    readme.write_text(readme.read_text().replace(howto.LINK, howto.LINK + "\n" + line))


def make(pdir):
    pdir = Path(pdir).resolve()
    if not [t for t in pdir.glob("src/test/java/**/*Test.java") if t.name != "DemoTest.java"]:
        build.fail(pdir.name, "has no tests of its own")
    scripts(pdir)
    text, memory, seconds = run_demo(pdir)
    (pdir / "expected-output.txt").write_text(text)
    m = build.load_story(pdir)
    build.check_speech(m, pdir.name)
    most = LIMITS[getattr(m, "SIZE", "small")]
    if memory > most[0] or seconds > most[1]:
        build.fail(pdir.name, "too heavy: %d MB and %d seconds" % (memory, seconds))
    if build.NUMBERED.search(text):
        build.fail(pdir.name, "the demo says %r" % build.NUMBERED.search(text).group())
    build.documents(pdir, m, text, memory, seconds)
    said = gradle(pdir, "test")
    if "0 failed" not in said:
        said = gradle(pdir, "cleanTest", "test")
    build.speak(pdir, m)
    print("%-40s %s, %d steps, %.1f s, %d MB" % (pdir.name, said.strip().split("\n")[-1], len(m.STEPS), seconds, memory))


def index():
    every = list(javacatalogue.projects())
    ready = [p for p in every if build.finished(COURSE / p[0] / p[1])]
    out = ["# AI for Java developers: all projects", "", "In learning order. **%d of %d projects are finished.** [The plan](PLAN.md) says what belongs to the course and what does not." % (len(ready), len(every)), ""]
    for folder, title, about, rows in javacatalogue.chapters():
        out += ["## %d. %s" % (int(folder[:2]), title), "", about, "", "| Project | Worked example | How | |", "| --- | --- | --- | --- |"]
        for name, example, form, _ in rows:
            path = "%s/%s" % (folder, name)
            done = build.finished(COURSE / path)
            out.append("| %s | %s | %s | %s |" % ("[%s](%s/README.md)" % (name, path) if done else name, example, javacatalogue.FORMS[form],
                       "[story](%s/docs/explained.md) · [animation](%s/docs/animation.html)" % (path, path) if done else "planned"))
        out.append("")
    (COURSE / "index.md").write_text("\n".join(out))
    topics = {(p[0], p[3]) for p in every}
    done = topics - {(p[0], p[3]) for p in every if p not in ready}
    spec = ROOT / "SPEC.md"
    spec.write_text(re.sub(r"(\| Topics finished \| [^|]+\| )[^|]+\|", r"\g<1>%d of %d |" % (len(done), len(topics)), spec.read_text()))
    return len(ready), len(every)


build_documents = build.documents
build.documents, build.sources, build.code_of, build.files, howto.parts = documents, sources, code_of, files, parts

if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--check"]:
        sys.exit(not build.check())
    if args[:1] == ["--redraw"]:
        for folder in args[1:]:
            build.redraw(Path(folder).resolve())
        sys.exit(0)
    for folder in [a for a in args if not a.startswith("--")]:
        make(folder)
    if "--index" in args or not args:
        print("%d of %d projects are finished" % index())
