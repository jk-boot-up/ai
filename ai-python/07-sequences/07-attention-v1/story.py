"""The story of a librarian who looks at the shelves that fit best."""

from course import bars, flow, step

TITLE = "Attention"
SUBTITLE = "A question looks at all the labels, and takes most from where it fits best. This idea changed everything."
ABOUT = """
When you look for something in a library, you do not learn the whole library by heart. You have a question, you read the labels on the shelves, and you go where they fit.

Attention does exactly this with numbers. It is the most important idea in this chapter, and the heart of all large language models. And it fits into three lines.
"""
WORDS = [("query", "the question: what am I looking for?"), ("key", "the label: what is here?"), ("value", "the content: what do I get here?"), ("dot product", "the points: how well do a question and a label fit?"), ("softmax", "turns points into shares that add up to 1"), ("attention weights", "the shares: how much it looks at each place")]
CODE = ["attend", "Copier"]
CASES = [("Time, q questions, n places, d numbers", "O(q · n · d)", "O(q · n · d)", "O(q · n · d)"), ("Space for the shares", "O(q · n)", "O(q · n)", "O(q · n)"), ("Steps from any place to any other", "1", "1", "1: distance does not matter")]
MISTAKES = [("Taking the points as they are", "With many numbers, they get huge, and only one place is seen. Divide by the root of how many there are."), ("The shares add up to 1 in the wrong direction", "Each question must share out its own attention"), ("Forgetting the places", "Attention does not know the order. Tell it where each thing is.")]
USE = ["Whenever the right thing can be anywhere"]
AVOID = ["Extremely long rows: everybody looks at everybody, and that is expensive"]
EXERCISES = [("All points are the same. What are the shares of five shelves?", "20% each. It takes the average."), ("Why is a mix better than the single best place?", "A mix has a slope everywhere, so it can be learned."), ("What are the question, label and content in a dictionary?", "The word you are looking for, the entries in bold, and the explanations.")]
SOURCES = ["Bahdanau, Cho and Bengio, *Neural Machine Translation by Jointly Learning to Align and Translate*, 2015; Vaswani and others, *Attention Is All You Need*, 2017."]
HERO = 1


def shares(vals, title=""):
    return bars([(n, v, "ok" if v == max(vals) else None, f"{v}%") for n, v in zip(("cooking", "baking", "travel", "maps", "poems"), vals, strict=True)], w=280, top=100, title=title)


def steps():
    return [
        step("A library with five shelves", "The librarian",
             """You come into a library, and say: I am looking for something about food. The librarian does not know all the books by heart. She does not need to. On each shelf, there is a label: cooking, baking, travel, maps, poems. She compares your question with every label, and goes where it fits best. There are three things here, so remember them well. The question, which you have brought. The label, which says what is on the shelf. And the content, which is what you get in the
             end.""", flow(("the question", "hi"), ("the labels", "cold"), ("the content", "ok"), box_w=150), "question, label, content"),
        step("A question for the shelves", "Points for every shelf",
             """In the computer, the question and the labels are lists of numbers. The librarian multiplies them place by place, and adds up. That gives points, and the better they fit, the more points there are. For food, cooking gets one point zero, baking zero point nine, and travel nothing. Then she turns the points into shares, which together make one hundred percent. Cooking gets sixty-one percent, and baking thirty-seven. The others get almost nothing. So she does not choose a single shelf. She shares out her
             attention.""", shares([61, 37, 0, 1, 1], "something about food"), "sharing out one hundred percent of attention"),
        step("A question for the shelves", "A mix of the contents",
             """What do you get now? A mix. Sixty-one percent of what is in cooking, thirty-seven percent of baking, and a pinch of the rest. That sounds odd, for you cannot mix books. But numbers can be mixed easily. And it has a great advantage. If she decided for one single shelf, a tiny change in the question would change nothing at all, or everything at once. With a mix, everything changes smoothly. And whatever changes smoothly has a slope, so it can be learned! That is why a mix is better than a hard
             choice.""", flow(("61% cooking", "ok"), ("37% baking", "ok"), ("a little of the rest", "dim"), box_w=165), "a mix can be learned, a hard choice cannot"),
        step("How sharply does it look", "How sharply does it look?",
             """You can set how sharply she looks. With zero, all labels are the same to her, and each shelf gets twenty percent. With a little sharpness, the right ones are ahead. With a lot, only one single shelf is left. Too blurred is useless, and too sharp makes learning difficult, for then the others are never tried again. If the lists of numbers are long, the points get large by themselves, and she looks too sharply. That is why they are divided by a fixed number, which depends on the
             length.""", dict(type="grid", rows=[["20%", "20%", "20%", "20%", "20%"], ["32%", "29%", "12%", "13%", "13%"], ["61%", "37%", "0%", "1%", "1%"], ["100%", "0%", "0%", "0%", "0%"]], row_labels=["not at all", "a little", "well", "very sharp"], cell_w=66, marks={"1,0": "hi", "1,1": "hi", "2,0": "ok", "2,1": "ok", "3,0": "bad"}), "neither blurred nor too sharp"),
        step("Learn where to look", "Learn where to look",
             """But who writes the questions and the labels? Nobody, they are learned. We take a small game. Six cards lie in a row, and somebody asks: what is on the card in place number four? The network does not know that the place matters. At first, it gets twenty-one percent right, so it is guessing. After learning, one hundred! And we can watch where it looks. If you ask for place four, it looks there with sixty-nine percent, and spreads the rest. It has learned to look at the right
             place.""", dict(type="grid", rows=[["75%", "5%", "3%", "6%", "4%", "7%"], ["6%", "8%", "5%", "69%", "6%", "6%"], ["6%", "3%", "7%", "4%", "2%", "77%"]], row_labels=["asked for the first", "for the fourth", "for the last"], cell_w=58, marks={"0,0": "ok", "1,3": "ok", "2,5": "ok"}), "where does it look?"),
        step("Learn where to look", "Why this changed everything",
             """Why is this so great? Think of the memory that forgets, and of the diary with its doors. They had to carry everything along, step by step, through the whole text. Attention carries nothing. It just looks. Whether something is two or two thousand words back does not matter, for it is always exactly one look away. And because nobody has to wait for anybody, a graphics chip can do all the looks at the same time. Two years after this idea came the network that all of today's language models are built
             on.""", dict(type="grid", rows=[["step by step", "forgets"], ["one look", "distance does not matter"]], row_labels=["memory", "attention"], cell_w=190, marks={"0,1": "bad", "1,1": "ok"}), "always just one look away"),
        step("A question for the shelves", "What to remember",
             """To sum up. Attention has three parts: a question, labels, and contents. The question is compared with each label, and that gives points. The points become shares that add up to one hundred percent. In the end, there is a mix of the contents, mostly from where it fits best. Questions and labels are not given, but learned. In place of remembering everything, the network looks back at what it needs right now. Keep this picture of the librarian in mind. You will need it for everything that comes
             next.""", flow(("compare", "cold"), ("share out", "hi"), ("mix", "ok"), box_w=140), "compare, share out, mix"),
    ]
