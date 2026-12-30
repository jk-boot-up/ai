"""The story of an examiner who has to learn, too."""

from course import bars, flow, step

TITLE = "Measuring Language Models"
SUBTITLE = "Eighty percent right! Is that good? It depends on how much was luck, how many questions there were, and whether the exam was in the textbook."
ABOUT = """
Every week, a new model claims to be the best. Usually, a number is given as proof. But numbers can deceive.

Here, you become an examiner. You learn what counts as right, how to take luck out, how sure one can be, how to unmask cheaters, and how people decide in comparisons who is the best.
"""
WORDS = [("benchmark", "a fixed exam for models"), ("exact match", "right only if every letter is right"), ("confidence interval", "between which two values the real ability lies"), ("contamination", "the exam was in the training texts"), ("arena", "people compare the answers of two models"), ("position bias", "a judge likes whatever comes first")]
CODE = ["tidy", "fair", "overlap", "without_luck", "span", "really_better", "answers", "arena", "ladder"]
CASES = [("Time to mark n answers", "O(n)", "O(n)", "O(n)"), ("Questions needed to see a difference of d", "O(1 / d²)", "O(1 / d²)", "O(1 / d²): half the difference needs four times as many"), ("Time for the ladder, m models, g games", "O(g + rounds · m²)", "the same", "the same")]
MISTAKES = [("Saying only the percentage", "Always say how many questions there were, and how often guessing would be right"), ("Counting form instead of content", "Paris and: it is Paris, are the same answer"), ("Using an exam that is on the internet", "Keep some questions of your own secret")]
USE = ["Before every decision for or against a model"]
AVOID = ["As the only measure: also try it with your own tasks"]
EXERCISES = [("There are 2 choices, and 75% are right. How much is that without luck?", "50%."), ("Why is it not enough if 41 of 50 are right in place of 37?", "With only 50 questions, that can easily be luck."), ("How do you prevent a judge from always preferring the first answer?", "Decide by dice which one comes first, or show both orders.")]
SOURCES = ["Chiang and others, *Chatbot Arena*, 2024; Bradley and Terry, *Rank Analysis of Incomplete Block Designs*, 1952; Wilson, *Probable Inference*, 1927."]
HERO = 4


def steps():
    return [
        step("What counts as right", "What counts as right?",
             """The question is: what is the capital of France? One model says, Paris. The next one says, it is Paris. Another one writes it in small letters, and one says, Lyon. Which of them are right? A machine that compares letter by letter accepts only one of five answers. That is unfair, of course. So we tidy up first. Capital letters, full stops and small words do not count. Now four of five are right, and only Lyon is wrong. It sounds simple, but with real exams, a careless rule has already turned good models into bad
             ones.""", bars([("letter by letter", 1, "bad", "1 of 5"), ("tidied up", 4, "ok", "4 of 5")], w=270, top=5, title="right answers"), "first tidy up, and then compare"),
        step("Luck", "How much of it is luck?",
             """Often, there are four answers to choose from. Then somebody who has no idea and only guesses is right in twenty-five percent of the cases. So twenty-five percent means: knows nothing at all. We should take that into account. Forty percent right sounds quite good. Without luck, there are only twenty percent left. Eighty-five percent becomes eighty. So whenever you hear a percentage, ask first: what would a monkey get in this exam? If you do not know that, the number does not tell you
             anything.""", dict(type="grid", rows=[["25%", "0%"], ["40%", "20%"], ["85%", "80%"]], col_labels=["right", "without luck"], cell_w=125, marks={"0,0": "hi", "0,1": "bad", "1,0": "hi", "1,1": "hi", "2,0": "ok", "2,1": "ok"}), "what would a monkey get?"),
        step("How sure are we", "How sure are we?",
             """A model gets eighty percent. With how many questions? If there were only twenty, its real ability may lie anywhere between fifty-eight and ninety-two percent. That can be anything from mediocre to excellent! With two hundred questions, it lies between seventy-four and eighty-five. With two thousand, between seventy-eight and eighty-two. So the more questions there are, the sharper the picture. Now two models: one has eighty-two percent, the other one seventy-four, with fifty questions. Is the first one better? Probably, but if the questions had been different, it would have lost in one of six
             exams.""", dict(type="chart", x=(50, 100), y=(0, 4), xlabel="real ability in percent", ylabel="", xticks=[(60, "60"), (80, "80"), (100, "100")], yticks=[(3, "20"), (2, "200"), (1, "2,000")], segments=[(58, 3, 92, 3, "bad"), (74, 2, 85, 2, "hi"), (78, 1, 82, 1, "ok")], points=[(80, 3, "bad", ""), (80, 2, "hi", ""), (80, 1, "ok", "")]), "few questions, and much fog"),
        step("The exam was in the textbook", "The exam was in the textbook",
             """Two models take an exam. The first one gets sixty-six percent, and the second one seventy. So the second one is better? We give both a new exam that is just as hard, but that nobody has ever seen before. The first one gets sixty-eight, so about the same as before. But the second one falls to fifty-one! What has happened? It had read a good part of the questions before, together with the answers. It did not know more, it only remembered. The real exams are on the internet, and so are the training texts. So keep a few questions of your own, and never publish
             them.""", dict(type="grid", rows=[["66%", "68%"], ["70%", "51%"]], row_labels=["honest", "cheater"], col_labels=["known exam", "new exam"], cell_w=125, marks={"0,0": "ok", "0,1": "ok", "1,0": "hi", "1,1": "bad"}), "it did not know more, it only remembered"),
        step("People compare", "People compare",
             """For many things, there is no right answer. Which poem is more beautiful? So we ask people. They see two answers, do not know who wrote them, and choose the better one. From many such games, we work out points for each model, as in chess. After thirty games, the order is already right, but the points are still far off. After three thousand, they match the real strength almost exactly. Here, we know this strength, because we have set it ourselves. In this way, we can check the method. A famous ranking of language models works just like
             that.""", dict(type="grid", rows=[["1187", "1124", "1120"], ["939", "997", "1000"], ["875", "878", "880"]], row_labels=["big", "middle", "small"], col_labels=["30 games", "3,000 games", "really"], cell_w=110, marks={"0,0": "bad", "1,0": "bad", "0,1": "ok", "1,1": "ok", "2,0": "ok", "2,1": "ok"}), "like in chess"),
        step("A judge with a soft spot", "A judge with a soft spot",
             """But judges are only human, and even when the judge is another language model, it has weaknesses. Many of them simply prefer what they read first. We let two equally good models compete. If the first one always comes first, it wins sixty-nine percent of the games, although it is not better at all. The remedy is very simple. Dice decide who comes first. Then it wins fifty-one percent, and that is a draw, as it should be. There are more such soft spots: judges like long answers, and they like answers that sound like
             themselves.""", bars([("always first", 69, "bad", "69%"), ("dice decide", 51, "ok", "51%")], w=280, top=100, title="wins of two equally good ones"), "whoever comes first has an advantage"),
        step("How sure are we", "What to remember",
             """To sum up. A mark is only worth something if you know how it came about. What counted as right? What would a monkey get? How many questions were there? And was the exam in the textbook? If there is no right answer, people compare, and dice decide who comes first. With these few questions, you will see through most of the great announcements. Now we have practised with models that we made up. In the next project, three real small language models have to go into the
             exam.""", flow(("how much luck?", "cold"), ("how many questions?", "hi"), ("really new ones?", "ok"), box_w=165), "always ask how a mark came about"),
    ]
