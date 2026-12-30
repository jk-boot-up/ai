"""The story of a spy, and of a school that remembers nobody."""

from course import bars, flow, step

TITLE = "Learning Without Giving Anything Away"
SUBTITLE = "A network knows by heart what six hundred people have told it. A spy finds out who they are. How do you make it forget?"
ABOUT = """
With a count, a little noise was enough to protect Ben. But a network has thousands of weights, and all of them have seen the data. Can it give somebody away, too? A spy shows that it can.

A library helps. While the network is learning, it looks at each person separately, limits how hard anybody may pull, and adds noise. In the end, it even tells you how much could have leaked out. And there is a surprise: the network does not get worse that way, but better.
"""
WORDS = [("membership inference", "finding out whether somebody was among the training data"), ("DP-SGD", "learning with a limit for each person, and with noise"), ("clipping", "cutting off whoever pulls too hard"), ("epsilon", "how much can leak out at most: the smaller, the safer"), ("memorising", "knowing single examples by heart, instead of learning a rule")]
CODE = ["learn", "learn_privately", "spy", "surprise", "people"]
CASES = [("Time for one round with n people and w weights", "O(n · w)", "O(n · w)", "O(n · w), but several times slower than usual"), ("Space for a handful of b people", "O(w)", "O(b · w), each has their own pull", "O(b · w)"), ("What can leak out after r rounds", "less with more people", "grows with the root of r", "grows with r")]
NOTE = "The measure says what the very best spy could find out in the worst case. Our simple spy finds out much less. The protection has to hold against spies who are not born yet, too. For real data, also switch on the secure random numbers of the library (secure_mode): ours can be repeated, so that everybody sees the same result."
MISTAKES = [("Thinking that a model contains no data", "It may know single people by heart, and then somebody can ask it for them"), ("Turning the noise up to the maximum", "Then nobody finds anything out, and the network does not learn anything, either"), ("Looking around first, and then only protecting the last training", "Every attempt with the real data lets a little out. All of them have to be added up.")]
USE = ["If a model learns from illnesses, letters, or money matters, and is given to others afterwards"]
AVOID = ["If the data are public anyway, or if there are only a few dozen people. Then the noise drowns everything."]
EXERCISES = [("The spy is right in 52 of 100 cases. How good is that?", "Hardly better than a coin, which would be right in 50."), ("Why does the protected network read new digits better?", "It cannot learn the strange answers by heart, and so it learns the rule instead."), ("75 people or 600: with which is the protection better, with the same noise?", "With 600. The more people there are, the less a single one stands out.")]
SOURCES = ["Abadi and others, *Deep Learning with Differential Privacy*, 2016; Shokri and others, *Membership Inference Attacks Against Machine Learning Models*, 2017; Yousefpour and others, *Opacus*, 2021."]
HERO = 2


def steps():
    return [
        step("Learned by heart", "Learned by heart",
             """Six hundred people have each written a digit, and said which one it is. But about every tenth of them has told us something strange. They wrote a three, and said it was a seven. That is their secret, and nobody else would say so. The network learns until it knows everything. In the end, it repeats a hundred percent of what it was told, even the strange things. It cannot have worked those out, because they are wrong. So it has learned them by heart. With new digits, it is right in only eighty-two percent. It is like a pupil who has memorised the whole book, including the printing
             errors.""", bars([("what it was told", 100, "bad", "100%"), ("new digits", 82.4, "hi", "82.4%")], w=270, top=100, title="right"), "memorised, including the printing errors"),
        step("A spy", "A spy",
             """Now a spy comes along. He gets two people. One of them was in the school of the network, and the other one was not. Which is which? He asks the network about both, and watches how surprised it is. Whoever it has seen before surprises it less. It is like at a party. If you say a name, and somebody does not blink, then perhaps they know that person. The spy is right in sixty-eight of a hundred cases. With a coin, it would have been fifty. Suppose that this had not been a school, but a clinic. Then he would now know who has been a patient
             there.""", bars([("a coin", 50, "cold", "50%"), ("the spy", 68, "bad", "68%")], w=270, top=100, title="points to the right person"), "whoever does not blink knows somebody"),
        step("With the library", "Everybody may pull a little",
             """The library changes the learning in two ways. Normally, all people pull at the weights, and some pull very hard, especially the strange ones. Now, each person may only pull with a limited force. And then some noise is added, so that a single person is lost in the crowd. With medium noise, the spy is down to fifty-two percent. He is only guessing. And the new digits? Ninety-two percent, instead of eighty-two! That is a surprise. Because it can no longer memorise the strange answers, the network has to learn the rule. Forgetting can be
             healthy.""", flow(("limit each pull", "cold"), ("add noise", "hi"), ("take the step", "ok"), back="next handful", box_w=135), "nobody may pull too hard, and then there is noise"),
        step("With the library", "How much noise?",
             """How much noise should it be? The library also tells us how much could leak out at most, even to the cleverest spy in the world. The smaller this number, the better. With little noise, it is thirty-nine, and that is hardly a promise at all. With medium noise, it is eight. With strong noise, less than three, and the network still gets eighty-nine percent right. That is a good place. If we turn it up even further, the number falls below one. But then, only sixty-eight percent are right. So there is a price, and you have to decide where to stop, just like with salt in the
             soup.""", bars([("little noise", 92.0, "bad", "92.0%"), ("medium", 92.0, "hi", "92.0%"), ("strong", 89.4, "ok", "89.4%"), ("very strong", 67.8, "bad", "67.8%")], w=240, top=100, title="new digits right"), "like salt in the soup"),
        step("More people", "More people",
             """There is one thing that helps without costing anything: more people. We take the same noise, and the same number of steps. With seventy-five people, eighty-three can leak out, so there is practically no protection. With a hundred and fifty, it is thirty-nine. With six hundred, only eight. And at the same time, the digits are read better and better. Why is that? In a small room, you can hear every single voice. In a full stadium, nobody notices whether you are shouting along. So large companies with millions of people can protect them well, if they want to. A small practice finds it much
             harder.""", bars([("75 people", 82.7, "bad", "82.7"), ("150 people", 39.1, "hi", "39.1"), ("600 people", 8.2, "ok", "8.2")], w=260, title="can leak out"), "in a full stadium, nobody hears a single voice"),
        step("A spy", "What to remember",
             """To sum up. A network can know people by heart, and a spy can notice that. If you limit how hard each person may pull, and add some noise, everybody disappears in the crowd. A library does that for you, and tells you how much could leak out at most. A little noise may even make the network better, because it has to learn the rule. More people make the protection stronger. So a model can be fair, explained, and discreet. But that is of no use if it tells you things that are simply not true. How do you notice that a model is making something
             up?""", flow(("limit", "cold"), ("add noise", "hi"), ("lost in the crowd", "ok"), box_w=135), "learn the rule, and forget the people"),
    ]
