"""The story of a team, its switch and its doubts."""

from course import bars, flow, step

TITLE = "Dropout and Normalisation with PyTorch"
SUBTITLE = "Two lines make a deep network learn at last. And one forgotten switch ruins everything."
ABOUT = """
In the library, sending players home and making everybody equally loud are one line each. The hard part is to use them properly.

Here you see how much they really bring, where they are indispensable, and what happens if the switch for the match is forgotten. At the end, a network even tells us when it is not sure.
"""
WORDS = [("`nn.Dropout`", "sends neurons home while learning"), ("`nn.BatchNorm1d`", "equally loud within a handful"), ("`nn.LayerNorm`", "equally loud within one example"), ("`eval()`", "the switch to the match"), ("Monte Carlo dropout", "ask many times with changing players, and see whether they agree"), ("gradient clipping", "a step may never be larger than a fixed limit")]
CODE = ["reader", "learn", "right", "doubts"]
CASES = [("Time for a handful of b, width w", "O(b · w²)", "O(b · w²)", "O(b · w²)"), ("Extra weights", "dropout: none", "a norm: 2 · w for each layer", "the same"), ("Asking for doubts, k times", "O(k) answers", "O(k) answers", "O(k) answers")]
MISTAKES = [("`eval()` is forgotten", "The answers depend on chance and on the neighbours in the handful"), ("After the exam, `train()` is forgotten", "Then dropout does nothing for the rest of the training"), ("Trusting a difference of half a percent", "Repeat it with several starting values first")]
USE = ["A norm in every network with more than a few layers"]
AVOID = ["Expecting miracles in small networks: here, all four teams are nearly the same"]
EXERCISES = [("Where does the norm belong: before or after the bend?", "Mostly before it. Both ways work."), ("Why does the network become so bad if two digits at a time are read in training mode?", "The norm then takes the average of only two digits, and some players stay at home as well."), ("The favourite gets 56% of the votes. Would you trust the answer?", "No. Better hand it to a human being.")]
SOURCES = ["Gal and Ghahramani, *Dropout as a Bayesian Approximation*, 2016, for the doubts.", "The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0."]
HERO = 1


def steps():
    return [
        step("Four teams", "Four teams",
             """Three hundred digits to learn from, and eighty-five thousand weights. That smells of learning by heart! So we let four teams compete. One has no tricks at all. In another, some players stay at home. In the next, everybody is equally loud, and the last one does both. The result is sobering: with new digits, all of them are between ninety-four and ninety-five percent. That is hardly a difference. With small networks and simple pictures, these tricks bring little. It is important to say this honestly, because you often read
             otherwise.""", bars([("no tricks", 94.2, None, "94.2%"), ("some at home", 94.3, None, "94.3%"), ("equally loud", 95.1, "ok", "95.1%"), ("both", 94.5, None, "94.5%")], w=300, top=100, title="new digits read correctly"), "in a small network, hardly any difference"),
        step("A deep team", "Where they are indispensable",
             """Now we build a team with ten layers. Without any trick, it is a disaster. It reads nine percent correctly, so it is only guessing. The signal gets lost on the long way. With one additional line for each layer, which makes everybody equally loud, it reads ninety-one percent. It is the same network, with the same data and the same steps. The other form, which works within each example, gets to seventy-three in the same time. So for deep networks, this is not a little extra. Without it, nothing works at
             all.""", bars([("ten layers, plain", 9, "bad", "9%"), ("within each example", 73, "hi", "73%"), ("within the handful", 91, "ok", "91%")], w=290, top=100, title="new digits read correctly"), "one line for each layer changes everything"),
        step("The forgotten switch", "The forgotten switch",
             """And now the most common mistake of all. The training is over, the network is good, and somebody puts it to use. But they forget to flip the switch to the match. So some players still stay at home. And the volume is set by the average of whatever happens to come in at the same time. If two digits come together, the average of these two is taken, and that is nonsense. In place of ninety-four percent, it reads only forty! There is no error message. If a good network is suddenly bad, look at this switch
             first.""", bars([("switched to the match", 94, "ok", "94%"), ("still in training", 40, "bad", "40%")], w=290, top=100), "the same network, only the switch is different"),
        step("Ask the team for its doubts", "A switch used on purpose",
             """Sometimes, we leave the players' switch on training on purpose. We ask the same question two hundred times, and each time, different players stay at home. With a clear digit, they all agree. Whoever is playing, the answer is the same every time. Then we show it pure noise, just random points. A normal network would still name a digit, as if nothing were wrong. But now the teams begin to quarrel. The favourite only gets fifty-six percent of the votes. So we notice that it does not know. That is worth a great deal, for example in a
             hospital.""", bars([("a clear digit", 100, "ok", "100%"), ("pure noise", 56, "bad", "56%")], w=290, top=100, title="votes for the favourite"), "if the teams quarrel, better ask a human being"),
        step("A deep team", "Which one when?",
             """Which one should you take? A short rule of thumb. For pictures and large handfuls, make everybody equally loud within the handful. For language, or if only a few examples come at once, do it within each example. Send players home if there are many weights and few examples, and then be patient, because it takes more rounds. And one more thing helps in all deep networks: a limit for the size of a step. If the blame is suddenly huge, it is simply cut back. That is like a safety belt.""",
             dict(type="grid", rows=[["pictures", "within the handful"], ["language", "within each example"], ["few examples", "some at home"]], cell_w=175, marks={"0,1": "ok", "1,1": "ok", "2,1": "ok"}), "a short rule of thumb"),
        step("The forgotten switch", "What to remember",
             """To sum up. In a small network, these tricks change little. In a deep one, nothing works without a norm. Both know training and match, and the switch must be flipped by you. If you forget it, the network quietly gets bad. If you leave the players' switch on training on purpose, and ask many times, the network tells you how sure it is. And always test with several starting values before you believe in half a percent. Half of what looks like progress is only
             luck.""", flow(("learn", "cold"), ("flip the switch", "hi"), ("play the match", "ok"), box_w=160), "never forget the switch"),
    ]
