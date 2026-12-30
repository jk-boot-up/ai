"""The story of a stranger who learns words from their neighbours."""

import numpy as np
from course import bars, flow, step
from words import ANIMALS, FOODS, TOWNS, Words, texts

TITLE = "Word Embeddings"
SUBTITLE = "You shall know a word by the company it keeps. Then words become points, and you can even calculate with them."
ABOUT = """
For a counting machine, "dog" and "cat" are as different as "dog" and "Tuesday". It does not know that some words are related.

But related words have the same neighbours. If you count those and press the counts into a few numbers, each word becomes a point, and words with a similar meaning lie close together. Nobody has explained any of them.
"""
WORDS = [("embedding", "a word as a point: a short list of numbers"), ("context", "the neighbours of a word"), ("co-occurrence", "how often two words meet"), ("PPMI", "how much more often than by chance they meet"), ("singular value decomposition", "presses a large table into a few numbers"), ("analogy", "man is to woman as king is to what?")]
CODE = ["Words"]
CASES = [("Time to count n words, k neighbours", "O(n · k)", "O(n · k)", "O(n · k)"), ("Pressing v words into d numbers", "O(v² · d) for the best d", "O(v³) for all", "O(v³)"), ("Space", "O(v · d) at the end", "O(pairs that meet)", "O(v²)")]
MISTAKES = [("Using the plain counts", "Then \"the\" is everybody's best friend. Count what is surprising."), ("Forgetting to make all points equally long", "Then frequent words are close to everything"), ("Believing that close means the same", "Good and bad have the same neighbours, too")]
USE = ["To find related words without a dictionary"]
AVOID = ["Words with several meanings: the bank of a river and the bank with money get only one point"]
EXERCISES = [("Which words are the neighbours of \"cat\" in \"my cat is hungry\", up to two steps away?", "my, is, hungry."), ("Two words meet exactly as often as by chance. What is their surprise?", "ln(1) = 0."), ("How do you calculate \"man is to woman as king is to ...\"?", "woman - man + king, and then look for the closest word.")]
SOURCES = ["Firth, 1957: \"You shall know a word by the company it keeps\"; Church and Hanks, 1990; Levy and Goldberg, 2014."]
HERO = 3
COLOUR = {**dict.fromkeys(ANIMALS, "ok"), **dict.fromkeys(FOODS, "hi"), **dict.fromkeys(TOWNS, "cold")}


def field():
    w = Words(texts())
    names = ANIMALS + FOODS + TOWNS
    P = np.array([w[x] for x in names])
    P = P - P.mean(axis=0)
    u, s, _ = np.linalg.svd(P)
    xy = u[:, :2] * s[:2]
    r = np.random.default_rng(3).normal(0, .13, xy.shape)
    return dict(type="chart", x=(-1.3, 1.3), y=(-1.3, 1.3), w=380, h=280, xticks=[], yticks=[], points=[(float(a), float(b), COLOUR[n], n) for n, (a, b) in zip(names, xy + r, strict=True)])


def steps():
    return [
        step("Many simple sentences", "A stranger in a foreign land",
             """You come to a country whose language you do not know. Someone says: we feed the blop every morning. A little later: the blop sleeps in the garden. And: my blop is hungry and wants to play. Nobody has explained to you what a blop is. But you already know it must be some kind of animal! You found out from the words around it. Our computer is to learn in just the same way. It gets four thousand simple sentences, and not a single
             explanation.""", flow(("we feed the", None), ("blop", "hi"), ("every morning", None), box_w=140), "what could a blop be?"),
        step("Who are the neighbours", "Who are the neighbours?",
             """So the computer looks at the neighbours. For every word, it counts what stands within three steps to the left and right. Next to dog there are sleeps, across and runs. Next to cat: across, runs and hungry. Next to bread: cooks, kitchen and she. Do you notice something? Dog and cat have nearly the same neighbours, although they never meet themselves. They do the same things, in the same places. Bread, however, moves in quite different
             circles.""", dict(type="grid", rows=[["sleeps", "across", "runs"], ["across", "runs", "hungry"], ["cooks", "kitchen", "she"]], row_labels=["dog", "cat", "bread"], cell_w=100, marks={"0,1": "ok", "0,2": "ok", "1,0": "ok", "1,1": "ok"}), "dog and cat move in the same circles"),
        step("Often or surprising", "Often, or surprising?",
             """But the most frequent neighbour of dog is: the. That is worth nothing, because the stands next to everybody. So we ask a better question. Do two words meet more often than you would expect by chance? Dog and the meet one hundred and thirty times, but that is hardly surprising. Dog and feed meet only eighteen times, but that is very surprising, because feed is a rare word. So it counts almost three times as much. We only keep what is surprising, and the rest becomes
             zero.""", bars([("dog and the: 130 times", 1.02, "dim", "1.02"), ("dog and feed: 18 times", 2.69, "ok", "2.69"), ("dog and salt: never", 0, None, "0.00")], w=230, title="how surprising"), "rare meetings say more"),
        step("A few numbers for each word", "Words become points",
             """Now each word has a long list with eighty-eight numbers, one for each other word. We press that into only twelve. In doing so, words with similar lists slide to the same place. And then you see it: the animals lie together, the food in another corner, and the towns in one of their own. Closest to dog are cat, horse, rabbit and cow. Within a group, the likeness is zero point nine nine, and between the groups almost zero. No one ever told the computer what an animal
             is.""", field(), "animals, food and towns, each in their own corner"),
        step("Calculating with words", "Calculating with words",
             """And now something that amazed the whole world. You can calculate with these points! Take the point for woman, and subtract the one for man. What is left is the step from man to woman. Now add this step to king. Where do you arrive? At queen! From king to man, the step is the same as from queen to woman. And man is to woman as boy is to girl. So not only the places have a meaning, but also the directions between
             them.""", dict(type="chart", x=(0, 4), y=(0, 3), w=340, h=230, xticks=[], yticks=[], points=[(.8, .7, "cold", "man"), (2.9, .9, "hi", "woman"), (1, 2.2, "cold", "king"), (3.1, 2.4, "ok", "queen")], segments=[(.8, .7, 2.9, .9, "hi"), (1, 2.2, 3.1, 2.4, "hi")]), "the same step leads from king to queen"),
        step("Calculating with words", "Where this is wrong",
             """Before we get too excited, two warnings. Good and bad also have the same neighbours: the film was good, the film was bad. So they lie close together, although they are opposites. And if people write prejudices, the computer learns them, too. In many collections of text, doctor lay closer to man, and nurse closer to woman. The numbers are only a mirror of the texts. So close together does not mean the same, and not necessarily true. It only means: used in the same
             way.""", flow(("the film was", None), ("good or bad", "bad"), box_w=150), "opposites can be neighbours"),
        step("A few numbers for each word", "What to remember",
             """To sum up. You know a word by its neighbours. Count who stands next to whom, keep what is surprising, and press it into a few numbers. Then every word is a point, and words that are used alike lie close together. Even the directions have a meaning, so that you can calculate with words. Nobody had to explain a single one. In every language model of today, this is still the very first step: a word becomes a point in
             space.""", field(), "a word becomes a point"),
    ]
