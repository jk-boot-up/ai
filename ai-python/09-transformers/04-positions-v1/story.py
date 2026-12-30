"""The story of a dog, a man and a bite."""

from course import bars, flow, step
from places import clocks

TITLE = "Positions"
SUBTITLE = "The dog bites the man, or the man bites the dog? The same words, but in another order. So every word needs a place."
ABOUT = """
Self-attention looks at who is there, but not at where they stand. For it, a sentence is a bag full of words.

There are two beautiful ideas to repair that, and both of them have to do with clocks: give every place the hands of several clocks, or turn the words themselves.
"""
WORDS = [("position", "the place of a word in the text"), ("sinusoidal encoding", "every place gets the hands of several clocks"), ("rotary encoding", "the words themselves are turned, further and further"), ("relative position", "how far apart two words are, no matter where")]
CODE = ["clocks", "turn", "points", "meaning"]
CASES = [("Time for n words, d numbers", "O(n · d)", "O(n · d)", "O(n · d)"), ("Space", "O(1), if it is calculated when needed", "O(n · d)", "O(n · d)"), ("Weights to learn", "0", "0", "0")]
MISTAKES = [("Simply adding the number of the place", "Large numbers drown out the meaning of the word"), ("All clocks at the same speed", "Then the places repeat after one turn"), ("Turning the content as well", "Only turn the question and the label. The content stays as it is.")]
USE = ["Turning in nearly all new language models"]
AVOID = ["If the order really does not matter, for example for a bag of ingredients"]
EXERCISES = [("What does the first place (0) get from every clock?", "0 and 1: all hands stand at the start."), ("A word is turned by 30 degrees for each place. How far apart are the turns of places 5 and 8?", "90 degrees, just as for places 105 and 108."), ("Why does turning not change how long a word is?", "A hand does not get longer or shorter when it turns.")]
SOURCES = ["Vaswani and others, *Attention Is All You Need*, 2017, for the clocks; Su and others, *RoFormer: Enhanced Transformer with Rotary Position Embedding*, 2021, for turning."]
HERO = 2


def hands():
    c = clocks(60)
    return [([(p, float(c[p, i])) for p in range(0, 41)], m, n) for i, m, n in ((0, "cold", "fast"), (4, "hi", "slower"), (10, "ok", "slow"))]


def steps():
    return [
        step("Who bites whom", "Who bites whom?",
             """The dog bites the man. That is annoying. The man bites the dog. That would be in the newspaper! The two sentences have exactly the same words, only in another order. For us, it makes a huge difference. But when the word bites looks around in both sentences, it sees the same: a dog, a man, and the word the, twice. We have checked it, and exactly the same numbers come out. So for our method, a sentence is only a bag full of words. We have to tell each word where it
             stands.""", dict(type="grid", rows=[["the", "dog", "bites", "the", "man"], ["the", "man", "bites", "the", "dog"]], cell_w=78, marks={"0,1": "hi", "1,4": "hi", "0,4": "ok", "1,1": "ok"}), "the same words, but not the same story"),
        step("Just number the places", "Why not just count?",
             """The first idea is obvious. The first word gets a one, the second a two, and so on. We simply add this number to the word. For a short sentence, that works. But the thousandth word would get a thousand! The meaning of a word consists of small numbers, mostly around zero or one. A thousand would drown them out, like a brass band next to somebody who is whispering. And in a text that is longer than all those before, there would be numbers that the network has never seen. So we need something that stays
             small.""", bars([("the meaning", 1, "ok", "about 1"), ("place 1,000", 100, "bad", "1,000")], w=280, title="how loud is it?"), "the place would drown out the word"),
        step("The hands of many clocks", "The hands of many clocks",
             """How do you show a large number with small means? A clock does it every day! The second hand turns quickly, the minute hand slowly, and the hour hand very slowly. No hand ever gets longer, and still every moment of the day looks different. We do exactly the same. Every place in the text gets the hands of several clocks. One turns fast, and the others more and more slowly. All numbers stay between minus one and one. And among a hundred places, no two look the
             same.""", dict(type="chart", x=(0, 40), y=(-1.2, 1.2), xlabel="place in the text", ylabel="hand", xticks=[(0, "0"), (20, "20"), (40, "40")], yticks=[(-1, "-1"), (0, "0"), (1, "1")], lines=hands()), "fast hands and slow hands"),
        step("The hands of many clocks", "Neighbours look alike",
             """The clocks have another nice property. Five minutes past three and six minutes past three look almost the same. Neighbouring places are alike in just the same way. In our example, neighbours have seven point three points in common. Five places apart, it is three point eight. Forty places apart, there is nothing left. So the network can see not only that two words stand at different places. It also gets a feeling for whether they are near to each other or far apart. And for language, that is
             important.""", bars([("neighbours", 7.3, "ok", "7.3"), ("five apart", 3.8, "hi", "3.8"), ("forty apart", 0, "bad", "-0.1")], w=280, title="how alike two places are"), "what is close together looks alike"),
        step("Turn the words themselves", "Turn the words themselves",
             """There is an even more elegant idea. We do not add anything to the word. We turn the word itself, like the hand of a clock. The first one stays as it is, the next one is turned a little, and the one after that a little more. If two words are compared, only the difference between their turns counts. Whether they stand at the beginning of the book or fifty places later, it comes out the same. We have checked that. With the added clocks, it is not so. And no word gets longer or shorter by being
             turned.""", dict(type="grid", rows=[["no", "yes"]], col_labels=["clocks added", "words turned"], cell_w=140, marks={"0,0": "bad", "0,1": "ok"}, title="the same, fifty places later?"), "only the distance counts"),
        step("Now it can tell", "What to remember",
             """To sum up. Self-attention does not know the order of the words, so every word has to learn its place. Simply counting makes the numbers too large. The hands of several clocks stay small, and still show each place clearly. If we add them, bites sees something different in both sentences, and the dog and the man are no longer mixed up. It is even more elegant to turn the words themselves, because then only the distance counts. Nearly all new language models do that. What is the use of it? We will test it on longer
             texts.""", flow(("the word", "cold"), ("and its place", "hi"), ("who bites whom", "ok"), box_w=145), "a word and its place belong together"),
    ]
