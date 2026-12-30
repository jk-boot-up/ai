"""The story of a football team that does not depend on one player."""

from course import bars, flow, step

TITLE = "Dropout and Normalisation"
SUBTITLE = "In every training, half of the players stay at home. And everybody must speak equally loudly."
ABOUT = """
Two small tricks have made deep networks practical. The first one sends random neurons home while learning, so that nobody relies on a single one. The second one makes all neurons equally loud, so that nobody is drowned out.

Both behave differently in training and in the match, and exactly this difference is the source of many mistakes.
"""
WORDS = [("dropout", "while learning, some neurons are switched off at random"), ("batch norm", "average 0 and spread 1 for each neuron, within a handful"), ("layer norm", "the same within each single example"), ("running average", "what was remembered while learning, for the time when there is no handful"), ("regularisation", "everything that makes learning by heart harder")]
CODE = ["Dropout", "BatchNorm", "layer_norm", "Net"]
CASES = [("Time for a handful of b, width w", "O(b · w)", "O(b · w)", "O(b · w)"), ("Extra space", "dropout: O(b · w) while learning", "batch norm: O(w)", "the same"), ("Rounds until it has learned", "with a norm: fewer", "with dropout: more", "without a norm in deep networks: never")]
MISTAKES = [("Forgetting the switch in the match", "Then players stay at home, and the answer is different each time"), ("Batch norm with a handful of one or two", "An average of two is worth nothing. Take layer norm."), ("Dropout and still learning only briefly", "It needs more rounds, because each time only a part is learning")]
USE = ["Dropout, if there are many weights and few examples", "A norm in every deep network"]
AVOID = ["Strong dropout in tiny networks: then there is nobody left to play"]
EXERCISES = [("Half stay at home. Why do the others count double?", "So that the sum stays the same on average, and the next layer notices nothing."), ("What does batch norm do with 100, 102 and 104?", "-1.2, 0 and 1.2: average 102, spread 1.63."), ("Why do language models use layer norm?", "Sentences have different lengths, and in use there is often only one of them.")]
SOURCES = ["Srivastava and others, *Dropout*, 2014; Ioffe and Szegedy, *Batch Normalization*, 2015; Ba, Kiros and Hinton, *Layer Normalization*, 2016."]
HERO = 0


def team(home):
    return dict(type="grid", rows=[["home" if i in home else "plays" for i in range(r, r + 4)] for r in (0, 4)], cell_w=84, marks={f"{i // 4},{i % 4}": "dim" if i in home else "ok" for i in range(8)})


def steps():
    return [
        step("Some stay at home", "The star player",
             """A football team has a star. Everybody passes the ball to him, and he scores. That works well, until he is ill one day. Then nobody knows what to do. A clever coach has an idea. In every training, she draws lots, and half of the players stay at home. It is a different half each time. So nobody can rely on the star, and everybody has to learn to score. In a network, it is the same. Sometimes many neurons lean on a single one that has learned something by heart. So we send some of them home at
             random.""", team({2, 4, 5, 7}), "in every training, others stay at home"),
        step("Some stay at home", "In the match, all of them play",
             """In the match, all of them play, of course. But careful! If twice as many are suddenly on the field, everything is twice as loud, and the next layer gets confused. So those who come to training have to count double. With eight neurons, four stay at home, and the other four say two in place of one. The sum is eight on average, just as in the match. So there are two modes, training and match, and a switch between them. Remember this switch, for it is often
             forgotten.""", dict(type="grid", rows=[["2", "2", "0", "2", "0", "0", "2", "0"], ["1", "1", "1", "1", "1", "1", "1", "1"]], row_labels=["training", "match"], cell_w=46), "those who are there count double"),
        step("A team that does not depend on one player", "Does it help?",
             """We let two networks predict whether a match is won. They have only three hundred old matches to learn from, but thousands of weights. Both know the old ones by heart, one hundred percent. With new matches, the first is right in seventy-seven percent, and the one that was trained with half a team in seventy-nine. That is only a little better. But look at the surprise: it falls from one point two five to zero point eight six. So the second one is less often sure and wrong at the same time. That is worth a
             lot.""", dict(type="group", items=[bars([("all play", 77, None, "77%"), ("half at home", 79, "ok", "79%")], w=170, top=100, title="new matches right"), bars([("all play", 1.25, "bad", "1.25"), ("half at home", .86, "ok", "0.86")], w=170, title="surprise")]), "a little better, and much less often sure and wrong"),
        step("Everybody equally loud", "Everybody equally loud",
             """Now to the other trick. In the team, one player shouts a hundred, a hundred and two, a hundred and four. Another whispers zero point zero one, zero point zero three, zero point zero two. Nobody hears the quiet one, although he may have something important to say. So we give both of them the same volume. For each neuron, we take the average of the handful away, and divide by the spread. Afterwards, both speak between about minus one and plus one. Now you hear both, and you can compare
             them.""", dict(type="grid", rows=[["100", "102", "104"], ["0.01", "0.03", "0.02"], ["-1.2", "0", "1.2"], ["-1.1", "1.1", "0"]], row_labels=["loud, before", "quiet, before", "loud, after", "quiet, after"], cell_w=70, marks={f"{r},{c}": "ok" for r in (2, 3) for c in range(3)}), "the same volume for everybody"),
        step("A bad start is forgiven", "A bad start is forgiven",
             """What is that good for? Do you remember the whisper through the row of children? If the starting weights have the wrong size, the signal dies away. If every layer sets the volume anew, that cannot happen any more. With a good start, both networks are right in eighty-two percent. If the weights are far too small at the start, the plain one is at fifty-one percent, so it is only guessing. With equal volume, it is eighty-five. Not everything is healed, though: with weights that are far too large, it does not
             help here.""", dict(type="grid", rows=[["82%", "82%"], ["51%", "85%"], ["76%", "76%"]], row_labels=["good start", "far too small", "far too large"], col_labels=["plain", "equally loud"], cell_w=110, marks={"1,0": "bad", "1,1": "ok"}), "the volume is set anew in each layer"),
        step("Within each example", "If there is only one",
             """There is a catch. For the average, you need a handful. But in the match, perhaps only one single example comes. Then we use the averages that we have remembered during training. This is the switch again! There is also another way: take the average within the example itself, over all its neurons. Then you do not need anybody else, and training and match are the same. One, two, three, six becomes minus one point one, minus zero point five, zero and one point six. All large language models do it in this
             way.""", dict(type="group", vertical=True, items=[dict(type="array", items=[1, 2, 3, 6]), dict(type="array", items=[-1.1, -.5, 0, 1.6], marks={str(i): "ok" for i in range(4)})]), "one example is enough for itself"),
        step("Some stay at home", "What to remember",
             """To sum up. If neurons stay at home at random while learning, no one can rely on a single star, and the network learns less by heart. If all neurons are made equally loud, the signal does not die away, and even a bad start is often forgiven. Both of them know two modes, training and match, and you must not forget the switch between them. Only the form that takes the average within a single example does not need a switch. That is why you find it in all language
             models.""", flow(("some at home", "cold"), ("equally loud", "hi"), ("flip the switch", "ok"), box_w=155), "two small tricks for large networks"),
    ]
