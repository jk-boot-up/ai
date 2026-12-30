"""The story of a picture that is read like a sentence."""

from course import bars, flow, step
from tiles import cut, digits

TITLE = "Vision Transformer"
SUBTITLE = "Cut a picture into tiles, lay them in a row, and read them like the words of a sentence."
ABOUT = """
For pictures, there were special networks with little windows. Then somebody asked: what if we simply treat a picture like a text?

It works astonishingly well. Tiles take the place of words, and everything else stays as it was. This is why today's models can read text and look at pictures at the same time.
"""
WORDS = [("patch", "a tile: a small square piece of the picture"), ("class token", "an extra tile that collects everything and gives the answer"), ("patch embedding", "a tile becomes a row of numbers, like a word"), ("inductive bias", "what a network knows from its building plan, without learning it"), ("occlusion", "covering something up, to see how important it is")]
CODE = ["cut", "Viewer", "learn", "right", "important"]
CASES = [("Time for n tiles, d numbers", "O(n² · d)", "O(n² · d)", "O(n² · d)"), ("Tiles for a picture with side s, tiles with side k", "(s / k)²", "(s / k)²", "(s / k)²"), ("With few pictures", "worse than simple methods", "about equally good", "it needs very many to be ahead")]
BIGGER = "The first large vision transformers were trained with up to 300 million pictures. Ready-made ones can be used on a small computer, and trained a little further with your own pictures."
MISTAKES = [("Leaving out the places", "Then the picture is only a heap of tiles"), ("Very small tiles", "Half the side means four times as many tiles, and sixteen times as many looks"), ("Training it from nothing with few pictures", "Take a ready-made one, or a network with windows")]
USE = ["With a great many pictures, or with a ready-made model", "If text and pictures are to be understood together"]
AVOID = ["Few pictures, and no ready-made model"]
EXERCISES = [("A picture has 224 by 224 points, and a tile 16 by 16. How many tiles are there?", "14 · 14 = 196."), ("Why does the network without places give the same answer for mixed-up tiles?", "It only sees which tiles there are, and not where they were."), ("Which columns of the picture hardly matter here?", "The outer ones: the digits are in the middle.")]
SOURCES = ["Dosovitskiy and others, *An Image is Worth 16x16 Words*, 2021. The digits come with scikit-learn."]
HERO = 0


def heat(rows, cell=26, title=None, text=False, fmt=None):
    d = dict(type="heat", rows=[[round(float(v), 2) for v in r] for r in rows], cell=cell, text=text, top=1.0)
    return d | ({"title": title} if title else {}) | ({"fmt": fmt} if fmt else {})


