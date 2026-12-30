"""The story of a photo album and a chip that was built for games."""

from course import bars, flow, step

TITLE = "Deep Learning Framework"
SUBTITLE = "Tables with many dimensions, written more or less exactly, on any chip. And building blocks for networks of any size."
ABOUT = """
A library for deep learning is really three things in one: a calculator for large tables, a memory that finds all slopes by itself, and a box of building blocks.

This project shows the parts that you need every day: shapes, shared memory, precision, your own blocks, and moving everything to the graphics chip. If there is none, everything still runs on the processor.
"""
WORDS = [("tensor", "a table with any number of dimensions"), ("shape", "how many there are in each dimension"), ("view", "another look at the same numbers, without a copy"), ("broadcasting", "a small table is stretched until it fits the large one"), ("precision", "how many bits are used for each number"), ("device", "the chip on which a table lies"), ("module", "a building block that knows its weights")]
CODE = ["best_device", "Block", "Network", "learn"]
CASES = [("Another shape for n numbers", "O(1): nothing is copied", "O(1)", "O(n) if they do not lie side by side"), ("Multiply two tables of n by n", "O(n³), on thousands of small workers at once", "O(n³)", "O(n³)"), ("Space for w weights", "w bytes with 8 bits", "2 · w bytes with 16 bits", "4 · w bytes with 32 bits")]
MISTAKES = [("The network is on the graphics chip, and the data is not", "Move both with `.to(device)`"), ("Moving data back and forth in every step", "The way there is slow. Calculate first, and then bring the result back once."), ("Changing a view and wondering why the original has changed", "Use `clone()` if you want your own copy"), ("Blocks in an ordinary list", "Then the library does not find their weights. Use `nn.ModuleList`.")]
USE = ["For every network from here on"]
AVOID = ["Tiny calculations on the graphics chip: getting there takes longer than the work"]
EXERCISES = [("An album has the shape [2, 3, 4, 5]. What is the shape of the second colour of all photos?", "[2, 4, 5]"), ("A model has seven billion weights. How much memory does it need with 16 bits?", "14 GB. With 4 bits, it is 3.5 GB."), ("How many weights are there in a block of width 16?", "16·32 + 32 + 32·16 + 16 = 1,072.")]
SOURCES = ["Paszke and others, *PyTorch: An Imperative Style, High-Performance Deep Learning Library*, 2019."]
BEFORE = [("Is there a graphics chip?", "The demo finds it by itself: CUDA for cards from NVIDIA, MPS in a Mac with an Apple chip. Without one, it uses the processor, and the output is the same.", '.venv/bin/python -c "import torch; print(torch.cuda.is_available(), torch.backends.mps.is_available())"')]
HERO = 0


def photo():
    return dict(type="heat", rows=[[(r * 5 + c) / 20 for c in range(5)] for r in range(4)], cell=30, cell_h=30, top=1, text=False)


def steps():
    return [
        step("An album of photos", "An album of photos",
             """Imagine a photo album. There are two photos in it. Each photo has three colours: red, green and blue. Each colour is a table of four rows and five columns. So how many numbers is that? Two times three times four times five, one hundred and twenty. Such a table with many dimensions is called a tensor. It sounds dangerous, but it is only a box with drawers, and more drawers in each of them. Everything in deep learning is such a box: photos, sentences, sounds, and the weights as
             well.""", dict(type="group", items=[photo(), photo(), photo()]), "one photo: three colours, four rows, five columns"),
        step("Look at it differently", "The same numbers, seen differently",
             """You can look at the same box in different ways. As an album with two photos, or as two long rows with sixty numbers each. Nothing is copied for that, it is just another way of looking. This makes it very quick. But there is a trap. If we change the first number in the long row, it has changed in the album as well. It is one and the same number in memory! If you want your own, you have to ask for a copy explicitly. A surprising number of strange mistakes come from
             here.""", flow(("the album", "cold"), ("the same numbers", "ok"), ("two long rows", "cold"), box_w=165), "two views, one memory"),
        step("Tables that stretch", "Tables that stretch",
             """Here is something that you will see all the time. There are three prices, for a child, a student and an adult. And two kinds of days: on normal days you pay the full price, on Wednesdays half of it. How much is it for everybody on every day? You simply write: prices times days. The library stretches both of them until they fit, and gives you a table with six prices. You need no loop. It is short, it is fast, and with a little practice, you can read it at
             once.""", dict(type="grid", rows=[["2", "1"], ["3", "1.5"], ["5", "2.5"]], row_labels=["child", "student", "adult"], col_labels=["normal", "Wednesday"], cell_w=100, marks={f"{r},{c}": "ok" for r in range(3) for c in range(2)}), "three prices times two kinds of days"),
        step("How exactly do you write", "How exactly do you write?",
             """How exactly do you write a number down? One third, with seven digits after the point, or with three? Exact numbers need more room. A million weights take four megabytes at normal precision, two with half, and one with a quarter. For a small network, that does not matter. But large models have many billions of weights. Then precision decides whether the model fits into your computer at all. The good news is that networks are quite tolerant. They hardly notice if their weights are a bit
             rough.""", bars([("very exact", 8, "bad", "8 MB"), ("normal", 4, "hi", "4 MB"), ("half", 2, "ok", "2 MB"), ("a quarter", 1, "ok", "1 MB")], w=300, title="a million weights"), "rougher numbers need less room"),
        step("Building blocks", "Building blocks",
             """Networks are built like houses made of toy bricks. We make a brick of our own: weigh, bend, weigh, and add what came in at the start. Then we put several of them in a row, with an entrance in front, and an answer at the end. The library finds all the weights by itself, no matter how deep inside they are. Here, there are twelve tables with two thousand three hundred weights. For a much larger network, you change only one number: how many bricks there are. The largest models in the world are built in exactly this
             way.""", flow(("entrance", "cold"), ("brick", "hi"), ("brick", "hi"), ("answer", "ok"), box_w=125), "larger means more bricks, not other ones"),
        step("The same training on another chip", "A chip for games",
             """And now to the graphics chip. The processor of your computer is like a few professors: they are very clever, but there are only a few of them. A graphics chip is like thousands of school children, each of whom can only do simple sums. It was built to colour millions of points on a screen at once. But networks also consist of nothing but simple sums! You move the network and the data over there, with one word for each, and the training is the same. Our test gives the same result on both
             chips.""", dict(type="grid", rows=[["few", "many thousand"], ["very clever", "simple sums"], ["everything", "large tables"]], row_labels=["workers", "each one is", "good for"], col_labels=["processor", "graphics chip"], cell_w=140, marks={"2,1": "ok"}), "a few professors, or thousands of children"),
        step("An album of photos", "What to remember",
             """To sum up. A tensor is a table with any number of dimensions, and its shape tells you what is in it. If something goes wrong, look at the shapes first. Different views share the same numbers, unless you make a copy. Rougher numbers save memory. Networks are built from bricks, and the library finds all the weights in them. And if you have a graphics chip, move the network and the data there, always both. If you have none, just go on, for everything in this course also runs without
             one.""", flow(("shapes", "cold"), ("bricks", "hi"), ("a fast chip", "ok"), box_w=140), "look at the shapes first"),
    ]
