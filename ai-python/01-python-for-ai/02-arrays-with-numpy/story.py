"""The story of a tiny photo and the numbers behind it."""

from course import bars, group, step
from photo import bright_dots, brighter, crop, small_photo

TITLE = "Arrays with NumPy"
SUBTITLE = "A photo is a grid of numbers. Change them all at once, cut a piece out, ask every dot a question."
ABOUT = """
For a computer a photo is a grid of numbers: one for each dot, from 0 for black to 255 for white. NumPy is the library that Python uses for such
grids. It calls them arrays, and it calculates with all their numbers at once.

This matters far beyond photos. Texts, sounds, tables and whole neural networks are grids of numbers too, and everything in the later chapters is
built from the five moves of this project: change all, cut out, ask each one, sum up along rows or columns, and compare shapes.
"""
WORDS = [("array", "a grid of numbers of the same kind"), ("shape", "how many rows and columns an array has: `(4, 6)`"),
         ("axis", "the direction in which numbers are summed up: 0 goes down the rows, 1 goes along the columns"),
         ("slice", "a piece of an array: `photo[1:3, 2:5]`. The end is not part of it."), ("view", "a piece that shares its numbers with the whole"),
         ("broadcasting", "one number, or one row, is used for the whole grid, as if it were repeated")]
CODE = ["small_photo", "brighter_with_loops", "brighter", "crop", "even_out"]
CASES = [("Time to change n dots", "O(n)", "O(n)", "O(n), but far slower with a loop"), ("Time to cut out a piece", "O(1), a view", "O(1)", "O(k) if its k dots are copied"),
         ("Space", "O(1) for a view", "O(n) for a new photo", "8 bytes for each number instead of 1")]
NOTE = "Both ways are O(n). The loop is slower because Python has to look at each number again; NumPy does the same work in fast, compiled code."
MISTAKES = [("Adding to small whole numbers, where 250 plus 20 runs over and becomes 14", "Change to larger numbers first, then limit the result"),
            ("Changing a piece, and wondering why the whole photo changed", "A slice is a view. Use `.copy()` for a piece of its own"),
            ("Thinking that `photo[1:3]` has three rows", "The end is left out: it has rows 1 and 2"),
            ("Mixing up the axes", "`axis=1` gives one answer for each row, `axis=0` one for each column")]
USE = ["Any calculation with many numbers of one kind", "Pictures, sounds, measurements, weights of a network"]
AVOID = ["Tables with names, dates and gaps: pandas is made for them", "A handful of numbers: a plain list is simpler and quick enough"]
EXERCISES = [("How do you turn the photo upside down?", "`photo[::-1]`: all rows, from the last to the first."),
             ("How do you make a negative, where dark becomes bright?", "`255 - photo`. The one number 255 is used for every dot."),
             ("A colour photo has three numbers for each dot. What is its shape if it is 600 high and 800 wide?", "`(600, 800, 3)`, so 1,440,000 numbers.")]
SOURCES = ["Harris and others, *Array programming with NumPy*, Nature, 2020.", "The photo is made up for this project."]


def grid(a, marks=None, title=None):
    return dict(type="heat", rows=[[float(v) for v in r] for r in a], top=255, cell=58, cell_h=48, fmt="%d", marks=marks or {}, title=title)


def steps():
    photo = small_photo()
    window = {f"{r},{c}": "hi" for r in (1, 2) for c in (2, 3, 4)}
    return [
        step("A photo is a grid of numbers", "What does a computer see?",
             """You look at a photo of a house at night, and you see a dark wall and a bright window. What does a computer see? Only numbers. The photo is made
             of small dots, in rows and columns. Each dot has one number for its brightness. Zero is black, and two hundred and fifty-five is white. Our photo
             is tiny: four rows with six dots each. The wall has the number forty in every dot, which is quite dark. The window has two hundred, which is
             bright. Such a grid of numbers is called an array.""", grid(photo, window), "40 is dark, 200 is bright"),
        step("Brighter, all at once", "Brighter, all at once",
             """The photo is too dark, so we want to add sixty to every dot. We could take one dot after another. But the library for arrays, called NumPy, lets
             us say it in one short sentence: photo plus sixty. The one number sixty is used for all twenty-four dots. The dark wall goes from forty to one
             hundred. The window should become two hundred and sixty. But nothing is whiter than white, and white is two hundred and fifty-five. So we stop
             the sum there. Without that care, small numbers run over and start again from zero, and the window would turn black.""",
             group(grid(photo, title="before"), grid(brighter(photo, 60), window, title="after adding 60"), vertical=False), "one number is added to all dots"),
        step("Cutting out the window", "Cutting a piece out",
             """Now we only want the window. We name the rows and the columns that we want to keep. Counting starts at zero, so the window lies in rows one and
             two, and in columns two, three and four. In the code we write where to start and where to stop, and the stop itself is left out. It is like
             saying: from page ten up to page twenty, without page twenty. Out comes a small array of two rows and three columns. Such a piece is called
             a slice. And NumPy copies nothing. The slice looks at the same numbers as the photo, so if you change one, you change both.""",
             group(grid(photo, window), grid(crop(photo, 1, 3, 2, 5), title="the slice"), vertical=False), "two rows and three columns"),
        step("A question for every dot", "Asking every dot",
             """We can also ask a question instead of doing a sum: which dots are brighter than one hundred? NumPy asks all twenty-four dots at once, and each one
             answers yes or no. Yes counts as one, and no counts as zero. So if we add up the answers, we know how many said yes. It is six, all of them in the
             window. Six of twenty-four is one quarter. You will meet this trick again and again. Later we will ask in the same way: how many answers of our
             model were right?""", dict(type="heat", rows=bright_dots(photo, 100).astype(int).tolist(), top=1, cell=58, cell_h=48, fmt="%d", colour="ok"), "one for yes, zero for no"),
        step("One answer for each row", "One answer for each row",
             """Often we want one number that stands for many, such as the average. We can take it for the whole photo, for each row, or for each column. The top
             row is all wall, so its average is forty. The second row has three dots of wall and three of window, so its average is one hundred and
             twenty. The direction in which we go is called the axis. When you are not sure about the direction, ask yourself: what do I want one answer for? For each
             row, or for each column?""", group(grid(photo), bars([("top row", 40, None), ("second row", 120, "hi"), ("third row", 120, "hi"), ("last row", 40, None)], top=200, w=200), vertical=False),
             "the average of each row"),
        step("Why not a loop", "Why not one after another?",
             """Does it matter whether we say it once, or go from dot to dot? For our tiny photo, no. But a real photo has millions of dots. Our demo takes one with
             almost half a million, does it both ways, and the results are the same. But all at once is more than ten times as fast. The amount of work is the same. The
             difference is that a loop in Python thinks about each number again, while NumPy hands the whole grid to a fast machine that knows only one job. Memory
             counts too. As a small number, each dot takes one byte. As a large number it takes eight.""",
             bars([("one after another", 100, "bad", "the slow way"), ("all at once", 6, "ok", "more than ten times as fast")], w=300), "the same result, in a small part of the time"),
        step("A photo is a grid of numbers", "What to remember",
             """To sum up. An array is a grid of numbers, and its shape says how many rows and columns it has. You change all numbers with one short sentence. You cut
             out a slice by saying where to start and where to stop. You ask every number a question, and add up the answers. And you sum up along the rows or
             along the columns. Pictures, sounds and words all become arrays, and a neural network is nothing but arrays. So with these few moves, you
             already hold the main tool of the whole field.""", grid(photo, window), "a picture, a sound or a text: all become numbers"),
    ]
