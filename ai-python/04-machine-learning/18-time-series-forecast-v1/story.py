"""The story of an ice cream seller who orders milk on Sunday."""

from course import bars, flow, step
from demo import DAYS, ice_cream
from sales import WEEK, Forecaster, smooth

TITLE = "Time Series Forecast"
SUBTITLE = "How many ice creams next week? Remember a level, a trend, and what each day of the week is like."
ABOUT = """
Some data have an order: yesterday comes before today. You may not shuffle them, and in the exam you may not look into the future.

This project builds a famous forecaster by hand. It remembers only nine numbers: the level, the trend, and one addition for each day of the week. After each day, it corrects them a little. That is enough to beat many complicated models.
"""
WORDS = [("time series", "values with an order in time"), ("level", "how much is sold at the moment, without the whims of the days"), ("trend", "how the level changes from day to day"), ("seasonality", "a pattern that repeats, here every week"), ("exponential smoothing", "new = old + a part of the mistake"), ("rolling exam", "standing at many days in the past, and forecasting from each of them")]
CODE = ["smooth", "Forecaster", "rolling_exam", "same_as_last_week"]
CASES = [("Time to learn, n days", "O(n)", "O(n)", "O(n)"), ("Time for one new day", "O(1)", "O(1)", "O(1)"), ("Space", "O(week)", "O(week): nine numbers", "O(week)"), ("Quality", "a steady pattern", "a pattern that changes slowly", "a sudden break, such as a new competitor next door")]
MISTAKES = [("Shuffling the days before the exam", "Then the model knows tomorrow. Always test on later days."), ("No simple rival", "\"Like last week\" is hard to beat. Always compare with it."), ("Continuing the trend for ever", "In half a year it is autumn")]
USE = ["Stable patterns with a level, a trend and a season", "Thousands of products at once, because it is so cheap"]
AVOID = ["When something from outside decides, such as the weather or a sale"]
EXERCISES = [("The level is 100, today 120 were sold, and the trust is 0.2. What is the new level?", "100 + 0.2 · 20 = 104."), ("What does a trust of 1 mean?", "The level is always the last value. Nothing is smoothed."), ("Why is the average of all days so bad here?", "The sales grow. The average is always far behind.")]
SOURCES = ["Holt, 1957; Winters, *Forecasting Sales by Exponentially Weighted Moving Averages*, 1960.", "The sales are made up."]
HERO = 3
SALES = ice_cream()


def curve(values=None, lines=(), last=8, **more):
    v = SALES[-last * WEEK :] if values is None else values
    return dict(type="chart", x=(0, len(v)), y=(more.pop("low", 60), 290), xticks=[(i * WEEK, "") for i in range(len(v) // WEEK + 1)], xlabel="weeks", ylabel="ice creams", lines=[([(i, float(a)) for i, a in enumerate(v)], "cold"), *lines], **more)


def steps():
    past, future = SALES[:-WEEK], SALES[-WEEK:]
    m = Forecaster().fit(past)
    start = 4 * WEEK
    shown = past[-start:]
    slow, quick = smooth(past, .1)[-start:], smooth(past, .5)[-start:]
    said = [m.ahead(d) for d in range(1, 8)]
    return [
        step("Ice cream in spring", "Milk for next week",
             """It is Sunday evening. An ice cream seller has to order the milk for the whole of next week. If he orders too little, the children go home without ice cream. If he orders too much, the milk turns sour. He has written down how much he sold on each day. In the first week of spring, there were seventy-six on Monday, and one hundred and forty-four on Saturday. By now it is more than twice as many on a Monday. So there are two things in there. It grows from week to week, and each week has the same
             shape.""", curve(), "it grows, and every week has a shape"),
        step("A level that follows", "Correct yourself a little",
             """First, the level: how much is sold at the moment, apart from the whims of single days? We keep one number in mind. After each day, we compare it with what was really sold, and move it a small part of the way. New level is old level, plus a part of the mistake. If the part is large, the level jumps up and down with each day. If it is small, it follows calmly, but it lags behind. So you must decide how much you trust a single
             day.""", curve(shown, [([(i, float(a)) for i, a in enumerate(slow)], "ok", "small part"), ([(i, float(a)) for i, a in enumerate(quick)], "bad", "large part")]), "calm and late, or quick and nervous"),
        step("What it has learned", "Level, trend, and the week",
             """The level alone is not enough. It always lags behind, because the sales grow. So we remember a second number: how much more is it each day? That is the trend. And seven more numbers, one for each day of the week. On a Monday it is twenty-three below the level, and on a Saturday thirty-five above. After each day, all of these are corrected a little in the same way. In the end, the seller has nine numbers in his head. The level is two hundred and twenty-three, and it grows by about one ice cream a
             day.""", bars([(d, v, "ok" if v > 5 else "bad" if v < -5 else None, f"{v:+.0f}") for d, v in zip(DAYS, m.week, strict=True)], w=280, title="compared with the level"), "nine numbers are the whole memory"),
        step("The next week", "The next week",
             """And how does the forecast work? Take the level. Add the trend, once for each day that lies ahead. Then add what is typical for that day of the week. For Monday, that makes two hundred and one, and for Saturday two hundred and sixty-four. A week later, we know the truth. On Saturday it was two hundred and sixty-two. On Thursday, the forecast was twenty too high. Perhaps it rained. Nobody can know such things in advance. But on most days, the forecast was
             close.""", dict(type="chart", x=(-.3, 6.3), y=(170, 280), xticks=list(enumerate(DAYS)), ylabel="ice creams", lines=[([(i, float(a)) for i, a in enumerate(future)], "cold", ""), ([(i, float(a)) for i, a in enumerate(said)], "ok", "")], points=[*((i, float(a), "cold") for i, a in enumerate(future)), *((i, float(a), "ok") for i, a in enumerate(said))], labels=[(5.1, 272, "forecast", "ok"), (3, 199, "really", "cold")]), "forecast and truth"),
        step("A fair exam", "A fair exam",
             """Is that good? We compare it with simple rivals. And we must be fair: with time, you may never look ahead. So we stand at many Sundays in the past, forget everything that came later, and forecast the next week each time. The average of all days is wrong by forty-nine. Whoever says that every day will be like the last one is wrong by twenty-two. Whoever says, just like last week, is wrong by only eleven. That is a strong rival! Our nine numbers get
             eight.""", bars([("the average so far", 49, "bad", "49"), ("like the last day", 22, "bad", "22"), ("like last week", 11, "hi", "11"), ("nine numbers", 8, "ok", "8")], w=300, title="wrong by how many ice creams a day"), "always compare with last week"),
        step("Far ahead", "Do not look too far",
             """Now the seller gets bold. How many will it be in half a year? The forecaster answers without hesitation: four hundred and forty a day. But then it is the middle of autumn! It only knows that it has always grown so far. It has never seen an autumn, and it does not know that it does not know. For the next week, a trend is worth gold. For next year, it is a joke. The further you look ahead, the more humble you should
             be.""", bars([("now", 247, "cold", "247"), ("in half a year?", 440, "bad", "440")], w=290), "ice cream in autumn"),
        step("What it has learned", "What to remember",
             """To sum up. Data with an order in time must stay in order. A good forecast remembers the level, the trend, and the typical shape of a week. After each day, it corrects itself by a small part of its mistake. That is all: nine numbers. Test it by standing in the past and never looking ahead. Always compare with the simplest rival, which says that it will be like last week. And do not trust a forecast that looks further than its
             experience.""", flow(("the level", "cold"), ("+ the trend", "hi"), ("+ the day of the week", "ok"), box_w=175), "three parts make a forecast"),
    ]
