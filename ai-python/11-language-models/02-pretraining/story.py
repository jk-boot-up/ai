"""The story of a model that has only ever read one book."""

from course import bars, flow, step

TITLE = "Pretraining"
SUBTITLE = "A model that knows nothing reads a real book, on this computer, from the first word on. What does it learn in half a minute?"
ABOUT = """
All large language models begin like this: with weights that are pure chance, and a very large pile of text.

Here, it happens on your own computer, with a real text: the manual that comes with every Python. It is a small book, and a small model. But you see everything that belongs to a real training.
"""
WORDS = [("pretraining", "the long first training with a lot of text"), ("epoch", "once through the whole book"), ("learning rate schedule", "the pace: slow, fast, and slow again"), ("checkpoint", "a saved state, so that one can go on after a power cut"), ("gradient accumulation", "several small handfuls count as one large one"), ("overfitting", "it learns the book by heart, and not the language")]
CODE = ["book", "pieces", "Model", "pace", "Training", "surprise", "write"]
CASES = [("Time, s steps with b pieces, w weights", "O(s · b · w)", "O(s · b · w)", "O(s · b · w)"), ("Space", "O(w + b)", "O(3 · w), because of the two memories of the optimiser", "O(3 · w + b · floors)"), ("Surprise at a new text", "falls steadily", "falls slowly at the end", "rises, if the book is too small")]
SIZE = "model"
BIGGER = "A large model needs thousands of graphics chips for weeks, and some 15 trillion pieces of text. A medium one with 100 million weights can be trained in a few days on a single good graphics chip."
MISTAKES = [("Looking only at the surprise in training", "It also falls if the book is learned by heart. Keep a part secret."), ("Starting at full pace", "The weights are still pure chance. Warm up first."), ("Never saving", "After ten days of training, a power cut is a disaster")]
USE = ["To understand it, and for special languages such as music or genes"]
AVOID = ["For an ordinary chat program: take a finished model, and train it further"]
EXERCISES = [("There are 1,000 pieces, and all are equally likely. How large is the surprise?", "ln(1,000) = 6.91."), ("The book has about 181,000 pieces for training, and the model reads 717,000. How often does it read the book?", "About four times."), ("Why is the surprise at the secret part larger?", "The model has read the other part several times, and knows some of it by heart.")]
SOURCES = ["Radford and others, *Language Models are Unsupervised Multitask Learners*, 2019; Loshchilov and Hutter, *Decoupled Weight Decay Regularization*, 2019. The text is the language reference of Python."]
HERO = 2


def steps():
    return [
        step("The only book", "The only book",
             """Somebody has never read a single word in their life. Now you give them one book. What will they know about language afterwards? We try it with a machine. The book is the manual that comes with every Python, almost eighty thousand words. It is not exactly a thriller, but it is a real text, written by people. We cut it into about two hundred thousand pieces. And we keep the last tenth secret. Later, we will test with it whether the model has understood something, or whether it has only learned the book by
             heart.""", flow(("nine tenths to read", "ok"), ("one tenth kept secret", "hi"), box_w=185), "one part is for the test"),
        step("A model that knows nothing", "A model that knows nothing",
             """The model has about half a million weights, and all of them are pure chance. We measure its surprise at the secret text: almost seven. That is exactly as much as if it were only guessing among a thousand pieces. We let it write something anyway. It produces scraps of words, without any sense, like somebody who falls asleep on their keyboard. No large language model began in any other way. On its first day, even the most famous one was just as stupid as this one. Everything it can do later comes from
             reading.""", dict(type="array", items=["ut", "wh", "de", "fin", "ary", "ne", "also", "hand"], marks={str(i): "bad" for i in range(8)}), "this is how every model begins"),
        step("It reads and reads", "It reads and reads",
             """Now it reads. It always gets sixty-four pieces in a row, and has to guess what comes next. After fifty steps, the surprise has fallen to about six. It has noticed that some words are frequent. After two hundred, it is four and a half. After seven hundred, three point three. And with the secret part? There, it is three point seven, a little worse. So it already knows some passages of its book by heart. As long as both fall, everything is fine. If the secret one rises again, it is time to
             stop.""", dict(type="chart", x=(0, 720), y=(3, 7.2), xlabel="steps", ylabel="surprise", xticks=[(50, "50"), (200, "200"), (700, "700")], yticks=[(4, "4"), (7, "7")], lines=[([(0, 6.96), (50, 6.15), (200, 4.56), (700, 3.32)], "hi", "in training"), ([(0, 6.96), (50, 5.8), (200, 4.53), (700, 3.74)], "ok", "secret part")]), "both fall: it really learns something"),
        step("How fast", "Warm up, run, slow down",
             """How large should each step be? Always the same is not a good idea. At the beginning, everything is chance, and large steps would do damage. So it warms up first, like a runner. Within fifty steps, the pace rises to its highest value. In the middle, it is still a good half of that. And at the end, it becomes very small, so that nothing gets broken any more. It is like parking a car. You drive quickly to the car park, and for the last few centimetres, you are very careful. Almost all large models are trained at such a
             pace.""", dict(type="chart", x=(0, 700), y=(0, 3.3), xlabel="steps", ylabel="pace", xticks=[(50, "50"), (350, "350"), (700, "700")], yticks=[(0, "0"), (3, "fast")], lines=[([(0, .06), (25, 1.5), (50, 3), (150, 2.85), (250, 2.4), (350, 1.75), (450, 1.05), (550, .5), (650, .2), (700, .15)], "hi")]), "slow, fast, and slow again"),
        step("It writes", "What does it write?",
             """And what does it write now? The function object. This stances of the module is known in the context. If the same instance. It is still nonsense, but what nonsense! Suddenly there are real words, sentences with a beginning and an end, brackets that are closed again. It sounds like a manual that somebody mumbles in their sleep. In half a minute, it has learned how this language sounds, but not yet what it means. For that, it would have to read much more. Between this mumbling and a clever answer lies nothing but reading, a great deal of
             reading.""", flow(("scraps of words", "bad"), ("half a minute", "hi"), ("mumbles like a manual", "ok"), box_w=170), "it knows the sound, but not yet the meaning"),
        step("After a power cut", "After a power cut",
             """Our training takes half a minute. That of a large model takes months. What if the power goes out on the way? Then everything would be lost! So you save regularly: the weights, but also how far you have got, how much momentum there was, and even the state of the dice. If you forget one of these, it goes on differently from before. We have tried it out. We go back to step two hundred, start again, and do it twice. The same result comes out both times, down to the last
             digit.""", flow(("read", "cold"), ("save", "ok"), ("power cut", "bad"), ("go on from there", "hi"), box_w=130), "save everything, even the dice"),
        step("What a large model needs", "What to remember",
             """To sum up. A model begins with pure chance, and learns by guessing the next piece again and again. A secret part of the text shows whether it understands, or only learns by heart. It starts slowly, runs, and slows down. And it saves regularly. Our model has read about seven hundred thousand pieces. A large one reads twenty million times as many, on thousands of chips, for weeks. That costs a fortune. So before you begin, you should know what is worth more: a bigger model, or more text? There is a rule for
             that.""", bars([("this one", .7, "ok", "0.7 million"), ("a large one", 100, "bad", "15,000,000 million")], w=230, title="pieces read"), "nothing but reading, only much more of it"),
    ]
