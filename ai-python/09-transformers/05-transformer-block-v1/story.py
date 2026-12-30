"""The story of a brick from which towers are built."""

from course import bars, flow, step

TITLE = "Transformer Block"
SUBTITLE = "Look around, think it over, tidy up, and never throw the old away. One brick, stacked again and again."
ABOUT = """
All large language models are towers built from the same brick. If you understand one of them, you understand them all.

There are only four parts in it: looking, thinking, tidying up and a shortcut. Here, all of them are calculated by hand, also on the way back, and compared with a library.
"""
WORDS = [("block", "the brick: one round of looking and thinking"), ("feed-forward network", "the thinking: each word for itself"), ("layer norm", "tidying up: all numbers get a common size"), ("residual connection", "the shortcut: the old stays, and something is added"), ("pre-norm", "tidy up before each part, and not after it")]
CODE = ["norm", "Block", "Block.look", "Block.forward", "Block.backward", "climb"]
CASES = [("Time for n words, d numbers", "O(n² · d + n · d²)", "O(n² · d + n · d²)", "O(n² · d + n · d²)"), ("Space", "O(n · d)", "O(n² + n · d)", "O(n² + n · d)"), ("Weights", "about 12 · d²", "about 12 · d²", "about 12 · d²")]
MISTAKES = [("Tidying on the shortcut", "Then the old does not go through unchanged. Tidy only what goes into the parts."), ("Leaving out the shortcut in a high tower", "Hardly any message arrives at the bottom, and nothing is learned"), ("Letting the words talk to each other while thinking", "That is the task of looking. Each word thinks for itself.")]
USE = ["As the building block for text, pictures, sound and everything else that can be cut into pieces"]
AVOID = ["Very small tasks with fixed columns. There, trees are better."]
EXERCISES = [("A word has the numbers 100, 300, 200 and 400. What is their average?", "250. After tidying up, it is 0."), ("Which part has more weights: looking or thinking?", "Thinking, about twice as many."), ("Why can one stack as many bricks as one likes?", "What comes out has the same shape as what goes in.")]
SOURCES = ["Vaswani and others, *Attention Is All You Need*, 2017; Ba, Kiros and Hinton, *Layer Normalization*, 2016; He and others, *Deep Residual Learning for Image Recognition*, 2016."]
HERO = 1


def steps():
    return [
        step("One brick", "One brick",
             """If you want to build a house, you do not need a thousand different parts. You need one good brick, many times. That is how language models are built. Today, we put this brick together. Six words go in, each with thirty-two numbers. Six words come out, again with thirty-two numbers each. From the outside, it looks as if nothing had happened. But every word now knows more than before. And because the same shape comes out as went in, you can put the next brick straight on top of
             it.""", flow(("6 words in", "cold"), ("the brick", "hi"), ("6 words out, a bit wiser", "ok"), box_w=160), "the same shape goes in and comes out"),
        step("Look around, then think it over", "First look around",
             """There are two main parts in the brick. The first one you know well by now: the words look at each other. It is the only place where they can talk. After that comes the second part. Now each word thinks for itself about what it has just heard. For that, there is a small network of its own, the same one for every word. It is like a meeting. First, everybody listens to the others. Then they all go back to their desks, and work it out in peace. The thinking has twice as many weights as the
             looking.""", flow(("look around, together", "hi"), ("think it over, alone", "ok"), box_w=185), "a meeting, and then quiet work"),
        step("Tidy up", "Tidy up",
             """After so many calculations, the numbers can get out of hand. Some words have huge ones, and others tiny ones. So we tidy up before each part. We take the numbers of one word, for example one hundred, three hundred, two hundred and four hundred. We subtract the average, and divide by how far they are apart. Then they are small numbers around zero. What was large before is still the largest. Only the volume has been turned down. It is like a good sound engineer, who makes sure that nobody is too loud or too
             quiet.""", dict(type="grid", rows=[["100", "300", "200", "400"], ["-1.34", "0.45", "-0.45", "1.34"]], row_labels=["before", "tidied up"], cell_w=80, marks={"0,3": "bad", "1,3": "ok"}), "the same order, but a normal volume"),
        step("Only add something", "Never throw the old away",
             """The last part is the simplest and perhaps the most important. What a part has found out does not replace the word. It is added to it. So a word goes straight through the brick on a shortcut, and only picks something up on the way. Afterwards, it is still sixty-five percent like before. Without this shortcut, only two percent are left. The word has practically been forgotten. You could compare it with a document that goes through an office. Everybody writes a note on it, but nobody tears it
             up.""", dict(type="group", items=[bars([("with", 65, "ok", "65%"), ("without", 2, "bad", "2%")], w=230, top=100, title="how much is left of the word")]), "everybody adds a note"),
        step("A tower of bricks", "A tower of bricks",
             """Now we put twelve of them on top of each other. With all its parts, the numbers stay in a healthy range up to the top. Then we send a message back down, as in training: do this better next time. It arrives at the bottom loud and clear. Without the shortcuts, less than a fifth of it arrives. And without tidying up, it goes the other way. The numbers grow and grow, and the message arrives more than two thousand times too loud. In both cases, the tower can hardly learn. It needs all of its
             parts.""", dict(type="grid", rows=[["3.7", "good"], ["0.19", "too quiet"], ["2,600", "far too loud"]], row_labels=["complete", "no shortcuts", "no tidying"], col_labels=["what arrives", ""], cell_w=125, marks={"0,0": "ok", "0,1": "ok", "1,0": "bad", "1,1": "bad", "2,0": "bad", "2,1": "bad"}), "the message has to arrive at the bottom"),
        step("One brick", "What to remember",
             """To sum up. The brick has two main parts. First, the words look at each other. Then each one thinks for itself. Before both of them, we tidy up, so that no number gets too large or too small. And everything is only added, so the old is never lost. What comes out has the same shape as what went in. Therefore, you can stack as many of them as you like. The largest models in the world are nothing but a tower of these bricks. In the next project, we take the parts out one by
             one.""", flow(("tidy, look, add", "hi"), ("tidy, think, add", "ok"), back="and the next brick on top", box_w=165), "two parts, and a shortcut around each"),
    ]
