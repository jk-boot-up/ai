"""The story of a new version that looks better, and of the question whether it really is."""

from course import bars, flow, step

TITLE = "Evaluation"
SUBTITLE = "One question says that the new version is wonderful. Twenty-four questions say that it is a little better, and in two places worse. Which one do you believe?"
ABOUT = """
With ordinary programs, a test is green or red. With language models, some answers are right and others are wrong, and each change moves both. So you cannot simply look whether it works. You have to count.

This project compares two versions of the handbook assistant with the same exam. It shows how easily a small exam deceives, and what happens when a model corrects the exam.
"""
WORDS = [("evaluation, or eval", "an exam for a program that contains a model"), ("test set", "questions with known answers"), ("regression", "something that worked before, and is wrong now"), ("bootstrap", "drawing small exams from a large one, to see how much is chance"), ("model as a judge", "a language model corrects the answers of another one")]
CODE = ["Exam.smallExams", "Exam.only", "Assistant.fresh"]
CASES = [("One exam with q questions and two versions", "2 q calls to the model", "2 q calls", "2 q calls, and as many again for a judge"), ("Drawing t small exams of size s", "O(t s), and no call at all", "O(t s)", "O(t s)"), ("What the result is worth", "clear, with a large lead or many questions", "a tendency", "pure chance, with three questions")]
NOTE = "The simple rival is to try it a few times, and to have a good feeling. Everybody does that. It is fine to find ideas, and useless to decide."
MISTAKES = [("Trying the one question that you have just repaired", "Of course it is right now. Look at all the others"), ("Only reporting the total", "Two more in total can mean four better and two worse. Read those two"), ("Trusting a model as the teacher without checking the teacher", "Compare it with your own marks first"), ("Never asking what should get a no", "Without such questions, an assistant that invents everything looks perfect")]
USE = ["Before each change of a prompt, a model or a search", "Automatically, before each new release"]
AVOID = ["Do not wait until you have a hundred questions. Ten today are better than a hundred next year"]
BEFORE = [("Optional: use the real models", "Everything runs with recorded answers. If you want to compare a version of your own, install Ollama from ollama.com, and fetch both models once. The downloads have 1.4 GB and 45 MB.", "ollama pull qwen3:1.7b\nollama pull all-minilm\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question or a version. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("Would you release the new version?", "It is a little better, but not safely so. Collect more questions, and look at the two that got worse. If those are important ones, wait."), ("Where do good questions for an exam come from?", "From real users, above all from those who were not satisfied. Each complaint is a new question."),
             ("The model as a teacher was far too strict. How could you still use one?", "With a larger model, a clearer task and some solved examples. And then compare it with your own marks again.")]
SOURCES = ["The handbook is invented, and the 24 questions belong to its pages. The answers come from Qwen3. All marks are given by a simple check in Java, which looks for the decisive word."]
HERO = 3


def steps():
    return [
        step("Trying it once", "It works now!",
             """The assistant with the staff handbook has a new version. The pages now stand next to the rules. How much may a hotel cost? The old version said: the handbook says nothing about that. The new one says: up to one hundred and twenty euros. Wonderful! A colleague is already ready to release it. We know this feeling, and it is dangerous. For the hotel is exactly the question that we had been repairing all the time. Of course it is right now. But what about all the others? Nobody has looked. So we do not celebrate yet, and write an exam.""",
             dict(type="grid", rows=[["nothing about that"], ["up to 120 euros"]], row_labels=["old", "new"], marks={"0,0": "bad", "1,0": "ok"}), "one question, and everybody is happy"),
        step("The same exam for both", "The same exam for both",
             """We collect twenty-four questions about the handbook. For each one, we write down which word must be in a right answer. Seven of them are tricks: about cats, about lunch, about a place to park. The only right answer to those is that nothing is written about it. Without such tricks, an assistant that cheerfully invents everything would look perfect. Now both versions take the same exam. The old one gets eighteen right, and the new one gets twenty. So it is better! But only by two, and not as miraculous as we had thought with the hotel.""",
             bars([("old", 18, "hi", "18 of 24"), ("new", 20, "ok", "20 of 24")], w=300, title="right answers"), "better, but only by two"),
        step("Better and worse", "Better, and worse",
             """Two more, that sounds like a small step forward. But look at the questions one by one. Four have become right: the hotel, the laptop, the bicycle, and the holidays that are left over. And two that were right before are now wrong! How many days of holiday are there in the first year? How early do I tell my team? If you only read the total, you never notice this. But a new colleague, who asks about the first year, notices it at once. So always read both lists. What has become better, and above all, what has become worse?""",
             dict(type="grid", rows=[["hotel", "laptop"], ["bicycle", "left-over days"], ["the first year", "telling the team"]], row_labels=["better", "better", "worse"], marks={"0,0": "ok", "0,1": "ok", "1,0": "ok", "1,1": "ok", "2,0": "bad", "2,1": "bad"}), "two more in total, and two were lost"),
        step("With fewer questions", "What if it was only luck?",
             """Is the new version really better, or were these questions just lucky? We can find that out, without asking the model again. We draw small exams at random from the big one, a thousand times. With only three questions, the new version looks better in just a third of the exams. Usually, both look equal. With twenty-four questions, it is ahead in seventy-five percent. But in twelve percent of the cases, the old one would still have won! So we may say: it is probably better. We may not say: it is certainly better. For that, we need more questions.""",
             bars([("3 questions", 34, "bad", "34 percent"), ("6 questions", 47, "hi", "47 percent"), ("12 questions", 59, "hi", "59 percent"), ("24 questions", 75, "ok", "75 percent")], w=270, title="the new one looks better"), "small exams mostly show chance"),
        step("A model as the teacher", "Who corrects the teacher?",
             """Correcting is boring. Why not let a language model do it? Many people do that. We give it the question, the answer, and the decisive word, and ask: right or wrong? Then we compare its marks with ours. It agrees with us eleven times of twenty-four. That is worse than tossing a coin! It was never too kind, but thirteen times it marked a right answer as wrong. With this teacher, we would have thrown away a good version. A larger model does this job much better. But the rule remains: before a model may mark others, it has to pass an exam itself.""",
             bars([("agrees with us", 11, "bad", "11 of 24"), ("too strict", 13, "bad", "13 of 24"), ("too kind", 0, "ok", "0 of 24")], w=270), "the teacher has to pass an exam first"),
        step("The same exam for both", "An exam that grows",
             """How do you begin? Not with a hundred questions. Take ten, today. Real questions from real people are the best ones. And then the exam grows by itself. Whenever somebody complains about a wrong answer, this question goes on the list. So the same mistake can never come back unnoticed. Mark with a simple check in Java wherever you can. Is the number in it? That is fast, costs nothing, and is never in a bad mood. And let the exam run before each release, like any other test. In a year, it is the most valuable thing in the whole project.""",
             flow(("a complaint", "bad"), ("a new question", "hi"), ("the exam grows", "ok"), back="before each release"), "every complaint makes the exam better"),
        step("The same exam for both", "What to remember",
             """To sum up. With language models, nothing is simply green or red. So give the old and the new version the same exam. Include questions that deserve a no. Read which ones have become better, and which ones have become worse, and not only the total. Ask yourself how much of it is luck, and collect more questions if the lead is small. Do not trust a teacher that you have not checked. And take each complaint into your exam. This is the difference between, I have a good feeling, and, I know it. And with that, this chapter ends.""",
             flow(("the same exam", "cold"), ("better and worse", "hi"), ("is it luck?", "bad"), ("decide", "ok")), "count it, do not feel it"),
    ]
