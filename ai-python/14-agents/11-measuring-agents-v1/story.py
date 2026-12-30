"""The story of three seekers and a referee."""

from course import bars, flow, step

TITLE = "Measuring Agents"
SUBTITLE = "I have found the key, says the guesser, every single time. The referee looks, and in four of ten cases, it is still lying there."
ABOUT = """
An agent says that it has finished. Is that true? And what did it cost? Whoever uses agents needs a referee who does not listen, but looks.

Here, three simple agents look for a key, each in its own way. You measure them a thousand times, and calculate what a success really costs. And you find out why ten tries are not enough, and why ninety per cent is less than it sounds.
"""
WORDS = [("success rate", "how often the goal has really been reached"), ("outcome, not output", "what counts is the state of the world, and not the words"), ("cost per success", "all the costs, divided by the successes"), ("margin of error", "how far the measured number may be off"), ("reliability", "whether it works every time, and not just once")]
CODE = ["Flat", "guesser", "orderly", "hurried", "judge", "Report", "margin", "every_time"]
CASES = [("Steps of the orderly one, with p places", "1", "p / 2", "p, and a few more if something is stuck"), ("Time to judge with r runs", "O(r · p)", "O(r · p)", "O(r · p)"), ("Space", "O(1)", "O(1)", "O(1)")]
MISTAKES = [("Asking the agent whether it has succeeded", "Look at the world: is the key there, is the order cancelled, do the tests pass?"), ("Trying it out once, and being pleased", "Luck is involved. Measure many times, and say how exact the number is."), ("Only comparing the price for each step", "Failures cost money as well. Divide everything by the successes.")]
USE = ["Before you let an agent work for others, and after every change"]
AVOID = ["If you cannot say what reaching the goal means. Then think about that first."]
EXERCISES = [("The guesser costs 8 cents a run, and succeeds in 62 of 100 cases. What does one key cost?", "About 13 cents: 8 divided by 0.62."), ("An agent succeeds in 90 of 100 cases. How likely is it that it works five times in a row?", "Only about 59 per cent."), ("Why is the orderly one the most expensive for each key, and still the best choice for some?", "It never fails. Where a failure is expensive, that is worth more than a few cents.")]
SOURCES = ["Yao and others, *τ-bench: A Benchmark for Tool-Agent-User Interaction*, 2024; Kapoor and others, *AI Agents That Matter*, 2024."]
HERO = 2


def steps():
    return [
        step("Three seekers", "Three seekers",
             """A key is lying in one of twelve places. Now and then, a drawer is stuck, and you have to try again. There are three applicants for the job of finding it. The guesser looks here and there, remembers nothing, and is always in a good mood. The orderly one goes through all the places in turn, and tries again if something is stuck. That takes more thinking, so each step costs twice as much. The hurried one also goes in turn, but never looks twice. If a drawer is stuck, bad luck. Which of them would you hire? Do not decide yet. We have a
             referee.""", dict(type="grid", rows=[["here and there", "1 cent"], ["in turn, tries again", "2 cents"], ["in turn, only once", "1 cent"]], row_labels=["guesser", "orderly", "hurried"], col_labels=["how", "a step"], cell_w=145, marks={"0,0": "hi", "1,0": "hi", "2,0": "hi"}), "three applicants for one job"),
        step("Look, do not listen", "Look, do not listen",
             """The guesser comes back, and says: I have found the key! Wonderful, you might think, and pay. But the referee does not say anything. The referee goes into the hall, opens the box, and there lies the key. It has not been found at all. The guesser did not want to cheat. It says that every time, because that is how such sentences usually end. Language models have the same habit. They say, I have cancelled your order, and in the books, nothing has changed. So there is only one rule for a good referee: look at the world, and not at the
             words.""", flow(("I have found it!", "hi"), ("the referee looks", "cold"), ("still in the box", "bad"), box_w=145), "look at the world, and not at the words"),
        step("A thousand times", "A thousand times",
             """Once is no use, because luck is involved. So each of them has to search a thousand times, in a different flat each time. The guesser says a thousand times that it has the key. In fact, it was only in sixty-two of a hundred cases. The hurried one found it in ninety, and otherwise admitted that it did not. The orderly one always found it. So there are two different numbers here: what an agent claims, and what it achieves. If they are far apart, be careful. An agent that says honestly, I did not manage it, is worth more than one that always
             shines.""", dict(type="grid", rows=[["100%", "62%"], ["100%", "100%"], ["90%", "90%"]], row_labels=["guesser", "orderly", "hurried"], col_labels=["says", "did"], cell_w=105, marks={"0,0": "bad", "0,1": "bad", "1,0": "ok", "1,1": "ok", "2,0": "hi", "2,1": "hi"}), "what it claims, and what it achieves"),
        step("What did it cost", "What did it cost?",
             """And the money? The guesser costs eight cents a search, and the orderly one fourteen. So the guesser is cheaper, isn't it? No, because its failures have to be paid for as well. So we divide all the costs by the number of keys that were really found. Then a key from the guesser costs almost thirteen cents, and one from the orderly one fourteen. That is hardly any difference! And the hurried one is the cheapest by far, with not even eight cents. This is the honest price. Whoever only shows you the price of a single step is hiding half of the
             bill.""", bars([("guesser", 12.9, "bad", "12.9"), ("orderly", 14.1, "hi", "14.1"), ("hurried", 7.6, "ok", "7.6")], w=270, title="cents for each key that was found"), "failures have to be paid for as well"),
        step("Ten tries are not enough", "Ten tries are not enough",
             """How often do you have to measure? We try it with the hurried one. With ten runs, it finds the key in half the cases. You would send it home! With a hundred runs, it is eighty-five per cent. With a thousand, ninety. It has not become any better. The first number was simply bad luck. With ten runs, you may be off by thirty points in either direction. With a hundred, by seven. With a thousand, by two. So if somebody shows you that their new agent is better, after ten tries, smile kindly, and ask for a few hundred
             more.""", bars([("10 runs", 50, "bad", "50, give or take 31"), ("100 runs", 85, "hi", "85, give or take 7"), ("1,000 runs", 90, "ok", "90, give or take 2")], w=210, top=100, title="found, in per cent"), "with ten tries, you measure luck"),
        step("Every single time", "Every single time",
             """Ninety per cent sounds excellent. At school, that would be the best mark. But an assistant does not work only once. Suppose that it has to do five things for you today, and each works out in ninety per cent of cases. How likely is it that everything goes well? Not even sixty-one per cent. For the guesser, it is nine. Only the orderly one keeps its hundred. So for long tasks with many steps, you need agents that hardly ever fail in a single one. That is why a small improvement, from ninety to ninety-nine, is worth so much in
             practice.""", bars([("guesser", 9, "bad", "9%"), ("hurried", 61, "hi", "61%"), ("orderly", 100, "ok", "100%")], w=280, top=100, title="five times in a row"), "ninety per cent is less than it sounds"),
        step("A thousand times", "What to remember",
             """To sum up. Measure an agent by what has changed in the world, and not by what it says. Let it work many times, because luck is involved, and say how exact your number is. Divide all the costs by the successes, because that is the honest price. And ask how often it works several times in a row. Which one you hire then depends on the task. If a failure is harmless, take the cheap one. If it is expensive, take the orderly one. Our three seekers were simple programs. In the next version, a real language model sits at an order desk, and the referee opens the
             books.""", flow(("look at the world", "ok"), ("many times", "hi"), ("price per success", "hi"), box_w=145), "do not listen, look and count"),
    ]
