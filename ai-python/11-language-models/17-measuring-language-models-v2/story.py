"""The story of three writers in an exam."""

from course import bars, flow, step

TITLE = "Measuring Language Models with PyTorch"
SUBTITLE = "Three real small models take the same exam. One of them chooses well and writes badly. How can that be?"
ABOUT = """
How do you examine a language model that can only go on with texts? You show it two sentences, and see which one surprises it less.

Three story writers of different sizes take this exam. You see what exactly each of them can do, why choosing is easier than writing, and how to calculate whether a difference is only luck.
"""
WORDS = [("minimal pair", "two sentences that differ in one word, and only one is right"), ("log-likelihood scoring", "whatever surprises the model less is its answer"), ("skill breakdown", "one mark for each ability, and not just one for everything"), ("generative evaluation", "letting it write freely, and marking that"), ("McNemar's test", "is the difference between two models only luck?")]
CODE = ["exam", "surprises", "take", "by_kind", "free_writing", "chance_of_luck", "average_surprise"]
CASES = [("Time for q questions with n words", "O(q · n · w)", "O(q · n · w)", "O(q · n · w)"), ("Time for free writing", "O(q · n · w), with a notebook", "O(q · n² · w)", "O(q · n² · w)"), ("What the mark says", "a lot, if it is split up", "something", "nothing, if guessing is just as good")]
SIZE = "model"
BIGGER = "Real exams have tens of thousands of questions. For a large model, that takes several hours on a graphics chip."
MISTAKES = [("One single mark for everything", "Behind 71%, there may be one hundred in one thing, and less than guessing in another"), ("Concluding from choosing to writing", "Recognising is easier than doing it yourself"), ("Texts of different lengths", "The longer one is always more surprising. Change only one word, or divide by the length.")]
USE = ["For comparing models, and after each change to one's own"]
AVOID = ["In place of trying it out with real people"]
EXERCISES = [("There are two choices. What does pure guessing get?", "50%."), ("Two models differ in 4 questions, and the big one is right in all 4. How likely is that by luck?", "2 · (1/2)⁴ = 12.5%."), ("A model has 42% in one ability. What does that mean?", "It is worse than guessing: it has got into a wrong habit.")]
SOURCES = ["Warstadt and others, *BLiMP: The Benchmark of Linguistic Minimal Pairs*, 2020; McNemar, *Note on the Sampling Error of the Difference Between Correlated Proportions*, 1947."]
HERO = 3


def steps():
    return [
        step("An exam with two choices", "Which sentence sounds wrong?",
             """One day Ben went to the town. In the town, he. Or, in the town, she? You notice at once which one is wrong. But how do you ask a model that only goes on with texts? It cannot raise its hand. There is a trick. We show it both sentences, and measure how much each of them surprises it. The one that surprises it less is its answer. The two differ in only one single word. So we know exactly what we are testing. We write four hundred such questions, about animals, about he and she, about things, and about
             memory.""", dict(type="grid", rows=[["Ben ... in the town he", "less surprised"], ["Ben ... in the town she", "more surprised"]], cell_w=175, marks={"0,0": "ok", "0,1": "ok", "1,0": "bad", "1,1": "hi"}), "the surprise gives the answer away"),
        step("The marks", "Three models in the exam",
             """Three models take part. The small one has five thousand weights, the middle one sixteen thousand, and the big one one hundred and seven thousand. All of them have read the same stories. Whoever guesses gets fifty percent, because there are always two choices. The small one gets seventy-one. The middle one, eighty-three. And the big one is always right, one hundred percent. The surprise at new stories falls in the same order. So far, that is what we expected. But a single number hides a great deal. What exactly can the small one do, and what can it not
             do?""", bars([("small", 71.5, "bad", "71.5%"), ("middle", 83, "hi", "83.0%"), ("big", 100, "ok", "100.0%")], w=290, top=100, title="right"), "a single number hides a great deal"),
        step("What exactly can they do", "One mark for each ability",
             """We split the mark up. Which sound belongs to which animal? The small model can do that perfectly, one hundred percent. He or she? Ninety percent. But for who was in the story at the beginning, it has sixty, and for what you can do with which thing, only forty-two. That is worse than guessing! So it is not simply a little weaker everywhere. It has understood some things completely, and others not at all. Think of a school report. Nobody writes down just one mark for all the subjects. With models, it should be the
             same.""", dict(type="grid", rows=[["100%", "60%", "90%", "42%"], ["100%", "71%", "100%", "65%"], ["100%", "100%", "100%", "100%"]], row_labels=["small", "middle", "big"], col_labels=["animals", "memory", "she or he", "things"], cell_w=85, marks={"0,0": "ok", "0,1": "bad", "0,2": "ok", "0,3": "bad", "1,0": "ok", "1,1": "hi", "1,2": "ok", "1,3": "hi", "2,0": "ok", "2,1": "ok", "2,2": "ok", "2,3": "ok"}), "like a school report"),
        step("Choosing is easier than writing", "Choosing is easier than writing",
             """Now they have to write for themselves. The middle model chose correctly in eighty-three percent of the cases. How many of its own stories are without a mistake? Three percent! With the small one, not a single one. Only the big one manages ninety. How can that be? In the exam, it has to make one decision. In a story, there are thirty in a row, and if only one of them goes wrong, the whole story is spoiled. Recognising a good meal is also easier than cooking one. So a good mark in a choosing exam says little about whether a model can really do
             it.""", dict(type="grid", rows=[["71%", "0%"], ["83%", "3%"], ["100%", "90%"]], row_labels=["small", "middle", "big"], col_labels=["chooses well", "writes well"], cell_w=125, marks={"0,0": "hi", "0,1": "bad", "1,0": "ok", "1,1": "bad", "2,0": "ok", "2,1": "ok"}), "tasting is easier than cooking"),
        step("Is it only luck", "Is it only luck?",
             """Is the big model really better than the middle one? With twenty questions, it is one hundred percent against eighty. That looks clear, but it is only four questions. By pure luck, that would happen in about twelve percent of the cases. That is not proof. With all four hundred questions, luck is practically out of the question. The clever thing about this test is that it only looks at the questions in which exactly one of the two is right. Where both know it, or neither of them does, you learn nothing about the difference. So ask enough, and only then
             celebrate.""", bars([("20 questions", 12.5, "bad", "12.5%"), ("400 questions", 0, "ok", "0.0%")], w=280, top=20, title="could be pure luck"), "ask enough, and only then celebrate"),
        step("What exactly can they do", "What to remember",
             """To sum up. A language model shows what it can do by what surprises it. With pairs of sentences that differ in one word, you can test each ability on its own. A single mark hides strengths and weaknesses. Choosing is much easier than writing, so let it write, too. And calculate whether a difference could be luck. With this, our chapter about large language models is finished. You know how they are made, taught, shrunk and examined. So far, they have only known words, though. In the next chapter, they learn to see and to
             hear.""", flow(("two sentences", "cold"), ("each ability", "hi"), ("and let it write", "ok"), box_w=155), "many marks, and not just one"),
    ]
