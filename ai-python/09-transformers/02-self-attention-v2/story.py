"""The story of the small word it."""

from course import bars, flow, step

TITLE = "Self-Attention with PyTorch"
SUBTITLE = "The cup does not fit into the box because it is too large. Who is it? A network learns by itself where to look."
ABOUT = """
By hand, we decided what each word asks for. A real network has to find that out by itself, only from examples.

As a test, there is a kind of riddle that was hard for computers for a long time: whom does the small word "it" mean? The answer depends on one single word at the very end of the sentence.
"""
WORDS = [("pronoun resolution", "finding out what a word like \"it\" means"), ("layer", "one round of looking"), ("residual", "each round adds something, and the old stays"), ("scaled_dot_product_attention", "the ready-made function in the library"), ("quadratic", "twice as many words, four times the work")]
CODE = ["riddle", "Looker", "learn", "right"]
CASES = [("Time for one round, n words, d numbers", "O(n² · d)", "O(n² · d)", "O(n² · d)"), ("Space", "O(n · d), with clever library functions", "O(n²)", "O(n²)"), ("Rounds of looking needed", "1, if the answer is right there", "2, if you need a clue first", "many, for long chains of thought")]
MISTAKES = [("Only one round for a riddle with two steps", "First the clue has to be found, and then the thing"), ("Taking the shares for an explanation of everything", "They show where it looks, and not always why"), ("Calculating the shares yourself in large projects", "The ready-made function is faster, and needs less memory")]
USE = ["As a building block. You will hardly ever use one alone."]
AVOID = ["Hundreds of thousands of words, without special tricks"]
EXERCISES = [("The ring does not fit into the bag because it is too small. What is too small?", "The bag."), ("How many looks are there for 1,000 words?", "1,000 · 1,000 = 1 million."), ("Why does \"it\" look at the end of the sentence first?", "Large or small decides which of the two things is meant.")]
SOURCES = ["Levesque, Davis and Morgenstern, *The Winograd Schema Challenge*, 2012; Vaswani and others, *Attention Is All You Need*, 2017."]
HERO = 0


def steps():
    return [
        step("Who is it", "Who is it?",
             """The cup does not fit into the box because it is too large. What is too large? The cup, of course. And now: the cup does not fit into the box because it is too small. Suddenly, it is the box! Only one word has changed, right at the end, and the small word it means something else. You did not even notice that you were solving a riddle. For computers, this was very hard for a long time. Such sentences were even suggested as a test of whether a machine really
             understands.""", dict(type="grid", rows=[["too large", "the cup"], ["too small", "the box"]], cell_w=140, marks={"0,1": "ok", "1,1": "hi"}, title="who is it?"), "one word at the end decides"),
        step("It learns to look", "It learns only from examples",
             """We build a network that looks twice. The word it may look at all the others, and in the end it has to point to one of the thirteen places. We only show it riddles and answers. We say nothing about large and small, and nothing about how to proceed. Before training, it is right in eight percent of all cases, so it is only guessing. After four hundred handfuls of riddles, it is one hundred percent. And these are new sentences, partly with the box in front and the cup
             behind.""", bars([("before", 8, "bad", "8%"), ("after", 100, "ok", "100%")], w=300, top=100, title="right answers"), "from guessing to perfect"),
        step("Where does it look", "First the clue, then the thing",
             """How does it do that? We can watch where the word it is looking. In the first round, it looks at the end of the sentence. In one case, eighty percent go to the word large. In the other, it looks at the words just before the end. That is enough for it to know which case it is. In the second round, it looks for the thing. For too large, it goes to the ring with one hundred percent, and for too small, to the drawer. First find the clue, and then find who is meant. Just like a
             detective.""", flow(("it", "cold"), ("the clue at the end", "hi"), ("the ring or the drawer", "ok"), box_w=170), "two looks, like a detective"),
        step("Where does it look", "Why two rounds?",
             """Why is one look not enough? Because it does not know at first what it should look for. The question, which thing do I need, depends on the clue. And it has to fetch that clue first. After the first round, the word it is no longer the same. It now carries something like: I mean the one that is too large. With this new knowledge, it can ask a better question. That is why large language models look again and again, often dozens of times. Each round can build on what the last one has found
             out.""", flow(("look", "cold"), ("know more", "hi"), ("ask better", "ok"), back="round after round", box_w=135), "every round can ask better questions"),
        step("One line in the library", "One line is enough",
             """In the library, all of this is one ready-made function: compare the question and the label, make shares, mix the content. We have checked that the same comes out as by hand. So why should you use the ready-made one? It is not only shorter. It never has to write down the whole table of shares, and so it needs much less memory. And it uses the graphics chip as well as possible. You now know what happens in there. So you may use it with a clear
             conscience.""", flow(("by hand", "cold"), ("the same result", "ok"), ("one line", "hi"), box_w=145), "the same result, but faster"),
        step("The price", "The price of looking",
             """Everybody looks at everybody. For a hundred words, that is ten thousand looks. For a thousand, one million. For a hundred thousand words, about as many as in a thick novel, it is ten billion! The table of shares alone would then need twenty thousand megabytes, more than twice the whole memory of a small computer. Ten times as many words cost one hundred times as much. This is why language models have a limit for how much they can read at once. And it is why so many people look for shortcuts
             here.""", dict(type="grid", rows=[["10 thousand"], ["1 million"], ["100 million"], ["10 billion"]], row_labels=["100 words", "1,000", "10,000", "100,000"], cell_w=150, marks={"0,0": "ok", "1,0": "ok", "2,0": "hi", "3,0": "bad"}, title="looks"), "ten times the words, a hundred times the work"),
        step("Where does it look", "What to remember",
             """To sum up. A network can learn by itself where to look, only from examples. In several rounds, it first finds a clue, and with that it can ask a better question. So the small word it finds out who is meant. In the library, one line is enough for that, and it saves memory. The price grows with the square of the length. But our word could only ask one question in each round. What if it wants to know several things at the same time? Then we need several
             readers.""", flow(("find the clue", "hi"), ("find who is meant", "ok"), box_w=175), "first the clue, then the answer"),
    ]
