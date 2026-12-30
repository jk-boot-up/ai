"""The story of a trained nose, and of twins in drawers."""

from course import bars, flow, step

TITLE = "Training Data with Libraries"
SUBTITLE = "Three thousand pages, and more than four million possible pairs. Fingerprints and drawers find the twins in a moment."
ABOUT = """
With ten pages, simple rules were enough, and we could compare everybody with everybody. With thousands or billions, neither works.

So a small model learns to smell good texts. And a very beautiful trick finds copies without comparing them: fingerprints and drawers.
"""
WORDS = [("classifier", "the nose: sorts texts into good and bad"), ("MinHash", "a fingerprint of a text: similar texts have similar ones"), ("locality-sensitive hashing", "drawers: what is similar lands in the same one"), ("hashing", "turning words into numbers without keeping a list"), ("recall", "how many of the copies were found")]
CODE = ["text_of", "pile", "nose", "prints", "twins", "without_twins"]
CASES = [("Time for the fingerprints, n texts of length m, k numbers", "O(n · m · k)", "the same", "the same"), ("Comparisons", "O(n)", "O(n + pairs of twins)", "O(n²), if all are alike"), ("Space", "O(n · k)", "O(n · k)", "O(n · k)")]
MISTAKES = [("Judging the nose with the pages from which it has learned", "Always test it with others"), ("Drawers that are too narrow", "Then slightly changed copies are missed. Several parts of the fingerprint give several chances."), ("The nose only likes one kind of text", "It learns the taste of those who judged. Let different people do it.")]
USE = ["For all large collections: texts, pictures, customer data"]
AVOID = ["A few hundred texts: there, comparing everybody with everybody is fast enough"]
EXERCISES = [("How many pairs are there among 3,000 pages?", "3,000 · 2,999 / 2 = 4,498,500."), ("Two texts share 75% of their word groups. How many of 64 numbers are the same, on average?", "48."), ("Why are there 16 drawers for each text, and not only one?", "If one part of the fingerprint is different, another one may still be the same.")]
SOURCES = ["Broder, *On the Resemblance and Containment of Documents*, 1997; Penedo and others, *The FineWeb Datasets*, 2024."]
HERO = 3


def steps():
    return [
        step("A larger pile", "A larger pile",
             """Now there are three thousand pages. About half of them are good, and the rest are adverts. More than a quarter are copies of another page, with a few words changed. The pages are invented, so that we know exactly what is what, and can check ourselves. With real pages, it would be the same, only dirtier. Simple rules are no longer enough here. An advert can be written quite properly, without capital letters. You notice only from the sound of it that somebody wants to sell you something. But how do you write a rule for a
             sound?""", dict(type="group", items=[bars([("good", 52, "ok", "52%"), ("adverts", 48, "bad", "48%")], w=150, top=100, title="what they are"), bars([("originals", 73, "ok", "73%"), ("copies", 27, "bad", "27%")], w=150, top=100, title="where they come from")]), "adverts and copies, well hidden"),
        step("A nose for good texts", "A nose for good texts",
             """You do not write a rule. You let a small model learn to smell. People read two hundred pages, and say for each one: good, or not good. From this, the model learns which words belong to which side. Then it judges the other two thousand eight hundred, and in our small world, it is always right. In the real world, that is harder, of course. But it is done in the same way. People judge a few thousand pages, and the nose sorts billions. One should remember, though, that the nose has the taste of its
             teachers.""", flow(("people judge 200", "cold"), ("the nose learns", "hi"), ("it sorts thousands", "ok"), box_w=160), "it has the taste of its teachers"),
        step("Find the twins", "Everybody with everybody?",
             """Next, the copies. By hand, we compared every page with every other one. With three thousand pages, that would be four and a half million comparisons. That is still possible. With one million pages, it would be five hundred billion! Nobody can wait for that. Think of a large lost property office. If somebody asks for a blue umbrella, you do not search all the shelves. You go straight to the drawer with the blue umbrellas. Can we build such drawers for texts, too? So that almost equal texts always land in the same
             one?""", dict(type="grid", rows=[["45"], ["4.5 million"], ["500 billion"]], row_labels=["10 pages", "3,000 pages", "1 million pages"], cell_w=150, marks={"0,0": "ok", "1,0": "hi", "2,0": "bad"}, title="comparisons"), "too many pairs to compare"),
        step("The fingerprint", "A fingerprint for texts",
             """For that, each text gets a fingerprint of sixty-four numbers. It is made in such a way that similar texts get similar fingerprints. How does that work? Imagine that you shuffle all the word groups in the world, and note which one of this text comes first. If two texts share most of their groups, it is usually the same one. Then you shuffle again, sixty-four times. A page and its copy agree in ninety-eight percent of the numbers. With a different page, it is zero. So a long text has become a tiny
             card.""", bars([("with its copy", 98, "bad", "98%"), ("with another page", 0, "ok", "0%")], w=280, top=100, title="equal numbers in the fingerprint"), "a long text becomes a tiny card"),
        step("Find the twins", "Into the drawers",
             """Now to the drawers. We cut each fingerprint into sixteen parts. Each part says into which drawer a copy of the card goes. So every text lies in sixteen drawers. Twins agree in so many numbers that they meet in at least one of them. And only those who meet are compared. In place of four and a half million comparisons, there were only about eleven and a half thousand! All the copies were found, and only five honest pages were thrown away by mistake. That is a really good
             deal.""", bars([("everybody with everybody", 4498, "bad", "4,498,500"), ("with drawers", 11.5, "ok", "11,525")], w=260, title="comparisons"), "only those who meet are compared"),
        step("What is left", "What is left?",
             """In the end, we put both together. Of three thousand pages, one thousand one hundred and thirty-two are left, and all of them are good. That makes about ninety-five thousand words, as many as in one book. A large language model reads more than ten million times as much. If a person wanted to read that, day and night, without sleeping, it would take them over ten thousand years. That is why nobody can check it all by hand. The machines that choose decide what the great model will think of the
             world.""", flow(("3,000 pages", "bad"), ("a nose and drawers", "hi"), ("1,132 good ones", "ok"), box_w=160), "as many words as in one book"),
        step("Find the twins", "What to remember",
             """To sum up. With large piles, a small model learns from a few judged pages what a good text looks like. For the copies, every text gets a fingerprint, and similar texts get similar ones. With drawers, only those are compared that have a chance of being twins. Both ideas are useful for much more than language models, for example for photos or customer lists. And do not forget that whoever chooses the texts also chooses the taste of the model. Now we have clean text. In the next project, a model finally gets to read
             it.""", flow(("a nose", "cold"), ("fingerprints", "hi"), ("drawers", "ok"), box_w=145), "a nose, fingerprints and drawers"),
    ]
