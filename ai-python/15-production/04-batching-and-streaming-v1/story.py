"""The story of a bus and of moving stairs."""

from course import bars, flow, step

TITLE = "Batching and Streaming"
SUBTITLE = "Two hundred people want to talk to one model. If they queue up, the last one waits for more than two minutes. With moving stairs, everybody gets on at once."
ABOUT = """
A graphics chip can write for many people at the same time, and that takes hardly any longer than for one. So how do you bring visitors together who arrive at different times, and whose answers have different lengths?

Here, you build three ways, and compare them on a clock that is calculated: one after the other, like a bus, and like moving stairs.
"""
WORDS = [("batching", "working on several questions at the same time"), ("continuous batching", "getting on and off is possible after every word"), ("streaming", "showing each word as soon as it is there"), ("throughput", "how many words are written per second, for everybody together"), ("latency", "how long one visitor has to wait")]
CODE = ["Visitor", "visitors", "one_by_one", "full_bus", "moving_stairs", "report"]
CASES = [("Steps for n answers with w words, s seats", "O(n · w / s)", "O(n · w / s)", "O(n · w), one after the other"), ("Wait for the first word", "one step", "a few steps", "the whole queue"), ("Space on the chip", "O(s · w)", "O(s · w)", "O(s · w)")]
NOTE = "The time is calculated, not measured: one step takes 20 thousandths of a second, and one more for each person on board. So everybody gets the same numbers."
BIGGER = "Real servers with moving stairs need a graphics chip, often with 24 GB or more. For a single person, a small model on an ordinary computer is enough."
MISTAKES = [("Only looking at the words per second", "The visitor feels the wait for the first word"), ("Taking on as many as possible", "Each one on board needs memory. If there is too little, everything comes to a halt."), ("Testing with only one visitor", "Alone, all ways are equally good. The difference only shows in a crowd.")]
USE = ["As soon as more than one person uses a model at the same time"]
AVOID = ["For work at night where nobody is waiting: there, the bus is fine, and simpler"]
EXERCISES = [("One step for 1 person takes 21, and for 16 people 36. How much does a word for one person cost in each case?", "21, and a little more than 2."), ("In a bus, there are answers with 5 and with 400 words. When can the first one get off?", "In our bus, only when the longest one has finished. For 395 words, the seat is empty."), ("Why does streaming not make anything quicker?", "The last word comes at the same time. But you can begin to read much earlier.")]
SOURCES = ["Yu and others, *Orca: A Distributed Serving System for Transformer-Based Generative Models*, 2022; Kwon and others, *Efficient Memory Management for Large Language Model Serving*, 2023."]
HERO = 3


def steps():
    return [
        step("Two hundred visitors", "Two hundred visitors",
             """Your help desk is a success. Within less than a minute, two hundred people want something from it. They do not come neatly one after the other, but just as they like. Some answers have only five words, others four hundred, and nobody knows that beforehand. You have one single graphics chip. How do you serve them all? There is something you should know about such a chip. Writing one word for one person takes twenty-one thousandths of a second. For sixteen people at once, it takes only thirty-six. It is like a bus. Whether one person is on board or sixteen, it drives
             anyway.""", bars([("1 person", 21, "bad", "21"), ("16 people", 36, "ok", "36")], w=280, title="thousandths of a second for one word each"), "the bus drives anyway"),
        step("One after the other", "One after the other",
             """The simplest way is a queue. Whoever is at the front is served until they have finished, and then it is the next one's turn. It is fair, and simply programmed. But the chip is nearly empty all the time, like a big bus with a single passenger. It writes forty-eight words a second. More visitors arrive than it can serve, and the queue gets longer and longer. On average, people wait for seventy-seven seconds until the first word appears. Who would do that? After ten seconds, most of them would have closed the page
             again.""", flow(("one is being served", "ok"), ("and all the others wait", "bad"), box_w=185), "a big bus with one passenger"),
        step("The bus", "The bus",
             """So we fill the bus. Up to sixteen people get on, and the chip writes for all of them at the same time. Now it is ninety-nine words a second, twice as many. The first word comes after twenty-five seconds. That is better, but still not good. Why? Because nobody may get off before the last stop. If one person wants a long story, all the others sit there with their finished answers, and their seats are wasted. And whoever arrives at the bus stop just after it has left has to wait for the whole
             trip.""", dict(type="grid", rows=[["word", "done", "empty", "empty"], ["word", "word", "word", "word"], ["word", "word", "done", "empty"]], row_labels=["short", "very long", "middle"], cell_w=72, marks={"0,0": "hi", "0,1": "ok", "0,2": "bad", "0,3": "bad", "1,0": "hi", "1,1": "hi", "1,2": "hi", "1,3": "hi", "2,0": "hi", "2,1": "hi", "2,2": "ok", "2,3": "bad"}), "everybody waits for the longest answer"),
        step("The moving stairs", "The moving stairs",
             """Think of moving stairs in a department store. Nobody waits until they are full. You get on when you come, and get off when you are at the top. We do the same. After every single word, we look: who has finished? They get off. Who is waiting? They get on. The chip is always well filled. Now it writes one hundred and fifty-seven words a second, more than three times as many as in the beginning. And the first word is there after four hundredths of a second, in place of seventy-seven seconds. It is the same chip and the same model. Only the order is
             different.""", bars([("one by one", 48, "bad", "48"), ("the bus", 99, "hi", "99"), ("moving stairs", 157, "ok", "157")], w=280, title="words per second"), "on and off, after every word"),
        step("Word by word", "Word by word",
             """There is one more thing we can do, and it costs nothing at all. Until now, we could have waited for the complete answer, and then shown it. The visitor would stare at an empty page for more than a second, and with long answers, for much longer. So we show each word as soon as it is there. The last word does not come any earlier. But you can begin to read at once, and you notice that something is happening. It is like in a restaurant. If the bread is on the table right away, nobody complains about the wait for the main
             course.""", bars([("complete answer", 1.2, "bad", "1.2 s"), ("first word", .04, "ok", "0.04 s")], w=270, title="until something can be seen"), "the bread comes first"),
        step("When too many come", "When too many come",
             """How many visitors can the stairs carry? We let more and more of them come. With four a second, everything is fine. With eight, most of them notice nothing, but one in twenty already waits for about two seconds. With twelve, it is seven seconds for the unlucky ones, and with sixteen, almost twenty. Do you notice something? It does not get worse evenly. For a long time, nothing happens, and then suddenly, it all jams, as on a motorway. So watch the unlucky ones, and not only the average. They tell you early that you will soon need a second
             chip.""", bars([("4 a second", .05, "ok", "0.05 s"), ("8 a second", 1.97, "hi", "2 s"), ("12 a second", 7.46, "bad", "7.5 s"), ("16 a second", 19.58, "bad", "19.6 s")], w=260, title="first word, for the unlucky ones"), "for a long time nothing, and then a jam"),
        step("The moving stairs", "What to remember",
             """To sum up. A graphics chip can write for many people at once, and it would be a waste to let it work for only one. A bus is better than a queue, but everybody waits for the slowest. With moving stairs, people get on and off after every word, and that makes the chip fuller, and the wait shorter. Show the words as soon as they are there. And look at the unlucky ones, because they notice a jam first. All of this was calculated on paper. In the next version, real visitors come, all at the same
             time.""", flow(("a queue", "bad"), ("a bus", "hi"), ("moving stairs", "ok"), box_w=140), "the same chip, but a better order"),
    ]
