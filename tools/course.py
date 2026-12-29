"""What a project's story.py is written with.

A story.py has
    TITLE, SUBTITLE   the name, and one sentence
    ABOUT             what it is, in simple words (paragraphs)
    WORDS             [(new word, meaning), ...]
    CODE              the names of the functions and classes that the README shows
    CASES             [(what, best, average, worst), ...] for time, space and quality; NOTE says more about them
    MISTAKES          [(mistake, what to do instead), ...]
    USE, AVOID        when it is the right choice, and when not
    EXERCISES         [(question, answer), ...]
    SOURCES           where the idea and the data come from
    HERO              the number of the step whose picture opens the README (0 is the first)
    steps()           the story: a list of step(...)
"""

from types import SimpleNamespace


def step(heading, title, say, picture, caption="", show=None):
    """One picture of the story, with what is said over it.

    heading names the part of the demo's output it belongs to; its lines are shown beside the picture.
    show = [piece, ...] shows only the lines that contain one of these pieces."""
    return SimpleNamespace(heading=heading, title=title, say=" ".join(say.split()), picture=picture, caption=caption, show=show)


def group(*items, **more):
    return dict(type="group", items=list(items), **more)


def bars(items, **more):
    return dict(type="bars", items=items, **more)


def flow(*steps, **more):
    return dict(type="flow", steps=list(steps), **more)


def curve(f, low, high, n=80):
    """The points of a function, for the lines of a chart."""
    return [(low + (high - low) * k / n, f(low + (high - low) * k / n)) for k in range(n + 1)]
