"""The story of a bus that never takes the same time twice."""

import math

from course import bars, flow, step

TITLE = "Distributions and Sampling"
SUBTITLE = "A bus never takes the same time twice. But ten thousand trips have a shape, and the shape can be trusted."
ABOUT = """
One single event cannot be predicted. Many of them together can. A distribution says how often each result comes up, and for a surprising number of things it has the same shape: a bell.

This project makes thousands of bus trips, describes them with two numbers, and shows the most useful rule about asking people: to be twice as exact, you need four times as many answers.
"""
WORDS = [("distribution", "how often each possible result comes up"), ("mean", "the usual average: add everything up, and divide by how many there are"), ("standard deviation", "how far values usually lie from the mean"),
         ("normal distribution", "the bell curve: many small, independent things added up"), ("sample", "the few that you asked, in place of all"), ("seed", "the starting point of random numbers; the same seed gives the same numbers again")]
CODE = ["trips", "summary", "spread_of_averages", "draw"]
CASES = [("Time for n values", "O(n)", "O(n)", "O(n)"), ("Space", "O(1), if values are added up one by one", "O(n)", "O(n)"), ("How exact an average is", "many answers: very", "off by the deviation, divided by the root of n", "one single answer: no idea"),
         ("Two deviations cover", "a bell: 95% of all", "most shapes: about 90 to 95%", "any shape at all: at least 75%")]
MISTAKES = [("Planning with the mean alone", "Half of the time it takes longer. Add something for the spread."), ("Asking ten friends and speaking about the whole country", "Ask enough people, and people who differ"),
            ("Believing that everything is a bell", "Incomes, fires and views of videos are not: a few huge values decide there"), ("Forgetting the seed", "Without it, nobody can repeat your result")]
USE = ["Planning with uncertain times or amounts", "Knowing how much a number from a small group can be trusted", "Starting values and noise in neural networks"]
AVOID = ["A handful of values: show them all"]
EXERCISES = [("How many answers are needed to be off by only 0.09 minutes?", "Half of 0.18, so four times as many as 100: 400."), ("There are 20 traffic lights in place of 10. How much larger is the deviation?", "The root of 2 times as large, about 1.4 times: ups and downs partly cancel out."),
             ("How do you draw rain with a chance of 10% using a ruler from 0 to 1?", "Mark the last tenth of the ruler as rain, and draw a random number between 0 and 1.")]
SOURCES = ["The bus line is made up."]
HERO = 1
SHAPE = [("24 to 26", 1.3), ("26 to 28", 12.5), ("28 to 30", 35.9), ("30 to 32", 35.6), ("32 to 34", 13.1), ("34 to 36", 1.5)]


def bell(x, mean=30, dev=1.83):
    return math.exp(-0.5 * ((x - mean) / dev) ** 2)


def chart(lines=(), areas=(), labels=()):
    from course import curve
    return dict(type="chart", x=(23, 37), y=(0, 1.15), yticks=[], lines=[(curve(bell, 23, 37), "cold"), *lines], areas=list(areas), labels=list(labels), xlabel="minutes")


def between(a, b):
    from course import curve
    return [(a, 0), *curve(bell, a, b, 40), (b, 0)]


