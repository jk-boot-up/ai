"""The story of two friends who play tennis, or do not."""

from course import bars, step

TITLE = "Decision Tree"
SUBTITLE = "Should we play tennis today? A short list of questions, found by the computer in fourteen old days."
ABOUT = """
A decision tree is a guessing game that the computer has built itself. It looks for the question that clears up the most, asks it, and then does the same with each group that is left.

It is one of the few models that everybody can read. You can print it, pin it to a wall and follow it with a finger. Its weakness is that it likes to grow until it has learned every day by heart.
"""
WORDS = [("root", "the question that is asked at the very beginning"), ("leaf", "the end of a path, with an answer"), ("entropy, or disorder", "0 if all answers are the same, 1 if yes and no are equally common"), ("information gain", "how much a question clears up"), ("depth", "how many questions are asked at most"), ("pruning", "cutting back branches that only learn accidents")]
CODE = ["disorder", "gain", "grow", "decide"]
CASES = [("Time to grow, n days and q questions", "O(q · n)", "O(q · n) for each level", "O(q² · n)"), ("Time for one answer", "O(1)", "O(depth)", "O(q)"), ("Space", "O(1): one leaf", "O(leaves)", "O(n): one leaf for each day"), ("Quality", "a few clear questions decide", "good, with a limited depth", "it grows until it has learned every accident")]
NOTE = "Growing takes the best question at each point and never looks back. So the tree is usually good, but not always the smallest one."
MISTAKES = [("Letting it grow without a limit", "Limit the number of questions, or the size of a group"), ("A question with a different reply for every day, such as the date", "It clears up everything, and explains nothing. Leave such columns out."), ("Changing one day and expecting the same tree", "Trees are nervous. A few other days can lead to another root.")]
USE = ["When people must understand and check the decision", "Tables with words and numbers mixed"]
AVOID = ["Smooth relations, such as a price that grows with the size: a tree makes steps out of them"]
EXERCISES = [("Follow the tree: rainy, mild, dry, weak wind.", "Sky is rainy, wind is weak: yes."), ("Why is \"the date\" a terrible question, although it has the largest gain?", "Every day gets its own branch. For tomorrow there is none."), ("Does the tree ever ask about the heat?", "No. After sky, air and wind, everything is clear.")]
SOURCES = ["Quinlan, *Induction of Decision Trees*, 1986. The fourteen days are his famous example, with other words."]
HERO = 2


def tree(marks=None):
    m = marks or {}
    return dict(type="tree", nodes=[("s", "how is the sky?", m.get("s", "hi")), ("a", "how is the air?", m.get("a", "hi")), ("c", "play", m.get("c", "ok")), ("w", "how is the wind?", m.get("w", "hi")), ("a1", "play", m.get("a1", "ok")), ("a2", "stay", m.get("a2", "bad")), ("w1", "play", m.get("w1", "ok")), ("w2", "stay", m.get("w2", "bad"))],
                edges=[("s", "a", "sunny"), ("s", "c", "cloudy"), ("s", "w", "rainy"), ("a", "a1", "dry"), ("a", "a2", "humid"), ("w", "w1", "weak"), ("w", "w2", "strong")])


def steps():
    return [
        step("Fourteen days", "Do we play today?",
             """Two friends like to play tennis, but not on every day. For two weeks, they have written down how the sky was, whether it was hot, whether the air was humid, how strong the wind was, and whether they played. On nine of fourteen days they did. Now a new day begins, and one of them asks: do we play? They could look for a day that was exactly the same. But perhaps there was none. Is there a simple rule hidden in the list? Something like: ask about the sky, and then about the
             wind?""", dict(type="grid", rows=[["sunny", "hot", "humid", "weak", "no"], ["sunny", "hot", "humid", "strong", "no"], ["cloudy", "hot", "humid", "weak", "yes"], ["rainy", "mild", "humid", "weak", "yes"], ["rainy", "cool", "dry", "weak", "yes"]], col_labels=["sky", "heat", "air", "wind", "played"], cell_w=80, marks={"0,4": "bad", "1,4": "bad", "2,4": "ok", "3,4": "ok", "4,4": "ok"}), "the beginning of the list"),
        step("Which question clears up the most", "The best question",
             """Remember the guessing game with the animals. A good question clears up as much as possible. In the beginning, everything is mixed: nine times yes, five times no. If we ask about the heat, the groups are almost as mixed as before. That is a bad question. If we ask about the sky, something happens. On all cloudy days, they played, without exception. That group is perfectly clear. We measure for each question how much disorder it removes. The sky wins with zero point two five. The air comes next, and the heat is almost
             worthless.""", bars([("sky", .25, "ok", "0.25"), ("air", .15, None, "0.15"), ("wind", .05, None, "0.05"), ("heat", .03, "bad", "0.03")], w=340, title="disorder removed"), "the sky clears up the most"),
        step("The tree", "And again, for each group",
             """So the first question is: how is the sky? If it is cloudy, we are done: they play. If it is sunny, the group is still mixed. So we play the same game again, only with the sunny days. Now the air is the best question. Dry means play, and humid means stay at home. On rainy days, it is the wind that decides. Weak means play, strong means stay. More questions are not needed. We draw it as a tree that grows downwards. At the top is the question about the sky, and at the ends of the branches hang the
             answers.""", tree(), "the computer has found these questions itself"),
        step("Today", "Follow it with a finger",
             """Today it is sunny and hot, the air is dry, and the wind is strong. Do we play? Follow the tree with your finger. The sky is sunny, so take that branch. The air is dry. And there hangs the answer: play! The wind and the heat were never asked about. On a sunny day, they do not matter. That is the beauty of this model. Everybody can follow it, and everybody can object. If your friend says that this makes no sense, you can show exactly where the decision was
             made.""", tree({"s": "new", "a": "new", "a1": "ok", "c": None, "w": None, "a2": None, "w1": None, "w2": None}), "sunny, then dry: play"),
        step("A tree that grows too far", "A tree that grows too far",
             """Now we give the tree two hundred days, and a few useless facts, such as the colour of a neighbour's car. On some days, the friends simply did not feel like playing, and no fact explains that. If at most two questions are allowed, the tree is right on eighty-nine percent of new days. If we let it grow as far as it likes, it becomes a jungle with fifty-nine leaves. It knows the old days almost by heart, but on new ones it falls to seventy-nine percent. You know this illness by now. The cure for trees is a pair of scissors: allow only a few
             questions.""", bars([("1 question", 64, None, "64%"), ("2 questions", 89, "ok", "89%"), ("3 questions", 86, "hi", "86%"), ("7 questions", 79, "bad", "79%")], w=320, top=100, title="right on new days"), "two questions are enough"),
        step("The tree", "What to remember",
             """To sum up. A decision tree is a guessing game that the computer builds itself. It looks for the question that clears up the most, and splits the days into groups. Then it does the same with each group, until the answers are clear. You can read it, check it, and follow it with a finger. But do not let it grow too far, or it learns every accident by heart. One tree is easy to understand, but a bit nervous. What if we asked a whole forest?""",
             tree(), "ask, split, and ask again"),
    ]
