"""The story of a small town and its electricity."""

from course import bars, flow, step
from diary import town

TITLE = "Long Short-Term Memory with PyTorch"
SUBTITLE = "How much electricity will the town need in an hour? Three memories compete, and one of them dreams of tomorrow."
ABOUT = """
Memories with doors are not only good for words. They can read anything that happens one after another: heartbeats, prices, the weather, or the electricity of a town.

With the library, the kinds of memory can be exchanged with a single word. So you can compare them honestly, also with two very simple guesses without any learning.
"""
WORDS = [("GRU", "a smaller sister of the LSTM, with two doors and no separate diary"), ("time series", "numbers that come one after another"), ("baseline", "a simple guess that every model has to beat"), ("bidirectional", "reads from both sides"), ("autoregressive", "reads its own guesses, and so looks further ahead")]
CODE = ["Reader", "town", "windows", "dream"]
CASES = [("Time for n hours, memory m", "O(n · m²)", "O(n · m²)", "O(n · m²)"), ("Weights, 1 input", "plain: about m²", "GRU: about 3 · m²", "LSTM: about 4 · m²"), ("Looking k hours ahead", "O(k) steps", "the mistakes add up", "the mistakes explode")]
MISTAKES = [("Mixing the hours before cutting off the exam", "Then the future is in the training. Cut by time."), ("No simple comparison", "\"The same as an hour ago\" is often hard to beat"), ("Reading from both sides when you predict", "The other side is the future, and you do not have it")]
USE = ["Numbers over time: electricity, temperature, heartbeats"]
AVOID = ["If there is only a daily and a weekly rhythm: a small table can do that as well"]
EXERCISES = [("Which weights does the GRU save?", "It has three tables in place of four, so about a quarter less."), ("Chance makes a difference of 0.08 on average. Why can nobody do better than 0.064?", "The mean distance of such chance is 0.08 · √(2/π) = 0.064."), ("Why does it only have to say what changes?", "The last hour is already a good guess. The small rest is easier to learn.")]
SOURCES = ["Cho and others, 2014, for the GRU. The town and its numbers are invented."]
HERO = 0


def series(a, b, mark="cold"):
    u = town(24 * 14)
    return dict(type="chart", x=(a, b), y=(0, 4.5), w=440, h=180, xticks=[(a + 24 * i, f"day {i + 1}") for i in range((b - a) // 24)], xlabel="", ylabel="electricity", lines=[([(i, float(u[i])) for i in range(a, b)], mark)])


def steps():
    return [
        step("A town and its electricity", "How much electricity?",
             """You run the power station of a small town. If you make too little, it gets dark. If you make too much, it is wasted. So you must know how much will be needed in an hour. At four in the night, everybody is asleep, and it is zero point nine. At seven in the evening, people cook and watch television, and it is three point four. On weekends it is less, and in cold weeks more. And there is always a bit of chance in it. All of this comes one after another, hour by hour, just like words in a
             sentence.""", series(0, 120), "five days in the life of a town"),
        step("Without learning", "First, two very simple guesses",
             """Before we bring in a network, we make two very simple guesses. The same as an hour ago: that is wrong by zero point two two on average. The same as yesterday at this time: zero point two nine. Everything we build must be better than that, or we can save ourselves the trouble. People often forget this step. They build a large network, are proud of its result, and do not notice that a single line would have done the same. So always begin with the simplest guess that you can think
             of.""", bars([("as an hour ago", .216, "hi", "0.216"), ("as yesterday", .285, None, "0.285")], w=280, title="wrong by, on average"), "every network has to beat this"),
        step("Three memories", "Three memories compete",
             """Now three memories read the last two days, and say what comes next. The plain one is wrong by zero point one two five. That is much better than our guesses. The diary with three doors gets to zero point one zero eight. And its smaller sister, which has only two doors and no separate diary, is almost as good, with a quarter fewer weights. Nobody can get below zero point zero six four, because that is pure chance. So the differences are small. For a rhythm of a day, even a plain memory is
             enough.""", bars([("plain", .125, None, "0.125"), ("the smaller sister", .112, "ok", "0.112"), ("diary with doors", .108, "ok", "0.108"), ("pure chance", .064, "dim", "0.064")], w=280, title="wrong by, on average"), "all are good, and the doors help a little"),
        step("Dream of tomorrow", "Dream of tomorrow",
             """But one hour is not much. What about the whole of tomorrow? Then the network has to dream. It guesses the next hour, and reads its own guess as if it had really happened. From that, it guesses the next one, twenty-four times. It gets the rhythm right: little at night, more at noon, and the peak in the evening. But the whole day is too low. It says three point three in the evening, and in truth it is four. Its small mistakes have added up. So the further you dream ahead, the less you should trust
             it.""", dict(type="chart", x=(2, 24), y=(0, 4.5), w=400, h=190, xticks=[(3, "3"), (7, "7"), (12, "12"), (19, "19"), (23, "23")], xlabel="hour of tomorrow", ylabel="electricity", lines=[([(3, 1.1), (7, 1.2), (12, 2.0), (19, 3.3), (23, 1.9)], "hi", "dreamed"), ([(3, 1.5), (7, 1.7), (12, 2.6), (19, 4.0), (23, 2.1)], "cold", "true")]), "the rhythm is right, but it is too low"),
        step("More than one memory", "Two floors, or both sides",
             """The library can do even more, with one word each. You can put one memory on top of the other: the upper one reads what the lower one says. That is useful if there are small and large patterns. Or you let one read from front to back, and another from back to front. For a sentence that helps a lot, because the end often explains the beginning. But not for our town! There, reading from the back would mean knowing tomorrow already. If a program is suspiciously good at predicting, it has often secretly seen the
             future.""", flow(("from the front", "cold"), ("both together", "ok"), ("from the back", "hi"), box_w=155), "for sentences yes, for the future no"),
        step("Three memories", "What to remember",
             """To sum up. Memories with doors read anything that comes one after another, not only words. In the library, you change the kind with one word, so try several of them. The smaller sister with two doors is often just as good. First make the simplest guess that there is, and then see whether the network beats it. Cut the exam off by time, and never let it see the future. And if it reads its own guesses, it can dream of tomorrow, but its mistakes add
             up.""", series(0, 72), "first a simple guess, then a network"),
    ]