def steps():
    return [
        step("One trip says little", "When do I have to leave?",
             """You take the bus to work, and you want to know when to leave the house. You write down five trips: twenty-nine minutes, thirty-one, thirty-one, twenty-eight, thirty. No two days are quite the same, because of the traffic lights. There are ten of them on the way, and at each one the bus waits for a moment, sometimes
             nothing, sometimes two minutes. Nobody can say how long tomorrow's trip will take. But does that mean that we know nothing?""", dict(type="array", cells=[29, 31, 31, 28, 30], index=False, title="five trips, in minutes"), "five trips, and nearly all differ"),
        step("Ten thousand trips have a shape", "Many trips have a shape",
             """Let the computer make ten thousand trips, and sort them into boxes of two minutes each. Now something wonderful happens. Seven out of ten trips take between twenty-eight and thirty-two minutes. Shorter and longer ones are rarer, equally on both sides. Below twenty-six or above thirty-four there is hardly anything. The boxes
             form a hill, high in the middle and flat at both ends, like a bell. Why? For a very long trip, all ten lights would have to be red. That almost never happens. Mostly, a bad light is made up for by a good one. Whenever many small, independent things add up, you get this same bell.""",
             bars([(n, v, "hi" if v > 30 else None, f"{v}%") for n, v in SHAPE], w=340), "ten thousand trips in boxes"),
        step("Two numbers describe it", "Two numbers are enough",
             """We can describe the whole hill with just two numbers. The first is the mean, the usual average. It says where the middle is: thirty minutes. The other one says how wide the hill is. It is called the standard deviation, and it tells you how far a trip usually lies from the middle. Here it is about two minutes. For every bell, a simple rule holds. About
             two thirds of all trips are at most one deviation away from the middle. About ninety-five of a hundred are at most two deviations away. And with three, you have practically all of them.""",
             chart(areas=[(between(26.34, 33.66), "cold"), (between(28.17, 31.83), "ok")], labels=[(30, .35, "68%", "ok"), (30, 1.08, "mean 30", "hi")]), "the mean, and the deviation of 1.8 minutes"),
        step("When to leave the house", "Do not plan with the average",
             """So when do you leave? Many people say: the bus takes thirty minutes on average, so I leave thirty minutes before. What happens? Half of the time, they are late! The average is the middle, and half of all trips take longer. Now add two deviations, about four minutes. With thirty-four minutes, you are late only two times in a hundred. Four minutes make that
             difference. So whenever somebody gives you an average, ask for the other number as well: and how much does it vary?""", chart(areas=[(between(33.66, 37), "bad"), (between(23, 33.66), "ok")], labels=[(29.9, .35, "in time", "ok"), (35.2, .25, "late", "bad")]), "34 minutes: late in about 2 of 100 trips"),
        step("How many people to ask", "How many people must I ask?",
             """You are new in town, and you do not know the bus. So you ask other passengers how long their last trip took. If you ask one person, the answer is usually off by almost two minutes. The average of four answers is off by only about one minute. With sixteen answers it is less than half a minute. Did you hear the pattern? Four times as many answers make you twice as
             exact. That is good news, because a few answers already help a lot. And it is bad news, because the last bit of exactness is very expensive. A hundred answers are usually off by about a fifth of a minute.""",
             bars([("1 answer", 1.84, "bad"), ("4 answers", .91, "hi"), ("16 answers", .46, None), ("100 answers", .18, "ok")], w=320), "off by how many minutes"),
        step("Drawing with different chances", "Drawing at random",
             """One last trick, which you will meet again when a language model picks its next word. The weather is sunny with a chance of sixty percent, cloudy with thirty, and rainy with ten. How does a computer draw a day? It takes a ruler from zero to one. The first six tenths belong to the sun, the next three to the clouds, and the last tenth to the rain. Then it throws a dart at the ruler, and looks
             where it lands. In ten draws there was no rain at all. In ten thousand draws, the shares are almost exactly right.""",
             dict(type="array", index=True, cells=["sun"] * 6 + ["clouds"] * 3 + ["rain"], marks={**{str(i): "hi" for i in range(6)}, "9": "cold"}, title="the ruler, in ten equal parts", scale=1.1), "a dart that lands anywhere on the ruler"),
        step("Two numbers describe it", "What to remember",
             """To sum up. One event is a surprise, but many events have a shape. When many small things add up, the shape is a bell. The mean says where its middle is, and the standard deviation says how wide it is. Two deviations around the middle cover about ninety-five of a hundred. Never plan with the average alone. And to be twice as exact, ask four times as many.""",
             flow("one: a surprise", ("many: a shape", "hi"), ("mean and deviation", "ok")), "from a surprise to a shape"),
    ]
