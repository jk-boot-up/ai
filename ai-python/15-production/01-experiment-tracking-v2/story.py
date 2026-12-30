"""The story of a notebook for two."""

from course import bars, flow, step

TITLE = "Experiment Tracking"
SUBTITLE = "Mia and Tom are looking for the best settings together. In the morning, everybody can see what the other one tried at night."
ABOUT = """
Our notebook by hand was a simple file for one person. A finished tool keeps the attempts in a database, stores the models next to them, and shows everything on a page with charts that a whole team can open.

Here, two people try out twelve settings. You ask the notebook questions, almost as in ordinary language. And at the end, you do not take the winner, but the simplest attempt that is good enough.
"""
WORDS = [("run", "one attempt, with everything that belongs to it"), ("parameter", "a setting that you have chosen"), ("metric", "a number that came out"), ("artifact", "a file that belongs to the attempt, such as the finished model"), ("one-standard-error rule", "take the simplest one that is hardly worse than the best")]
CODE = ["Notebook", "Notebook.attempt", "Notebook.table", "Notebook.fetch", "good_enough", "predict"]
CASES = [("Time to write down an attempt", "O(1)", "O(1)", "O(1), next to the training itself"), ("Time to ask n attempts a question", "O(log n), with an index", "O(n)", "O(n)"), ("Space for n attempts with models of size m", "O(n · m)", "O(n · m)", "O(n · m), so clear them out now and then")]
NOTE = "Everything stays on this computer, in one database file. If you want to look at the page with the charts, use the command under How to run. A team would put the same tool on a server that all of them can reach."
BEFORE = [("If you like: open the page with the charts", "The project itself cleans up after itself. This command starts the page with an empty notebook of your own, which you can fill with your own attempts. Open 127.0.0.1:5000 in the browser, and stop it with Ctrl and C.", "../../../.venv/bin/mlflow ui --backend-store-uri sqlite:///my-notebook.db")]
MISTAKES = [("Simply taking the first one in the list", "The first three are practically equal. Then take the simplest of them."), ("Changing the data in between", "Write down a name for the data as well, or else you are comparing apples with pears"), ("Writing passwords or private data into the notebook", "Everybody in the team can read it")]
USE = ["As soon as more than one person, or more than one evening, is involved"]
AVOID = ["For three quick attempts that you will have forgotten tomorrow anyway"]
EXERCISES = [("The best attempt is off by 8.25, and another one by 8.38. Is the first one better?", "You cannot say that. The five exams of the first one alone differ by 0.71."), ("How do you ask for all the attempts by Mia that were off by more than 12?", "tags.who = 'Mia' and metrics.off > 12"), ("Why is the finished model kept with the attempt?", "So that you can use exactly this one, without training it again.")]
SOURCES = ["Zaharia and others, *Accelerating the Machine Learning Lifecycle with MLflow*, 2018; Hastie, Tibshirani and Friedman, *The Elements of Statistical Learning*, on the one-standard-error rule."]
HERO = 1


def steps():
    return [
        step("A notebook for two", "A notebook for two",
             """Mia and Tom want to predict how much ice cream will be sold. Mia tries out simple curves during the day, and Tom tries more flexible ones in the evening. In the past, they would have sent each other little notes: I think my third one was quite good. Now, both of them write into the same notebook. For each attempt, it says who made it, with which settings, and with which data. There are twelve so far, six by each of them. And the notebook confirms that all of them used the same data. Otherwise, they would be comparing apples with
             pears.""", flow(("Mia", "cold"), ("one notebook", "hi"), ("Tom", "cold"), box_w=135), "no more little notes"),
        step("The best three", "The best three",
             """In the morning, they sit down over coffee and open the list. At the top, there is an attempt by Tom with five bends. It is off by eight point two five. After that come two with twelve bends, off by eight point three eight, and eight point four four. By hand, we were nearly fooled by luck, because some days are easier to guess than others. So this time, every attempt had to take five exams, each with different days, and the notebook shows the average. Tom is proud. He has the first three places! But are they really different, or are they all the
             same?""", bars([("5 bends", 8.25, "ok", "8.25"), ("12 bends", 8.38, "hi", "8.38"), ("12 bends, calmer", 8.44, "hi", "8.44")], w=260, top=10, title="off by"), "three places for Tom, but how far apart are they?"),
        step("Ask the notebook", "Ask the notebook",
             """After a few weeks, there are not twelve attempts in it, but twelve hundred. Nobody scrolls through that. So you ask. Which attempts are off by less than eight and a half? Three. Which of those have twelve bends? Two. And which ones by Mia were off by more than twelve? Four. Poor Mia. But that is not a disgrace, it is knowledge. Now everybody knows that a straight line will not do for ice cream, and nobody has to try it again. Failed attempts are worth just as much as good ones, as long as somebody has written them
             down.""", dict(type="grid", rows=[["3"], ["2"], ["4"]], row_labels=["off by less than 8.5", "and with 12 bends", "by Mia, more than 12"], col_labels=["attempts"], cell_w=110, marks={"0,0": "ok", "1,0": "hi", "2,0": "cold"}), "failed attempts are knowledge, too"),
        step("The simplest one that is good enough", "Good enough, and simple",
             """Which one do they take? The best one is off by eight point two five. But its five exams differ among themselves by zero point seven. So anything that is only a few tenths worse may just have been unlucky. There is a good rule for that. Look at everything that is hardly worse than the best one, and take the simplest of these. Here, that is the attempt with five bends. This time, it is the winner itself. With twelve bends, it would be more complicated, and no better. Simple models are easier to understand, they are quicker, and they have fewer nasty
             surprises.""", flow(("the best one", "hi"), ("all that are close", "cold"), ("the simplest", "ok"), box_w=140), "of those that are close, take the simplest"),
        step("Out of the cupboard", "Out of the cupboard",
             """Now they need the model itself. In the past, somebody would have had to train it again, and hope that the same thing comes out. But the notebook has put it into a cupboard, next to the attempt. They take it out. It has six weights, and on a warm day, it says eighty-eight ice creams. It is really the same model that was measured, and not a similar one. That sounds like a small thing. But in many companies, nobody knows any more which file belongs to which result. If you can always answer this question, you are already ahead of
             many.""", flow(("the attempt", "cold"), ("its model", "hi"), ("88 ice creams", "ok"), box_w=140), "the very same model, and not a similar one"),
        step("The best three", "What to remember",
             """To sum up. A finished notebook keeps attempts, settings, results and models in one place, for the whole team. Give each attempt several exams, so that luck does not decide. Ask questions, and do not scroll. Do not just take the winner, but the simplest one that is good enough. Keep the failed ones, because they save the others work. And always get the model out of the same cupboard that the number came from. So now we know which settings led to a result. But a result also depends on the data. And what if those suddenly change, without anybody
             noticing?""", flow(("write down", "cold"), ("ask", "hi"), ("choose simply", "ok"), box_w=135), "one notebook for all, and simple choices"),
    ]
