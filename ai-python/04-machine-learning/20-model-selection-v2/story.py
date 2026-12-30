"""The story of a restaurant owner and four consultants."""

from course import bars, flow, step

TITLE = "Model Selection with scikit-learn"
SUBTITLE = "Four consultants, three ways to search, and the question that is worth more than all of them."
ABOUT = """
The library holds the exams, tries out settings and picks the best. You only have to decide where it should look, and how much work it may do.

It turns out that throwing darts is as good as checking every corner, and that a knockout cup is far cheaper. And that often the best thing to do is something quite different: collect more examples.
"""
WORDS = [("grid search", "trying every combination on a grid"), ("random search", "trying combinations at random"), ("successive halving", "many candidates with little data; only the best third goes on with more data"), ("hyperparameter", "a setting that is chosen before learning"), ("learning curve", "how good the model gets with more examples")]
CODE = ["candidates", "marks", "searches", "work", "around"]
CASES = [("Trainings, grid with v values for s settings, k piles", "O(vˢ · k)", "O(vˢ · k)", "O(vˢ · k): explodes with every new setting"), ("Trainings, random, t darts", "O(t · k)", "O(t · k)", "O(t · k)"), ("Trainings, knockout, c candidates", "about O(k · log c) full ones", "the same", "the same; a slow starter may be thrown out too early"), ("Space", "O(results)", "O(results)", "O(results)")]
MISTAKES = [("A grid in equal steps", "Settings such as C work in factors of ten. Search in powers."), ("Searching for days for half a percent", "Look at the mistakes, find better columns, or collect more examples"), ("Preparing the data outside of the search", "Put the whole recipe into the search")]
USE = ["Random darts as a first way to search", "The knockout cup when one training takes long"]
AVOID = ["A grid with more than two or three settings"]
EXERCISES = [("Three settings with ten values each, five piles. How many trainings?", "5,000."), ("Why can darts be better than a grid?", "If only one setting matters, eight grid lines test only eight values of it, but twenty darts test twenty."), ("When is the knockout cup unfair?", "When a candidate is only good with a lot of data. It goes out in the first round.")]
SOURCES = ["Bergstra and Bengio, *Random Search for Hyper-Parameter Optimization*, 2012; Jamieson and Talwalkar, 2016, for the knockout.", "The guests are made up."]
HERO = 2


def steps():
    return [
        step("Four consultants", "Four consultants",
             """The owner of a restaurant wants to know which guests will come back. Four consultants offer their help, and each one swears by a different model. She lets all of them take the same ten exams. Logistic regression reaches seventy-three percent, and the nearest neighbours seventy-six. The forest and the support vectors both get seventy-eight. But these marks vary by about five points from exam to exam. So between the last three, there is no clear winner. An honest answer is: these are equally good, as far as we
             know.""", bars([("logistic regression", 73, None, "73%"), ("neighbours", 76, "hi", "76%"), ("forest", 78, "ok", "78%"), ("support vectors", 78, "ok", "78%")], w=290, top=100), "the same ten exams for everybody"),
        step("Three ways to search", "Every corner, or darts?",
             """The support vectors have two settings, and they can still be tuned. The thorough way is a grid: eight values for one, times eight for the other. That is sixty-four attempts, and each has five exams. The lazy way is to throw twenty darts at the board, and see where it is good. The surprise is that the darts are just as good, with a third of the work. Usually there is a whole region that is good, and with a few darts you surely hit it
             somewhere.""", dict(type="chart", x=(-2.3, 3.3), y=(-4.4, 1.4), xticks=[], yticks=[], xlabel="strictness", ylabel="gamma", r=4, points=[*((i * 5 / 7 - 2, j * 5 / 7 - 4, None) for i in range(8) for j in range(8)), *((a, b, "ok") for a, b in ((.74, -.42), (1.3, -2.8), (-1.4, .6), (2.6, -1.1), (-.6, -3.6), (.2, .9), (2.1, -3.3), (-1.8, -1.6), (1.7, .2), (-.3, -1.9)))]), "a full grid, and a few random darts"),
        step("Three ways to search", "The knockout cup",
             """It gets even cheaper with a knockout cup. Twenty-seven candidates begin, but each one may learn from only fifty guests. That is quickly done. Only the best third goes on, and now gets three times as many guests. Then again. In the end, three are left, and only these cost real work. All in all, it is as much work as seven full attempts, in place of sixty-four. There is a risk, of course. Somebody who needs a lot of data to shine is thrown out in the first
             round.""", bars([("every corner", 64, "bad", "64"), ("random darts", 20, "hi", "20"), ("knockout cup", 7, "ok", "7")], w=320, title="work, in full attempts"), "many begin, and few go on"),
        step("The final exam", "Was it worth it?",
             """Now the final exam, with more than two thousand new guests. Without any search, the support vectors get seventy-eight point eight percent. After the thorough grid it is seventy-eight point zero. After the darts and the cup, seventy-nine point zero. So we have searched and searched, and gained almost nothing! That happens more often than people like to admit. Good libraries have good settings from the start. Search a little, but do not expect a
             miracle.""", bars([("without a search", 78.8, "ok", "78.8%"), ("every corner", 78.0, None, "78.0%"), ("random darts", 79.0, "ok", "79.0%"), ("knockout cup", 79.0, "ok", "79.0%")], w=300, top=100), "almost the same, whatever we did"),
        step("How honest was the promise", "How honest was the promise?",
             """The search had promised seventy-eight point eight percent. An exam around the whole search says seventy-six point eight. The difference is small this time, because we only tried twenty settings, and all the good ones are similar. But the outer exam is the number that you may tell others. In the library, that is one single line: you put the whole search into the exam, as if it were a model. And in a certain way, it is
             one.""", flow(("a search is a model", "cold"), ("put it into the exam", "hi"), ("76.8%", "ok"), box_w=185), "the number that you may tell others"),
        step("Would more examples help", "The better question",
             """There is a question that is worth more than any search. Would more examples help? We let the model learn from seventy-five guests, and it gets seventy-three percent. With one hundred and fifty, it is seventy-four, with three hundred seventy-six, and with six hundred, seventy-nine. It is still rising! So the owner should not hire a fifth consultant. She should ask more guests. If the curve were flat, more guests would not help, and she would need better questions
             instead.""", dict(type="chart", x=(0, 640), y=(70, 82), xlabel="guests to learn from", ylabel="right, in percent", lines=[([(75, 73), (150, 74), (300, 76), (600, 79)], "ok")], points=[(75, 73, "ok"), (150, 74, "ok"), (300, 76, "ok"), (600, 79, "ok")]), "still rising: more examples help"),
        step("The final exam", "What to remember",
             """To sum up. Give all models the same exams, and look at how much the marks vary, before you name a winner. To search for settings, random darts are nearly always enough, and a knockout cup is cheaper still. Put an exam around the search, and only believe that one. And do not search for ever. Look at whether more examples would help, and which columns are missing. You have now met all the classic models. Next, we build a machine that finds its own
             columns: a neural network.""", flow(("compare fairly", "cold"), ("search a little", "hi"), ("collect more examples", "ok"), box_w=180), "a little searching, and better data"),
    ]
