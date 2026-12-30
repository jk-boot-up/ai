"""The story of a good result that nobody could repeat."""

from course import bars, flow, step

TITLE = "Experiment Tracking"
SUBTITLE = "Yesterday, the model was better than ever. Today, nobody knows which settings it had. A notebook would have helped, one that writes by itself."
ABOUT = """
Whoever trains models tries out many things. After forty attempts, nobody remembers which settings belonged to the best one, or whether the data were still the same.

Here, you build a notebook that writes down everything by itself: settings, data and result. With it, you can repeat every attempt exactly, and tell skill from luck.
"""
WORDS = [("run", "one attempt, with its settings and its result"), ("hyperparameter", "a setting that you choose before the training"), ("seed", "the number from which all the random choices follow"), ("hash", "a fingerprint of the data"), ("reproducibility", "doing it again gives the same result")]
CODE = ["bakery", "fingerprint", "train", "Notebook", "Notebook.run", "Notebook.best", "Notebook.again", "different", "by_setting"]
CASES = [("Time to write down one run", "O(1), and the training", "the same", "the same"), ("Time to find the best of n runs", "O(n · log n)", "O(n · log n)", "O(n · log n)"), ("Space", "O(n)", "O(n)", "O(n)")]
MISTAKES = [("Only writing down the good attempts", "Then nobody knows how many bad ones there were, and how much luck was involved"), ("Writing it down by hand", "On the day when it matters, you forget it. Let the program do it."), ("Not noting the data", "The same settings with different data give a different result")]
USE = ["From the very first attempt on, even if you work alone"]
AVOID = ["There is no reason to do without it. For a single attempt, one line is enough."]
EXERCISES = [("You try 4 bends, 2 kinds of calm and 5 seeds. How many attempts are there?", "40."), ("Why is a fingerprint better than the name of the file?", "The file can be changed and keep its name. The fingerprint changes as soon as one number does."), ("The three best runs all have the same seed. What does that tell you?", "With this seed, the check happened to be easy. So a good part of it was luck.")]
SOURCES = ["Sculley and others, *Hidden Technical Debt in Machine Learning Systems*, 2015; Bouthillier and others, *Accounting for Variance in Machine Learning Benchmarks*, 2021."]
HERO = 1


def steps():
    return [
        step("Which settings were that", "Which settings were that?",
             """You bake a cake, and it is the best one of your life. Everybody wants the recipe. But how much sugar did you use? You have tried so many things today. That is just what happens when training models. Ours is to guess how much ice cream is sold when it gets warm. In one afternoon, we make forty attempts, each with different settings. One of them is off by only about seven. Wonderful! But which one was it? If you only remember that it was some time after coffee, then the best result of the day is
             lost.""", flow(("40 attempts", "cold"), ("one was very good", "ok"), ("but which one?", "bad"), box_w=150), "the best cake, and no recipe"),
        step("The notebook writes by itself", "It writes by itself",
             """So we need a notebook. But if you have to fill it in yourself, you will forget it, at the latest when things get exciting. That is why the program writes. Each time it trains, it adds one line to a simple file: the settings, a fingerprint of the data, and the result. It also notes the start number for chance, which we call the seed. Lines are only ever added, and never changed. Bad attempts are written down, too. That is not embarrassing. Later, you will be glad to know what does not
             work.""", dict(type="grid", rows=[["1", "bends 1, seed 0", "12.8"], ["24", "bends 5, seed 3", "7.2"]], col_labels=["run", "settings", "off by"], cell_w=130, marks={"0,2": "bad", "1,2": "ok"}), "one line for every attempt, good or bad"),
        step("Ask the notebook", "Ask the notebook",
             """Now we can simply ask. Which attempts were the best? Run twenty-four was off by seven point one six. In second place comes run thirty-four, with seven point three two. And what is the difference between the two? The notebook compares the settings, and says: only the bends, that is, how winding the curve may be. Everything else was the same. Such a question would be very hard to answer from memory. And your colleagues can ask as well. They do not have to try again what you already tried last
             week.""", bars([("run 24", 7.16, "ok", "7.16"), ("run 34", 7.32, "hi", "7.32"), ("run 14", 7.69, "hi", "7.69")], w=280, title="off by"), "the notebook knows the best ones"),
        step("Do it again", "Do it again",
             """Now for the test. We take the settings from the notebook, and train again. Seven point one six, exactly as before, down to the last digit. That works because the seed was written down as well. Then something happens that happens in every company. Somebody corrects one single number in the data, and tells nobody. We train again with the same settings, and suddenly it is off by sixteen. Without the notebook, you would search for the mistake for days. But the fingerprint of the data is completely different. So you know at once: it was not the program. It was the
             data.""", dict(type="grid", rows=[["the same", "7.16"], ["different", "16.59"]], row_labels=["repeated", "one number changed"], col_labels=["fingerprint", "off by"], cell_w=130, marks={"0,0": "ok", "0,1": "ok", "1,0": "bad", "1,1": "bad"}), "one number, and a new fingerprint"),
        step("Skill or luck", "Skill or luck?",
             """Something is odd. The three best attempts all have the same seed. It decides which days are used for checking, and with this one, the days happened to be easy. So was it skill, or luck? Because everything has been written down, we can find out. We take the average for each setting. One bend is clearly worse than the others. But three, five and twelve bends are almost the same, and between the best and the worst attempt with the same setting, there is much more of a difference. So the winner was mostly lucky. A single good result is not yet a
             discovery.""", bars([("1 bend", 12.58, "bad", "12.6"), ("3 bends", 9.59, "ok", "9.6"), ("5 bends", 9.21, "ok", "9.2"), ("12 bends", 9.50, "ok", "9.5")], w=280, title="off by, on average"), "three of them are practically equal"),
        step("The notebook writes by itself", "What to remember",
             """To sum up. Write down every attempt: settings, seed, data and result. Let the program do it, because people forget. Then you can find the best one, repeat it exactly, and see what has changed. Look at averages, and not only at the winner, because luck is always involved. Our notebook is one small file, and for a single person, that is enough. If a whole team is working, you want a page with charts, which everybody can open. There are finished tools for that, and we will use one of them in the next
             version.""", flow(("settings and data", "cold"), ("one line each", "hi"), ("find and repeat", "ok"), box_w=150), "write everything down, always"),
    ]
