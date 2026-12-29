"""The story of four friends whose tastes become arrows."""

from course import bars, step
from demo import FRIENDS

TITLE = "Vectors and Similarity"
SUBTITLE = "Which two friends like the same films? A taste becomes a list of numbers, and two lists can be compared."
ABOUT = """
A vector is a list of numbers, and you can think of it as an arrow. If two arrows point in the same direction, the two things behind them are alike. This one
idea is everywhere in AI: words, pictures, songs and customers all become vectors, and "similar" means "pointing the same way".

The tool for it is the dot product: multiply place by place, and add up. It is the calculation that a computer does most often when it runs a language model.
"""
WORDS = [("vector", "a list of numbers, seen as an arrow"), ("dot product", "multiply the numbers place by place, and add the results up"), ("length, or norm", "how long the arrow is"),
         ("cosine similarity", "the dot product, divided by both lengths: from -1 (opposite) over 0 (nothing in common) to 1 (same direction)"),
         ("dimension", "how many numbers a vector has: 2 here, several hundred for a word in a language model")]
CODE = ["dot", "length", "cosine", "most_alike"]
CASES = [("Time for two vectors of n numbers", "O(n)", "O(n)", "O(n)"), ("Time to find the best of p people", "O(p · n)", "O(p · n)", "O(p · n): each one has to be looked at"), ("Space", "O(1)", "O(1)", "O(n) for the distance"),
         ("Quality", "numbers that describe the taste well", "a few numbers are guessed", "numbers that say nothing: the angle means nothing either")]
NOTE = "Looking at every person is too slow for a million people. The project about vector indexes shows how to find the nearest ones without looking at all."
MISTAKES = [("Using the distance when only the taste matters", "Ben likes the same films as Ann, only less strongly. The angle sees that, the distance does not."), ("Dividing by a length of zero", "Somebody without any opinion has no direction; treat that case yourself"),
            ("Numbers of very different sizes, such as age and income", "Bring them to the same scale first, or the large one decides alone")]
USE = ["Comparing things that can be described by numbers", "Searching by meaning, recommending, finding doubles"]
AVOID = ["When the size matters too, such as for real distances on a map"]
EXERCISES = [("Eve likes action films with 0 and love stories with 3. Who is most like her?", "Cleo: (1 · 0 + 4 · 3) / (4.12 · 3) = 0.97."), ("What is the dot product of an arrow with itself?", "Its length, multiplied by itself."),
             ("Can two people have a cosine of 1 and still be far apart?", "Yes. Ann and Ben point in the same direction, and are 2.1 apart.")]
SOURCES = ["The friends are made up for this project."]
HERO = 0


def plane(names, extra=()):
    marks = {"Ann": "hi", "Ben": "ok", "Cleo": "new", "Dan": "bad"}
    return dict(type="chart", x=(-5, 5), y=(-5, 5), w=430, h=430, xlabel="likes action films", ylabel="likes love stories",
                segments=[(0, 0, *FRIENDS[n], marks[n], "head") for n in names] + list(extra), points=[(*FRIENDS[n], marks[n], n) for n in names], r=5)


