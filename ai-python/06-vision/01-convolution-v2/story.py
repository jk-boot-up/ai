"""The story of sixteen windows and a secret."""

from course import bars, flow, step

TITLE = "Convolution with PyTorch"
SUBTITLE = "Sixteen windows slide over a colour photo at the same time. And one secret window is found out."
ABOUT = """
In the library, many windows work at once, and they see all colours. The most important step comes next: we no longer choose the weights. They are learned from examples.

You also learn to work out the size of the results, how far a single answer can see, and how to save most of the weights.
"""
WORDS = [("channel", "a colour, or later the answers of one window"), ("receptive field", "how large a piece of the photo one answer depends on"), ("dilation", "a window with gaps, that sees further with the same weights"), ("depthwise convolution", "each window looks at only one channel"), ("1 by 1 convolution", "mixes the channels, point by point")]
CODE = ["out_size", "learn_window", "sees", "chain"]
CASES = [("Weights, window k by k, a channels in, b out", "split: a·k² + a·b", "a·b·k²", "a·b·k²"), ("Time, n points", "O(n · weights)", "O(n · weights)", "O(n · weights)"), ("How far L windows of 3 see", "2·L + 1", "with shrinking: doubles each time", "2·L + 1")]
MISTAKES = [("Colours at the end: rows, columns, colours", "PyTorch wants examples, colours, rows, columns"), ("The size does not fit", "Use the formula: (n + 2·border - window) / step + 1, rounded down"), ("One large window in place of several small ones", "Two of size 3 see as far as one of 5, but with fewer weights and one more bend")]
USE = ["As the first layers for everything that has neighbours: photos, sound, time series"]
AVOID = ["When far apart points matter from the start"]
EXERCISES = [("32 colours in, 64 windows of 3 by 3. How many weights are there?", "32·64·9 + 64 = 18,496."), ("A photo has 160 columns, the window is 3 wide, the border 1, the step 2. What comes out?", "80 columns."), ("How far do three small windows in a row see?", "7 points.")]
SOURCES = ["The photo \"China\" is by the user ultraorange_raf, licence CC BY 2.0, and comes with scikit-learn.", "Chollet, *Xception*, 2017, and Howard and others, *MobileNets*, 2017, for the split form."]
HERO = 2


def table(rows, marks=None):
    return dict(type="grid", rows=rows, cell_w=58, cell_h=44, marks=marks or {})


def steps():
    return [
        step("Sixteen windows at once", "Sixteen windows at once",
             """One window asks one question. But a photo raises many questions! So we let sixteen windows slide at the same time. Each of them looks at all three colours, red, green and blue, and gives its own answers. A photo with three layers becomes a stack with sixteen. For all of that, four hundred and forty-eight weights are enough. If we joined every point with every other point, as in an ordinary network, we would need almost fourteen billion. No computer at home could hold them. The small window makes seeing possible in the first
             place.""", dict(type="grid", rows=[["448", "13,807,068,160"]], col_labels=["sixteen windows", "everything with everything"], cell_w=200, marks={"0,0": "ok", "0,1": "bad"}, title="weights"), "small windows, used everywhere"),
        step("How large is the result", "How large is the result?",
             """If you build such networks, you will ask one question all the time. How large is what comes out? A window that is three points wide cannot stand on the very edge, so one hundred and sixty columns become one hundred and fifty-eight. If you put a border of zeros around the photo, it stays the same. If the window takes steps of two, only half of it is left. There are also windows with gaps, which see further with the same number of weights. If a program complains, it is nearly always because of these
             sizes.""", bars([("plain", 158, None, "158"), ("with a border", 160, "ok", "160"), ("steps of two", 80, "hi", "80"), ("with gaps", 156, None, "156")], w=300, title="columns, from a photo with 160"), "work out the size before you build"),
        step("A secret window", "A secret window",
             """Now comes the most important step. Somebody has changed a photo with a secret window. We have the photo before and after, but we do not know the weights. Can we find them out? We begin with random weights, slide, compare with the finished photo, and take a small step against the mistake. You know this from all the other networks. After three hundred steps, the window is there: minus one, zero, one, and in the middle row minus two, zero, two. That was the one that finds edges! Nobody has told the network
             that.""", dict(type="group", items=[table([["?", "?", "?"]] * 3), table([["-1.1", "0.1", "1.0"], ["-1.8", "-0.1", "1.9"], ["-1.1", "0.0", "1.1"]], {f"{r},{c}": "ok" for r in range(3) for c in range(3)})]), "learned from the photo before and after"),
        step("How far does one answer see", "How far does it see?",
             """One small window only sees three points. How could it ever recognise a face? The trick is to put several in a row. The next one looks at the answers of the first, and so it sees five points of the photo. With four, there are nine. It gets much faster if you make the picture smaller in between. Then four windows already see forty-six points. So the first layers see edges, the next ones corners and circles, and later ones an eye, and at the end a whole face. Each builds on what those before have
             found.""", bars([("one window", 3, None, "3"), ("four in a row", 9, "hi", "9"), ("four, with shrinking", 46, "ok", "46")], w=280, title="points that one answer sees"), "from edges to eyes to faces"),
        step("The same with fewer weights", "The same with fewer weights",
             """On a phone, every weight counts. So people split the work in two. First, each window looks at only one layer. After that, a tiny window of one single point mixes the layers with each other. In the large step, there would have been eighteen thousand weights. In two steps, there are two and a half thousand, about an eighth. The results are nearly as good. That is why your phone can recognise faces without sending the photo anywhere. A small idea, and suddenly it fits into your
             pocket.""", bars([("one large step", 18496, "bad", "18,496"), ("split in two", 2432, "ok", "2,432")], w=300, title="weights"), "look first, then mix"),
        step("A secret window", "What to remember",
             """To sum up. In a real network, many windows slide at the same time, and each makes its own layer of answers. The number of weights does not depend on the size of the photo. The weights are not set by a human being, but learned from examples, and often windows for edges come out by themselves. If you put several in a row and make the picture smaller in between, they see further and further. And if you split the work, you save most of the weights. Now we have everything that we need to learn to
             see.""", flow(("photo", "cold"), ("many windows", "hi"), ("smaller", None), ("again", "hi"), box_w=125), "windows that are learned, one after another"),
    ]
