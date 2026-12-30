"""The story of three summers of ice cream, and of a forecast that peeked."""

from course import bars, flow, step

TITLE = "Time Series Forecast with pandas and scikit-learn"
SUBTITLE = "Turn the past into columns, and any model can forecast. But never let it peek into the future."
ABOUT = """
Models for tables know nothing about time. But if you give each day a few columns that describe its past, they can forecast as well.

That is powerful, and dangerous. There are two ways to cheat without noticing: shuffling the days before the exam, and using a column that nobody could know in time. Both give wonderful marks, and a bad surprise later.
"""
WORDS = [("lag", "a value from a fixed number of days before"), ("rolling average", "the average of the last days, moving along"), ("leakage", "the model knows something that it could not know in real life"), ("time series split", "each exam lies later than everything that was learned"), ("horizon", "how far ahead you forecast")]
CODE = ["columns", "exam", "last_week", "line", "trees"]
CASES = [("Time to make the columns, n days", "O(n)", "O(n) for each column", "O(n) for each column"), ("Time to learn", "line: O(n · k²)", "trees: O(n · k) for each tree", "the same, once for each exam"), ("Space", "O(n · k)", "O(n · k)", "O(n · k)")]
MISTAKES = [("Shuffling the days", "Use `TimeSeriesSplit`"), ("Columns that are not known yet", "Ask for each one: do I have this number on the day when I must decide?"), ("Trees and growing sales", "A tree cannot say more than it has ever seen. A line can.")]
USE = ["When other things matter as well, such as holidays, prices or a weather forecast"]
AVOID = ["Very short histories: the simple forecaster with a level and a trend is better there"]
EXERCISES = [("You must order seven days ahead. May you use the sales of yesterday, counted from the day you forecast?", "No. On the day of the order, that yesterday still lies in the future."), ("Why is there a gap of a week between learning and exam?", "Otherwise the last known days would lie closer to the exam than they ever do in real life."), ("How could you use the heat after all?", "Use the weather forecast from seven days before, with its mistakes.")]
SOURCES = ["Hyndman and Athanasopoulos, *Forecasting: Principles and Practice*.", "The sales are made up."]
HERO = 3


def steps():
    return [
        step("Three years of ice cream", "Three years of ice cream",
             """The ice cream seller has kept his notebook for three years now. In July, he sells one hundred and sixty-five a day, and in January only ninety-two. Every year there are more customers. At weekends it is busy, and on hot days even more so. So a lot of things come together. Could we use one of the models that we know, a line, or a team of trees? They are good with tables. But they do not know what yesterday is. For them, every row stands
             alone.""", bars([("January", 92, "cold", "92"), ("April", 112, None, "112"), ("July", 165, "bad", "165"), ("October", 121, None, "121")], w=310, title="ice creams a day"), "more in summer, and more every year"),
        step("The past becomes columns", "The past becomes columns",
             """Here is the trick. We write the past next to each day. What was sold a week before? What was the average of a week, and of a month? Which day of the week is it, and where in the year are we? For one Monday in June, that is one hundred and seventy-two, one hundred and fifty-seven, and one hundred and fifty-three. Then comes the answer: one hundred and eighty-four were sold. Now it is an ordinary table, and any model can learn from it. We take care that all columns are already known seven days before.""",
             dict(type="grid", rows=[["172", "157", "153", "Mon", "184"]], row_labels=["a day in June"], col_labels=["a week before", "week average", "month average", "day", "sold"], cell_w=118, marks={"0,4": "ok"}), "a row now knows its own past"),
        step("Three forecasts for next week", "The line wins",
             """Now the exam. We learn from the older days, and test on later ones, never the other way round. Just like last week is wrong by seventeen. A straight line with our columns is wrong by less than fourteen. And the boosted trees, the champions of tables? Almost sixteen. The simple line wins! Why? The sales grow from year to year. A tree can only repeat what it has seen before, but a line can go on growing. The stronger model is not always the better
             one.""", bars([("like last week", 17.2, "bad", "17.2"), ("a straight line", 13.8, "ok", "13.8"), ("boosted trees", 15.8, "hi", "15.8")], w=310, title="wrong by how many ice creams"), "the simple line is the best one here"),
        step("The same exam, but shuffled", "Too good to be true",
             """Suppose that somebody shuffles the days before the exam, as we have always done until now. Suddenly the trees are wrong by only twelve! Is that wonderful? No, it is cheating. When the days are shuffled, the model learns from Monday and Wednesday, and has to guess Tuesday, which lies in between. It already knows the future. In real life, nobody will give it next Wednesday. If a forecast looks surprisingly good, do not celebrate. Look for the place where it
             peeks.""", bars([("honest exam", 15.8, "ok", "15.8"), ("shuffled", 12.2, "bad", "12.2")], w=310, title="the same trees"), "whoever shuffles the days peeks into the future"),
        step("How far ahead", "The further, the harder",
             """How far ahead do you want to look? For tomorrow, the line is wrong by eleven. For a week ahead, it is fourteen, and for four weeks, fifteen. The further away, the less the last days help. In the end, only the season and the day of the week are left. So before you build a forecast, ask when the decision has to be made. If the milk is ordered seven days before, a wonderful forecast for tomorrow is of no use at
             all.""", bars([("1 day ahead", 11.3, "ok", "11.3"), ("3 days", 12.9, None, "12.9"), ("7 days", 13.8, "hi", "13.8"), ("28 days", 15.1, "bad", "15.1")], w=310, title="wrong by how many ice creams"), "ask first when you have to decide"),
        step("A column from the future", "A column from the future",
             """There is a second trap, and it is harder to see. Somebody adds the temperature of the day. Of course that helps: the mistake falls from fourteen to eleven. But when he orders the milk, the seller does not know how hot it will be in a week! In the old notebook, the number stands neatly beside the sales, so nobody notices. So ask one question about every single column: do I really have this number on the day when I have to
             decide?""", bars([("only what is known", 13.8, "ok", "13.8"), ("with the heat of the day", 11.3, "bad", "11.3")], w=280, title="wrong by how many ice creams"), "in real life, nobody knows it yet"),
        step("Three forecasts for next week", "What to remember",
             """To sum up. Write the past next to each day, and any model for tables can forecast. Compare it with last week, and try a simple line, because trees cannot grow beyond what they have seen. Test only on later days, and never shuffle them. Ask of each column whether you will really know it in time. And if the result is too good to be true, then somebody has peeked into the future.""",
             flow(("the past as columns", "cold"), ("a simple model", "hi"), ("test on later days", "ok"), box_w=185), "learn from yesterday, and do not peek"),
    ]