def steps():
    return [
        step("A person becomes a list of numbers", "Can you calculate with a taste?",
             """Four friends want to go to the cinema. Ann, Ben, Cleo and Dan. Which two of them should go together? We ask each one two questions: how much do you like action
             films, and how much do you like love stories? The answer is a number from minus five, for hating them, to plus five, for loving them. Ann says four and one. Ben says two
             for action, and one half for love stories. Cleo says one and four. And Dan says minus four and minus one, so he hates both. Such a list of numbers is called a vector. Imagine a map, and draw an arrow
             from the middle to the place that the two numbers name. Every taste is now an arrow.""", plane(FRIENDS), "every taste is an arrow"),
        step("The distance between two people", "Is the nearest one the most alike?",
             """How do we compare two arrows? The simple idea is to measure how far apart their tips are, with a ruler. From Ann to Ben it is about two. From Ann to Cleo it is about four. So Ann
             is closer to Ben, and that sounds right. But there is something odd. Ben likes exactly the same things as Ann, action much more than love stories. He is just less excited about
             everything. Should that count as a difference? For choosing a film, no. We need a measure that looks at the direction of the arrows, and not at how long they
             are.""", plane(["Ann", "Ben", "Cleo"], [(4, 1, 2, .5, "hi"), (4, 1, 1, 4, "muted")]), "2.1 to Ben, 4.2 to Cleo"),
        step("Multiply place by place, and add up", "Multiply, then add up",
             """There is a small calculation that does it, called the dot product. Take two lists. Multiply the first numbers, multiply the second numbers, and add the results up. For Ann and Ben: four
             times two is eight, and one times a half is a half. Together that is eight and a half. Why does this measure similarity? If both like the same thing, both numbers are large, and the product is very
             large. If one loves what the other hates, the product is negative. For Ann and Cleo we get four plus four, so eight. For Ann and Dan it is minus sixteen minus one, so minus seventeen. The sign already tells
             us that Dan is the opposite of Ann.""", dict(type="grid", rows=[["4 × 2", "1 × 0.5", "8.5"], ["4 × 1", "1 × 4", "8"], ["4 × -4", "1 × -1", "-17"]], row_labels=["Ben", "Cleo", "Dan"],
             col_labels=["action", "love", "together"], cell_w=110, marks={"0,2": "ok", "1,2": "ok", "2,2": "bad"}), "Ann, compared with the other three"),
        step("Only the direction counts", "Only the direction counts",
             """Now look at the results again. Ben got eight and a half, and Cleo got eight. That is almost the same, although Ben is clearly more like Ann! The reason is that Cleo's arrow is much longer. So we take the
             length out: we divide by the length of both arrows. What is left is a number between minus one and one, called the cosine. One means the same direction. Zero means nothing in common. Minus
             one means exactly opposite. For Ann and Ben it is one, although Ben is less excited. For Ann and Cleo it is about one half. And for Ann and Dan it is minus one.""",
             bars([("Ann and Ben", 1.0, "ok", "1.00"), ("Ann and Cleo", .47, "hi", "0.47"), ("Ann and Dan", -1.0, "bad", "-1.00")], w=260, top=1), "the cosine of the angle"),
        step("Who goes to the cinema with whom", "Who goes with whom",
             """Now the answer is easy. For each friend, we work out the cosine with all others, and take the largest. Ann and Ben go together, with a perfect one. Cleo is most like Ann and Ben, with one half, so she might join
             them for a film with a bit of both. Dan is not like anybody. Even his best match is negative, and that is worth noticing. The most similar one is not always similar! A program that recommends something should
             be able to say: I have found nothing that fits.""", plane(FRIENDS), "Ann and Ben point the same way"),
        step("The same with many numbers", "From two numbers to hundreds",
             """Two numbers are not much for a taste. But the calculation does not care how many there are. With three hundred numbers we cannot draw the arrow any more, and still we can multiply, add up, and divide. That is just what modern
             programs do: a word or a picture becomes several hundred numbers, and things with a similar meaning point in similar directions. In our demo, one person is compared with two thousand others at
             once. And a surprise: strangers with random tastes have almost nothing in common. So if two long arrows do point the same way, it is hardly ever luck.""",
             dict(type="flow", steps=["a film, a word, a song", ("hundreds of numbers", "hi"), ("same direction?", "ok")], box_w=230), "the same idea, with more numbers"),
        step("Only the direction counts", "What to remember",
             """To sum up. A vector is a list of numbers, and you can picture it as an arrow. The dot product multiplies place by place, and adds up. Divide it by both lengths, and you get the cosine: one for the same direction, zero for nothing in
             common, minus one for opposite. Similar things point the same way. If you keep only one idea from the whole mathematics of this field, keep this one, because search, recommendations and language models are all built on it.""",
             plane(["Ann", "Ben", "Dan"]), "similar things point the same way"),
    ]
