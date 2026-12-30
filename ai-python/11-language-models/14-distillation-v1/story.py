"""The story of a pupil who has never seen a three."""

from course import bars, flow, step

TITLE = "Distillation"
SUBTITLE = "A good teacher does not only say, this is an eight. They say, it is an eight, but it looks almost like a four."
ABOUT = """
A large network is good, but slow and heavy. A small one is quick, but it learns less well. Can the large one teach the small one something?

It can, and in a surprising way. The pupil does not learn from right answers, but from the doubts of the teacher. There is so much in these that the pupil even recognises a digit that it has never seen. Here, you calculate that by hand.
"""
WORDS = [("distillation", "a small network learns from a large one"), ("soft labels", "the shares that the teacher gives to all the answers"), ("temperature", "warmth: makes small shares visible"), ("dark knowledge", "what is hidden in the small shares"), ("compression", "making a model smaller")]
CODE = ["Net", "softmax", "slopes", "learn", "hard", "right"]
CASES = [("Time for one answer, w weights", "O(w of the pupil)", "O(w of the pupil)", "O(w of the pupil)"), ("Time to learn, s steps", "O(s · (teacher + pupil))", "the same", "the same"), ("Quality of the pupil", "almost like the teacher", "a few percent worse", "far worse, if it is too small")]
MISTAKES = [("Taking the shares without any warmth", "A sure teacher says 100% and nothing else. Then the doubts are invisible."), ("A pupil that is much too small", "Even the best teacher cannot help then"), ("A bad teacher", "Its mistakes are learned as well")]
USE = ["If a model is to run on a telephone, or has to answer very quickly"]
AVOID = ["If the licence of the teacher does not allow it: many do forbid it"]
EXERCISES = [("The teacher gives 61% to 8 and 38% to 4. What does a plain answer say?", "Only: 8. The similarity to the 4 is lost."), ("The teacher has 19,210 weights, and the pupil 910. How many times smaller is that?", "About 21 times."), ("How can it recognise a 3 that it has never seen?", "With many other digits, the teacher said: this looks a little like a 3.")]
SOURCES = ["Hinton, Vinyals and Dean, *Distilling the Knowledge in a Neural Network*, 2015. The digits come with scikit-learn."]
HERO = 4


def steps():
    return [
        step("A big teacher", "A big teacher",
             """There are teachers who know everything, but whose lessons take for ever. Our large network is like that. It reads handwritten digits, and is right in ninety-nine percent of the cases. But it has nineteen thousand weights, and they all have to work for every single digit. For a watch or an old telephone, that would be too much. We would like to have a small network that is just as good. Can the teacher pass on its knowledge? It cannot simply hand over its weights, because they do not fit into the small
             head.""", dict(type="group", items=[bars([("teacher", 19210, "bad", "19,210"), ("pupil", 910, "ok", "910")], w=180, title="weights"), bars([("teacher", 99, "ok", "99.0%")], w=120, top=100, title="right")]), "it knows a lot, but it is heavy"),
        step("What the teacher really thinks", "What the teacher really thinks",
             """Let us ask the teacher about one single digit. In the textbook, it says: this is an eight. That is all. But the teacher says more. An eight, with sixty-one percent, but thirty-eight percent for a four. So this eight is written in such a way that it looks almost like a four. How much there is in this answer! It says which digits resemble each other. If we make the shares a little warmer, we also see the small ones: a bit of a one, a bit of a six. Such doubts are not a weakness. They are the most valuable thing that the teacher
             has.""", dict(type="group", items=[bars([("8", 100, "ok", "100%"), ("4", 0, "dim", "0%")], w=120, top=100, title="the textbook"), bars([("8", 61, "ok", "61%"), ("4", 38, "hi", "38%"), ("1", 1, "dim", "1%")], w=130, top=100, title="the teacher")]), "doubts say more than an answer"),
        step("A small pupil with few answers", "A small pupil",
             """The pupil has twenty-one times fewer weights. First, it learns alone, from sixty pictures with the right answers. It comes to eighty-four percent. Then it learns from the same sixty pictures, but this time, it gets the thoughts of the teacher. Eighty-eight percent. It is the same number of pictures, but there is more in each of them. And now the best thing about it. The teacher can say something about any picture, even if nobody knows the right answer. With one thousand three hundred pictures, the pupil reaches almost ninety-seven percent. That is nearly as good as the
             teacher.""", bars([("60 answers", 84.2, "bad", "84.2%"), ("60 thoughts", 87.9, "hi", "87.9%"), ("1,300 thoughts", 96.7, "ok", "96.7%"), ("the teacher", 99, "dim", "99.0%")], w=270, top=100, title="right"), "thoughts are worth more than answers"),
        step("How small can the pupil be", "How small may it be?",
             """How small can the pupil get? With two hundred and thirty-five weights, it is overtaxed, and only right in seventy-nine percent. With twice as many, it is ninety-four. With nine hundred, almost ninety-seven. And with one thousand eight hundred, nearly ninety-eight, although it is still ten times smaller than the teacher. So there is a limit. Below it, the best teacher is of no help, because the head is simply full. Above it, each further weight brings only a little. So you look for the place where it becomes flat, and take
             that.""", bars([("235 weights", 78.7, "bad", "78.7%"), ("460", 94.2, "hi", "94.2%"), ("910", 96.8, "ok", "96.8%"), ("1,810", 97.8, "ok", "97.8%")], w=280, top=100, title="right"), "below a certain size, no teacher helps"),
        step("Even if one digit is missing", "A digit that it has never seen",
             """And now an experiment that is hard to believe. We take all the threes out of the pictures. The pupil never gets to see a single one. If it learns from plain answers, it does not recognise any three in the exam, of course. Zero percent. But if it learns from the thoughts of the teacher, it recognises forty-four percent of them! How is that possible? With many an eight or a nine, the teacher had said, this looks a little like a three. From all these small remarks, the pupil has put together what a three must look
             like.""", bars([("with answers", 0, "bad", "0%"), ("with thoughts", 44, "ok", "44%")], w=290, top=100, title="threes recognised, without ever seeing one"), "put together from small remarks"),
        step("A small pupil with few answers", "What to remember",
             """To sum up. A large network can teach a small one, and the pupil becomes nearly as good, with only a fraction of the weights. It does not learn from right and wrong, but from how sure the teacher is about everything. In these doubts, there is much more knowledge than in a plain answer. And the teacher can comment on any number of new pictures. This is how many small language models came about, too, those that run on a telephone. How a small writer learns from a big one is what we will see
             next.""", flow(("a big teacher", "cold"), ("its doubts", "hi"), ("a small pupil", "ok"), box_w=150), "learn from the doubts"),
    ]
