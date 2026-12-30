"""The story of a network that goes to school."""

from course import bars, flow, step
from training import digits

TITLE = "Training Loop"
SUBTITLE = "A network goes to school. After a few seconds, it can read handwritten digits, and knows when to stop."
ABOUT = """
All the parts are there: neurons, blame that walks back, and small steps. Now they are put together into a whole training, from the first random guess to the exam.

The loop is short, and it is the same for a tiny network as for the largest models in the world. Only the numbers are different.
"""
WORDS = [("epoch, or round", "every example was seen once"), ("batch, or handful", "the examples that share one step"), ("softmax", "turns marks into shares that add up to 1"), ("cross-entropy", "the surprise about the right answer"), ("validation set", "examples that are only watched, never learned"), ("early stopping", "stop when the watched examples no longer get better")]
CODE = ["Net", "shares", "handfuls", "train"]
CASES = [("Time for one round, n examples, w weights", "O(n · w)", "O(n · w)", "O(n · w)"), ("Time in all, r rounds", "stops early", "O(r · n · w)", "O(r · n · w)"), ("Space", "O(w)", "O(w + handful)", "O(w + handful)")]
MISTAKES = [("Using the exam to decide when to stop", "Then it is no exam any more. Keep a third pile for watching."), ("Not mixing the examples", "If all the zeros come first, the network forgets them while it sees the nines"), ("Keeping the last weights", "Keep the best ones. The last ones may already know too much by heart.")]
USE = ["Whenever a network is trained, small or huge"]
AVOID = ["Training for a fixed number of rounds without watching"]
EXERCISES = [("There are 1,197 digits in handfuls of 32. How many steps does one round have?", "38; the last handful has 13 digits."), ("Before school, the surprise is about 2.3. Why just that?", "With ten equally likely digits it is -ln(1/10) = 2.303."), ("Why is the blame at the end simply \"said minus true\"?", "The slopes of softmax and of cross-entropy cancel each other out.")]
SOURCES = ["The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0."]
HERO = 0


def picture(i):
    X = digits()[4]
    return dict(type="heat", rows=[[round(float(v), 2) for v in r] for r in X[i].reshape(8, 8)], cell=24, cell_h=24, top=1, text=False)


def steps():
    return [
        step("Three piles of digits", "The first day at school",
             """A small network comes to school. It should learn to read handwritten digits. Each one is a tiny picture of eight times eight points, and each point is lighter or darker. The teacher has made three piles. From the large pile, the network may learn. The second one is only for watching, to see whether it is making progress. The third is for the exam at the end, and it stays locked away until then. Nobody may look into it earlier, or the result would be
             worthless.""", dict(type="group", items=[picture(i) for i in range(4)]), "each digit has eight times eight points"),
        step("Before school", "It knows nothing",
             """Before school, all weights are random. We show it a six and ask what it is. It gives ten answers at once, one share for each digit, and together they make one hundred percent. But none of them gets more than eighteen. It does not have a clue! It is right in thirteen percent of all cases, and with pure guessing it would be ten. Its surprise about the truth is two point three. Remember this number: with ten possible answers, that is what somebody has who knows nothing at
             all.""", bars([("knows nothing", 13, "bad", "13%"), ("only guessing", 10, None, "10%")], w=300, top=100, title="read correctly"), "ten shares, and none is much larger than the others"),
        step("One handful", "One handful",
             """Now the lesson begins. The teacher takes a handful of thirty-two digits. First, forwards: the network says what it thinks. Then we look at how surprised it is by the right answers. Then back: the blame walks through all weights. And at the end, one small step. The surprise falls from two point three one to two point two six. That is tiny, but it is a start. These four things are the heart of every training: forwards, how wrong, back, and a small step. Nothing else ever happens, not even in the largest
             models.""", flow(("forwards", "cold"), ("how wrong?", "bad"), ("back", "hi"), ("a small step", "ok"), back="the next handful", box_w=135), "four things, over and over again"),
        step("Round after round", "Round after round",
             """When all handfuls have been used, one round is over. The digits are mixed like cards, and it goes on. After the first round, the surprise is at one point seven, and after five, at zero point four. After twenty, it is close to zero point one. At the beginning, everything goes fast, and later more and more slowly, just as when you learn a language. After each round, we also look at the digits that are only watched. There, too, the surprise gets smaller. So the network is not only learning by heart, it really
             understands.""", dict(type="chart", x=(0, 80), y=(0, 1.8), xlabel="round", ylabel="surprise", lines=[([(1, 1.724), (5, .426), (20, .125), (78, .039)], "cold", "known"), ([(1, 1.706), (5, .4), (20, .15), (78, .094)], "ok", "watched")]), "fast at first, then more and more slowly"),
        step("Round after round", "When is school over?",
             """When should we stop? If you go on for ever, the network starts to learn its digits by heart, and gets worse with new ones. So we keep an eye on the watched pile. If nothing has improved there for ten rounds, it is over. Here, that was after seventy-eight rounds. And we do not take the last weights, but the best, which were from round sixty-eight. It is like taking photos: you take many, and keep the most beautiful one. This saves time, and at the same time it protects against learning by
             heart.""", flow(("a round", "cold"), ("better than ever?", "hi"), ("keep these weights", "ok"), back="no luck for ten rounds: stop", box_w=170), "keep the best, not the last"),
        step("The exam", "The exam",
             """Now we open the third pile. Three hundred digits that it has never seen. It reads almost ninety-nine percent of them correctly! There are only a few mistakes. A four was read as a seven, but with only sixty-one percent, so it was in doubt. A one was read as an eight, and there it was quite sure, and still wrong. And how much does practice matter? With fifty digits to learn from, it gets eighty-three percent. With two hundred, ninety-three. More examples are often better than a cleverer
             network.""", bars([("50 digits", 83, "bad", "83%"), ("200 digits", 93, "hi", "93%"), ("1,197 digits", 99, "ok", "99%")], w=300, top=100, title="read correctly in the exam"), "the more examples, the better it reads"),
        step("One handful", "What to remember",
             """To sum up. A training is a loop. Take a handful, go forwards, look at how wrong it is, walk back with the blame, and take a small step. When all of them have been seen, mix them and begin again. After each round, look at examples that are only watched. Keep the best weights, and stop when nothing gets better any more. Only then comes the exam, exactly once. With this loop, you can train everything: a reader of digits, a translator, and a model that talks to
             you.""", flow(("forwards", "cold"), ("how wrong?", "bad"), ("back", "hi"), ("a small step", "ok"), back="again and again", box_w=135), "the same loop for small and large networks"),
    ]
