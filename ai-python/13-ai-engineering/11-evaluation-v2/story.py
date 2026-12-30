"""The story of an examiner who is examined."""

from course import bars, flow, step

TITLE = "Evaluation"
SUBTITLE = "A language model marks the answers of a help desk. That is quick and cheap. But who marks the examiner?"
ABOUT = """
Nobody can read thousands of answers by hand. So people let a language model mark them. That can work well, but only if you know its weaknesses.

Here, a small real model marks twenty answers that a person has marked before. You compare the two, give the examiner the solution, and find out that it has a favourite place. The statistics come ready-made from a library.
"""
WORDS = [("LLM as a judge", "a language model marks the answers"), ("reference answer", "the solution, which lies next to it"), ("Cohen's kappa", "how far two examiners agree beyond pure chance"), ("position bias", "the place counts more than the content"), ("binomial test", "how often would a coin do the same?")]
CODE = ["by_feeling", "with_the_solution", "marks", "agreement", "prefers_first", "by_place", "luck"]
CASES = [("Calls for n answers", "O(n)", "O(n)", "O(2n), if each pair is shown both ways round"), ("Work for a person", "a few dozen answers, once", "a sample now and then", "everything, if the examiner is no good"), ("Space", "O(n)", "O(n)", "O(n)")]
NOTE = "The marks really come from a small open model on a laptop, and are kept in the file answers.json. Larger models are better examiners, but they, too, have favourite places."
BIGGER = "To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real models", "Without this step, you see the recorded answers. With it, small open models answer on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && ollama pull all-minilm && LIVE=1 ./run.sh")]
MISTAKES = [("Trusting an examiner whom nobody has examined", "Mark some answers yourself first, and compare"), ("Only counting how often they agree", "With as many right as wrong answers, one who always says wrong is right half the time"), ("Comparing two answers in only one order", "Swap them, and only count a win if it stays a win")]
USE = ["If there are many answers in ordinary language, and the solutions are known"]
AVOID = ["If a rule can decide it: a number, a date, one word. A rule is free, and always strict."]
EXERCISES = [("An examiner says wrong every time. Half of the answers are right. How often does it agree with a person, and how much is that worth?", "In half the cases, and it is worth nothing. The agreement beyond chance is zero."), ("The second place wins 13 of 16 times. What do you do?", "Show each pair both ways round, and only count it if the same answer wins twice."), ("Only the new one is right 12 times, and only the old one 8 times. What do you say to your boss?", "That may well be luck. More questions are needed.")]
SOURCES = ["Zheng and others, *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, 2023; Cohen, *A Coefficient of Agreement for Nominal Scales*, 1960."]
HERO = 1


def steps():
    return [
        step("Twenty answers", "Twenty answers",
             """How long can I return a shoe? The solution says, fourteen days. The help desk answers: you have two weeks to send it back. Is that right? Of course it is, you say. But for a simple rule, fourteen days and two weeks are quite different. Only somebody who understands language can mark this. We have twenty such answers. A person has marked them all, and ten are right, and ten are wrong. That took a few minutes. But tomorrow, there will be two thousand, and nobody has time for that. So we would like to hand the job over to a language
             model.""", flow(("14 days", "cold"), ("two weeks", "hi"), ("the same?", "ok"), box_w=140), "only somebody who understands language can mark that"),
        step("An examiner with a good feeling", "An examiner with a feeling",
             """We show the model a question and an answer, and ask: is that right or wrong? It says wrong. And the next one? Wrong. All twenty are wrong! So it agrees with the person in ten of twenty cases. Half of them, that does not sound so bad, does it? But a stopped clock is also right twice a day. There is a number for this that takes away pure chance. Zero means no better than guessing, and one means complete agreement. Our examiner gets exactly zero. And that is no wonder. How should it know how long this shop takes back its
             shoes?""", bars([("agrees", 50, "hi", "10 of 20"), ("beyond chance", .5, "bad", "0.00")], w=270, top=100), "a stopped clock is right twice a day"),
        step("Give it the solution", "Give it the solution",
             """So we do what every teacher does, and put the solution next to it. Now the model no longer has to know anything. It only has to compare. And it agrees with the person in seventeen of twenty cases. Beyond chance, that is zero point seven, a good value. We look at the three mistakes. It has not recognised the two weeks as fourteen days. And it let through the sentence, yes, we have all sizes, although the largest one is forty-six. So you now know how far you can trust it, and where to be careful. You could not have found that out without the marks of the
             person.""", bars([("without the solution", 0.005, "bad", "0.00"), ("with the solution", .70, "ok", "0.70")], w=250, top=1, title="agreement beyond chance"), "compare, and do not guess"),
        step("Whoever comes first", "The favourite place",
             """Often, you want to know which of two answers is better. So we show the model eight pairs. We open at nine. The shop opens at nine o'clock. They are equally good. To be fair, we show each pair twice, the second time the other way round. What should come out? About half and half. But the first place wins only three times out of sixteen, and the second one thirteen times! The model simply likes what it has read last. In five of the eight pairs, it even contradicts itself. If you had only asked once, you would have thought that it had
             a reason.""", bars([("first place", 3, "bad", "3"), ("second place", 13, "bad", "13"), ("fair would be", 8, "ok", "8")], w=280, top=16, title="wins, out of 16"), "it likes whatever it has read last"),
        step("Ready-made statistics", "Ready-made statistics",
             """And at the end, there is the old question: progress, or luck? By hand, we tossed ten thousand coins. A library does it with one line, and exactly. One hundred and fifty-three to ninety-six is luck in less than one of a thousand cases. So that is real progress. Twelve to eight also sounds like a win. But it would be luck in every second case! So if somebody shows you such a result, and wants to celebrate, ask for more questions. A good examiner is of no use if you then draw the wrong conclusions from its
             marks.""", bars([("153 to 96", .3, "ok", "0.04%"), ("12 to 8", 50.3, "bad", "50.3%")], w=270, top=100, title="how often it would be luck"), "twelve to eight is no reason to celebrate"),
        step("An examiner with a good feeling", "What to remember",
             """To sum up. A language model can mark answers, but first, you have to examine the examiner. Mark a few dozen yourself, and compare, beyond pure chance. Give it the solution, so that it only has to compare. If it is to choose between two, show them both ways round. Look at its mistakes one by one. And at the end, ask whether it might have been luck. With such an exam in your pocket, you can improve your program every day without breaking anything. But every exam also costs calls. So it is time to save some of
             them.""", flow(("mark a few yourself", "cold"), ("give the solution", "hi"), ("swap the places", "ok"), box_w=155), "first examine the examiner"),
    ]
