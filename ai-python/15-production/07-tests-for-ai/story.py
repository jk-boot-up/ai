"""The story of a gate for new versions."""

from course import bars, flow, step

TITLE = "A Change That May Not Make Things Worse"
SUBTITLE = "Somebody shortens the instructions for a model. It looks harmless. Who notices that something is broken now?"
ABOUT = """
A program does what it says. A model does what it makes of your instructions, and a single different sentence can change everything. So there has to be a gate through which every new version must pass.

A real model sorts the letters of a shop. Twelve letters with the right answers are its exam, and four of them must never go wrong. You watch three changes at the gate. Two of them are sent back, and one of these was even better on average.
"""
WORDS = [("regression", "something that used to work, and no longer does"), ("golden set", "examples whose right answer is known"), ("gate", "a check that every new version has to pass before it is used"), ("critical case", "an example that must never go wrong, however good the average is"), ("held-out examples", "examples that nobody looked at while improving")]
CODE = ["read", "exam", "gate", "moved", "Report"]
CASES = [("Questions for one exam with n letters", "O(n)", "O(n)", "O(n)"), ("Time to compare two versions", "O(n)", "O(n)", "O(n)"), ("Letters needed to be sure of a small difference", "a dozen", "a hundred", "several thousand")]
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Only looking at the average", "Eight are better than seven, but one that must never go wrong was broken"), ("Improving and testing with the same letters", "After a while, you only learn the exam by heart. Keep some that nobody has looked at."), ("Trying it once, and being satisfied", "What works with one letter can break three others")]
USE = ["Before every change of the instructions, of the model, or of its settings"]
AVOID = ["As a substitute for people who read real letters now and then. The gate only knows what is in the exam."]
EXERCISES = [("The careful version gets 8 of 12, and the old one 7. Why is it not let in?", "It gets one of the four letters wrong that must never go wrong."), ("Which mistake is worse: cancelling an order by accident, or not recognising a complaint?", "The first one. So the letter with do not cancel is one of the four."), ("What do you do with a mistake that a customer reports?", "Put it into the exam, together with the right answer. Then it can never come back unnoticed.")]
SOURCES = ["Ribeiro and others, *Beyond Accuracy: Behavioral Testing of NLP Models with CheckList*, 2020."]
HERO = 3


def steps():
    return [
        step("A prompt is a program", "A prompt is a program",
             """A shop gets many letters. A model reads them, and says two things about each: which order is it about, and what does the customer want? Its instructions are only three sentences long. The lamp from my order does not suit me, I would like to send it back. The model says: return, and gives the right number. Good. These three sentences do not look like a program, but they are one. If somebody changes them, the shop behaves differently the next morning. With a normal program, nobody would dare to do that without a test. With a few sentences, people do it all the
             time.""", flow(("a letter", "cold"), ("three sentences", "hi"), ("number, and wish", "ok"), box_w=145), "a few sentences decide what the shop does"),
        step("Twelve letters with the right answer", "Twelve letters with an answer",
             """So we need an exam. Twelve letters, and for each of them, the right answer, written down by a person. There are easy ones, and nasty ones. Do not cancel my order, I still want it. In there, you find the word cancel, and it means the opposite. Or: I am forty-five years old, and looking for a job. That is not an order number. Four of the letters are special. They must never go wrong, because a mistake would be really expensive there. The old version takes the exam, and gets seven of twelve. That is not brilliant. But now we know where we
             stand.""", bars([("old version", 7, "hi", "7 of 12")], w=270, top=12, title="right"), "seven of twelve, and now we know it"),
        step("A harmless change", "A harmless change",
             """Somebody in the team wants to save money. The instructions are read with every letter, so why not make them shorter? Order and wish, question mark. The model will understand what we mean. And indeed, much less has to be read. He tries it with one letter, and it works. But at the gate, all twelve are asked. Now only six are right. And among the wrong ones, there is the man who is looking for a job. The gate says: stop. It also says why, and that is important. Without it, the shop would have sent him who knows
             what.""", bars([("old version", 7, "hi", "7"), ("shortened", 6, "bad", "6")], w=270, top=12, title="right, out of twelve"), "it worked with one letter, but not with twelve"),
        step("A careful change", "A careful change",
             """Next, somebody takes more trouble. For every wish, the instructions now explain exactly what is meant. The exam says eight of twelve. That is one more than before! So let it in? The gate says: stop. Look more closely. Two letters are better, and one has become worse. And it is one of the four: do not cancel my order. The model now thinks that the customer wants to send it back. On average, this version is better. But for this one customer, it is a disaster. An average hides such things. A surgeon who is good on average is not enough for
             you, either.""", bars([("better", 2, "ok", "2 letters"), ("worse", 1, "bad", "1 letter")], w=260, top=3, title="compared with the old version"), "better on average, and still not good enough"),
        step("With examples", "With examples",
             """The third attempt. This time, the instructions contain a few examples. Not the letters from the exam, but similar ones, each with its answer. Do not cancel, I am only asking when it will be here. That means: where is it. And look at that. Twelve of twelve are right. Five have become better, and none is worse. The gate opens. This version has to read more than three times as much as the old one, so it costs a little more. But now you can decide that with your eyes open, because you know what you get for
             it.""", bars([("old", 7, "hi", "7"), ("shortened", 6, "bad", "6"), ("careful", 8, "bad", "8"), ("with examples", 12, "ok", "12")], w=250, top=12, title="right, out of twelve"), "the gate opens"),
        step("Letters that nobody has seen", "Letters nobody has seen",
             """Twelve of twelve sounds almost too good. Perhaps the examples just happen to fit this exam? There is only one way to find out. We take six new letters that nobody had looked at while improving. Please do not send my order any more, we are moving abroad. That is a cancellation, although the word does not occur. The old version gets three of the six. The new one gets all of them. So it has really understood something, and not just learned the exam by heart. From now on, these six belong to the exam, and it grows a little with every
             surprise.""", bars([("old version", 3, "bad", "3 of 6"), ("with examples", 6, "ok", "6 of 6")], w=260, top=6, title="new letters"), "not learned by heart, but understood"),
        step("A careful change", "What to remember",
             """To sum up. A few sentences to a model are a program, and they need tests. Collect letters with the right answers, and mark those that must never go wrong. Let every new version pass through the same gate, and look at what has become better and what has become worse, and not only at the sum. Check with letters that nobody has seen before. And every mistake that is found goes into the exam. All of this runs on one small computer. But where do the large models come from, and what if one computer is not enough for their
             training?""", flow(("an exam", "cold"), ("a gate", "hi"), ("new letters", "ok"), box_w=135), "better in all, and never worse where it hurts"),
    ]
