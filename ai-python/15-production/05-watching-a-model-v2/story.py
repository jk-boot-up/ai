"""The story of a guard with finished tests, a detective and a report."""

from course import bars, flow, step

TITLE = "Watching a Model"
SUBTITLE = "Every single column looks exactly as it did last year. And yet a detective can tell the old orders from the new ones. How?"
ABOUT = """
Our guard by hand put numbers into boxes. Finished tests from statistics do that better: one for numbers, and one for words. They also tell you how likely it is that a difference is only chance.

But they look at each column by itself. So we hire a detective: a small model that tries to tell old orders from new ones. If it succeeds, something has changed. In the end, there is a page that you can show to people who do not write programs.
"""
WORDS = [("Kolmogorov-Smirnov test", "the largest distance between two curves of numbers"), ("chi-squared test", "compares how often words occur"), ("p-value", "how often chance alone would bring about such a difference"), ("classifier two-sample test", "the detective: can a model tell old from new?"), ("drift report", "a page that says what has changed")]
CODE = ["compare", "alarms", "detective", "report", "orders"]
CASES = [("Time to compare n numbers", "O(n log n)", "O(n log n)", "O(n log n)"), ("Time to count n words", "O(n)", "O(n)", "O(n)"), ("Orders needed for a sure alarm", "few, if the change is large", "several hundred", "very many, if it is small")]
MISTAKES = [("Only looking at the p-value", "With very many orders, every trifle is no accident. Ask as well whether it is large enough to matter."), ("Testing a hundred columns with the same limit", "Then one of them always shouts by chance. Share the limit among them."), ("Only looking at each column by itself", "The connection between two columns can break without either of them changing")]
USE = ["For every model that works for longer than a few weeks"]
AVOID = ["As a substitute for the real outcomes. A guard for the questions does not see whether the answers are right."]
EXERCISES = [("The detective is right in 48 of 100 cases. Has anything changed?", "No. It is only guessing, as with a coin."), ("Why is there no alarm when people are five months older, although it is no accident?", "The distance is only 0.015. That is too small to matter."), ("Age and price have not changed. Why does the detective notice something all the same?", "They used to go together, and now they do not. It looks at both at once.")]
SOURCES = ["Lopez-Paz and Oquab, *Revisiting Classifier Two-Sample Tests*, 2017; Rabanser and others, *Failing Loudly*, 2019."]
HERO = 3


def steps():
    return [
        step("Finished tests", "Finished tests",
             """The shoe shop again. This time, we do not build the guard ourselves, but take tests that people have been using for almost a hundred years. For numbers, such as the age, a test draws two curves, one for last year and one for this week, and measures the largest distance between them. For words, such as the colour, it simply counts. In a quiet week, all distances are tiny, and nobody shouts. Then younger customers come, and the age jumps to zero point three two. Alarm! And in another week, everybody wants red shoes. Only the colour shouts, and nothing
             else.""", bars([("quiet: age", .04, "ok", "0.04"), ("younger: age", .32, "bad", "0.32"), ("fashion: colour", .21, "bad", "0.21")], w=260, title="largest distance"), "the right column shouts, and only that one"),
        step("Tiny, but no accident", "Tiny, but no accident",
             """The test also says how likely it is that a difference is mere chance. That is useful, but it can lead you astray. Suppose the shop is huge, with sixty thousand orders. The customers are now five months older on average. With so many orders, the test is quite certain: this is no accident. And it is right. But does it matter? Nobody buys different shoes because they are five months older. So our guard asks two questions. Is it real? And is it large enough to make a difference? Only if both answers are yes does it wake
             somebody up.""", flow(("is it real?", "ok"), ("is it large enough?", "bad"), ("stay silent", "cold"), box_w=145), "real, but not worth waking anybody"),
        step("What no column shows", "What no column shows",
             """Now it becomes tricky. In the past, older customers bought dearer shoes. This week, that is over. Young people buy expensive ones, and old people cheap ones, all mixed up. But there are just as many young people as before, and just as many expensive shoes. So the test for the age says: all quiet. The test for the price says: all quiet. Both are right, and both miss it. It is like a dance at which all the couples have changed partners. If you only count the men and the women, you will not notice a
             thing.""", bars([("before", .77, "ok", "0.77"), ("now", .02, "bad", "-0.04")], w=260, top=1, title="how well age and price go together"), "the same dancers, but different couples"),
        step("A detective", "A detective",
             """So we hire a detective. It is a small model, and its job is strange. It gets an order, and has to say: is this an old one, or a new one? If nothing has changed, it can only guess, and is right in half of the cases, as with a coin. In the quiet week, it manages forty-eight percent. So all is well. With the younger customers, it is seventy-two. And in the week with the mixed-up couples, in which every column was silent, it reaches sixty-six. It has noticed that something does not go together any
             more.""", bars([("quiet", 48, "ok", "48%"), ("red is in fashion", 56, "hi", "56%"), ("mixed up", 66, "bad", "66%"), ("younger", 72, "bad", "72%")], w=250, top=100, title="tells old from new"), "a coin would be right in half of the cases"),
        step("A report for everybody", "A report for everybody",
             """Notice one more thing. With the red shoes, the detective reached only fifty-six percent. That would have been too little for an alarm, but the simple test for the colour had already seen it. So both belong together, the simple tests and the detective. In the end, the guard writes a page for the browser. One line for each week, and next to it, all quiet, or have a look. No curves, and no foreign words. Because the people who have to decide what happens next are often not the ones who have written the
             program.""", dict(type="grid", rows=[["all quiet"], ["have a look"], ["have a look"], ["have a look"]], row_labels=["quiet", "younger", "red shoes", "mixed up"], cell_w=130, marks={"0,0": "ok", "1,0": "bad", "2,0": "bad", "3,0": "bad"}), "a page that everybody understands"),
        step("A detective", "What to remember",
             """To sum up. Take finished tests, one for numbers and one for words. Ask whether a difference is real, and also whether it is large enough to matter. Each column by itself does not show everything. A detective that tries to tell old from new also finds connections that have broken. Use both of them together. And write a report that others can read. Our guard now sees what goes in. But a modern assistant does many things before it answers: it searches, writes, and checks. What happens in there, and what does each step
             cost?""", flow(("simple tests", "cold"), ("a detective", "hi"), ("a clear report", "ok"), box_w=135), "column by column, and all of them together"),
    ]
