"""The story of a model that still thought it was last year."""

from course import bars, flow, step

TITLE = "Watching a Model"
SUBTITLE = "The model has not changed. The program has not changed. And yet, it is suddenly wrong more often than right. What has happened? The world has changed."
ABOUT = """
A model learns from the past. But customers get younger, prices rise, and habits change. No error message appears. The answers simply get worse.

Here, you build a guard who compares each week with the time of the training. You see what it notices, and what it cannot notice, and why it should not shout too often.
"""
WORDS = [("data drift", "the questions change: different customers, different prices"), ("concept drift", "the questions look the same, but the right answers are different"), ("population stability index", "a number for how different two distributions are"), ("monitoring", "watching all the time, not only at the beginning"), ("retraining", "learning again with new examples")]
CODE = ["week", "Model", "Model.right", "shift", "Guard", "Guard.look", "Guard.alarm", "false_alarms"]
CASES = [("Time to check n orders with c columns", "O(n · c)", "O(n · c)", "O(n · c)"), ("Space for m old orders", "O(m · c)", "O(m · c)", "O(m · c)"), ("Until it is noticed", "at once, if the questions change", "a few weeks", "never, if nobody looks at the real outcomes")]
NOTE = "The shoe shop and its customers are made by the program, so we know exactly when something changes."
MISTAKES = [("Only checking whether the program is running", "It runs perfectly, and gives wrong answers"), ("Sounding the alarm at every little thing", "After the tenth false alarm, nobody looks any more"), ("Training anew without looking", "Perhaps the data are simply broken. Then the new model learns the mistake.")]
USE = ["For every model that is used for longer than a few weeks"]
AVOID = ["Never do without it. But with only a few cases a week, collect them for longer before you compare."]
EXERCISES = [("The guard finds nothing, but the model gets worse. What has changed?", "Not the customers, but their behaviour. The same questions now have different answers."), ("Why does it shout so often with only 30 orders?", "In ten boxes, there are only three each. Chance alone makes large differences."), ("Parcels come back after 3 weeks. How long does nobody notice a silent change, at least?", "Three weeks. Until then, the right answers are missing.")]
SOURCES = ["Gama and others, *A Survey on Concept Drift Adaptation*, 2014; Breck and others, *The ML Test Score*, 2017."]
HERO = 3


def steps():
    return [
        step("A good start", "A good start",
             """A shoe shop on the internet has a problem. Many parcels come back. So a small model learns to guess beforehand which ones these will be. It has seen four thousand orders from eight weeks, and knows for each one the price, the age of the customer, and the size. In week ten, it is right in seventy-eight percent of all cases. Everybody is happy, and turns to other things. That is exactly how most stories about models end. But a model is not like a chair, which you make once, and then it just stands there. It is more like a map of a town where people are always
             building.""", flow(("learned in spring", "cold"), ("the world goes on", "hi"), ("still right?", "bad"), box_w=150), "a map of a town where people keep building"),
        step("Compare with last year", "Compare with the past",
             """So we hire a guard. It does not know any right answers, but it knows how the customers were in the past. It puts them into ten boxes by age, so that each box is equally full. Every week, it does the same with the new customers. If the boxes are still about equally full, all is well. In week ten, there is hardly any difference. In week twenty, the guard shouts: the age! The boxes with young people are overflowing, and those with older ones are nearly empty. The shop has advertised on the telephone, and suddenly, a lot of young people are
             coming.""", bars([("price", .04, "ok", "0.04"), ("age", 1.30, "bad", "1.30"), ("size", .02, "ok", "0.02")], w=280, title="difference from the past, in week 20"), "the age has changed, and the rest has not"),
        step("An alarm is not yet a disaster", "An alarm is not yet a disaster",
             """Is this bad now? We look at the real outcomes. Seventy-two percent are still right, in place of seventy-eight. That is a little less, but no disaster. The model had seen young people before, only not so many of them. What it has learned about them is still correct. So an alarm does not mean, repair everything at once. It means: please have a look. It is like the light in your car that tells you that it is freezing outside. You do not stop, but you drive a little more
             carefully.""", bars([("week 10", 78, "ok", "78%"), ("week 20", 72, "hi", "72%")], w=280, top=100, title="right"), "please have a look, and stay calm"),
        step("The silent change", "The silent change",
             """In week thirty, something much worse happens. The guard compares it with the week before, and says: no alarm. The customers have the same age, the prices are the same, and so are the sizes. But only thirty-six percent are right! A coin would do better. What happened? The people are the same, but they behave differently. A new shop sells cheap shoes, and people now send back the cheap ones, and not the expensive ones. The guard cannot see that. It only knows the questions, and not the answers. And as parcels come back after three weeks, we only find out in week
             thirty-three.""", dict(type="grid", rows=[["changed", "72%"], ["the same", "36%"]], row_labels=["week 20", "week 30"], col_labels=["the customers", "right"], cell_w=125, marks={"0,0": "hi", "0,1": "ok", "1,0": "ok", "1,1": "bad"}), "the same people, but different habits"),
        step("Learn again", "Learn again",
             """What helps? The model has to learn again. As soon as the first parcels from the new time have come back, we take four weeks of new orders, and train a new model with them. In week thirty-six, the old model gets thirty-eight percent, and the new one seventy-one. But do not simply throw the new one into the shop. First, let both of them run side by side, and compare. And before that, ask what has really happened. If somebody has only mixed up two columns, then the new model would diligently learn this
             mistake.""", bars([("the old model", 38, "bad", "38%"), ("a new one", 71, "ok", "71%")], w=280, top=100, title="right in week 36"), "with new examples, it is right again"),
        step("A guard who shouts too often", "A guard who shouts too often",
             """There is one more thing that you have to know about guards. We let it look at two hundred quiet weeks, in which nothing happened at all. With five hundred orders a week, it stays silent, as it should. With a hundred, it already shouts for nothing now and then. And with only thirty, it shouts in ninety-six percent of the weeks! With so few customers, the boxes are filled unevenly just by chance. You know the story of the boy who cried wolf. In the end, nobody came any more. So if there are only a few cases, collect them for
             longer.""", bars([("30 orders", 96, "bad", "96%"), ("100 orders", 6, "hi", "6%"), ("500 orders", .4, "ok", "0%")], w=280, top=100, title="false alarms in quiet weeks"), "whoever cries wolf too often is not believed"),
        step("The silent change", "What to remember",
             """To sum up. A model stays as it is, but the world does not. A guard compares new questions with those of the past, and it notices at once if other people come. But if the same people behave differently, only the real outcomes will tell you, and these often come late. So collect them, always. Do not shout too often, and look carefully before you train again. A guard like this takes only a few lines. In the next version, a finished tool does the work, with reports that you can show to
             others.""", flow(("watch the questions", "cold"), ("collect the outcomes", "hi"), ("learn again", "ok"), box_w=155), "the world goes on, so keep watching"),
    ]