def steps():
    x, y, _, _ = digits()
    tiles = cut(x)[2]
    rows = [["0%", "4%", "32%", "0%"], ["0%", "26%", "30%", "0%"], ["2%", "7%", "16%", "0%"], ["0%", "14%", "44%", "0%"]]
    return [
        step("Cut a picture into tiles", "Cut a picture into tiles",
             """Until now, our words were looking at each other. Then somebody had a bold idea: what if we treat a picture like a sentence? Let us try it with a handwritten six. It has eight by eight points. We cut it into little tiles, each two by two points. That makes sixteen tiles. Now we lay them in a row, line by line, as you read a page. And every tile becomes a row of numbers, just as each word did. From here on, the machine no longer knows that it is a picture. For it, this is a sentence with sixteen
             words.""", dict(type="group", items=[heat(x[2], 22, "the picture"), heat([t.tolist() for t in tiles[:8]], 22, "the first tiles")]), "sixteen tiles are like sixteen words"),
        step("Read it like a sentence", "Read it like a sentence",
             """The rest is what you already know. The tiles look at each other, with the same bricks as before. An empty tile at the front goes along with them. It has nothing to show, but it collects what the others have found. In the end, only this one is asked: which digit is it? Before the training, ten percent are right, so it is only guessing. Afterwards, it is ninety-six percent of the new pictures. We did not have to invent anything for that. The same building plan that wrote stories can now read
             handwriting.""", flow(("a collector and 16 tiles", "cold"), ("the same bricks", "hi"), ("a six!", "ok"), box_w=175), "the same plan reads handwriting"),
        step("Do the places matter", "Shake the picture",
             """Do the tiles have to know where they come from? We train two networks for a short time, one with places and one without. With them, it is ninety-two percent, and without, only sixty. And now we do something mean. We shake the pictures so that all the tiles are mixed up. The network with places is completely confused, with only four percent. The other one still gets sixty, exactly as before. It did not notice anything at all! For it, a picture was never more than a heap of tiles. For seeing, it is important where something
             is.""", dict(type="grid", rows=[["92%", "4%"], ["60%", "60%"]], row_labels=["with places", "without places"], col_labels=["in order", "mixed up"], cell_w=125, marks={"0,0": "ok", "0,1": "bad", "1,0": "hi", "1,1": "hi"}), "without places, it is only a heap"),
        step("Large or small tiles", "Large or small tiles?",
             """How large should a tile be? With large tiles, there are only four of them, and they are quickly done. But each one contains so much that the details get lost. If we take every single point as a tile, there are sixty-four. Then each brick needs more than four thousand looks in place of twenty-five. For a real photo with many thousands of points, that would be hopeless. So people take tiles of about sixteen by sixteen points. A photo then has around two hundred of them, as many as a short text has
             words.""", bars([("4 large ones", 25, "ok", "25"), ("16 medium ones", 289, "ok", "289"), ("64 tiny ones", 4225, "bad", "4,225")], w=280, title="looks in each brick"), "small tiles are expensive"),
        step("Which tiles are important", "Where does it look?",
             """What is important to the network in a picture? We cover up one tile after the other, and count how many more pictures it gets wrong. For the tiles at the left and right edge, almost nothing happens. There is never anything there. In the middle, it is a different story. If one certain tile at the bottom is missing, forty-four percent more go wrong! That is where a two has its foot, and a nine has only a thin line. With such a test, you can check whether a network looks at the right thing. In medicine, that can be
             vital.""", dict(type="grid", rows=rows, cell_w=70, marks={"0,2": "bad", "1,1": "bad", "1,2": "bad", "3,2": "bad", "2,2": "hi", "3,1": "hi"}, title="how much worse without this tile"), "the middle is important, and the edge is not"),
        step("With few pictures", "It has to learn to see first",
             """Is this the best way to deal with pictures, then? Not always. With only a hundred examples, our transformer reaches seventy-nine percent. The simplest method of all, take the most similar picture that you know, reaches eighty-nine! And even with all the pictures, it is no better. The reason: this network does not know that neighbouring points belong together. It has to find that out for itself. Networks with little windows have it built in. Only with millions of pictures does the transformer overtake them. Then the freedom to look anywhere becomes an
             advantage.""", dict(type="grid", rows=[["79%", "89%"], ["97%", "98%"]], row_labels=["100 pictures", "1,300 pictures"], col_labels=["transformer", "the most similar"], cell_w=130, marks={"0,0": "bad", "0,1": "ok", "1,0": "ok", "1,1": "ok"}), "with few pictures, simple methods win"),
        step("Read it like a sentence", "What to remember",
             """To sum up. Cut a picture into tiles, lay them in a row, and the same machine that reads sentences can also read pictures. The tiles need their places, or the picture is only a heap. Small tiles show more, but cost much more. And with few pictures, other methods are better. The greatest thing about it is something else, though. If pictures and words can be read in the same way, a single model can do both. So far, our networks have read and recognised. In the next chapter, they create pictures that have never
             existed.""", flow(("words", "cold"), ("tiles", "hi"), ("one model for both", "ok"), box_w=150), "words and pictures in one model"),
    ]
