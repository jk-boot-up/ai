"""The story of a tiny model that has read four hundred stories."""

from course import bars, flow, step

TITLE = "Decoder Model"
SUBTITLE = "Always guess the next word, write it down, and guess again. From this alone, short stories appear."
ABOUT = """
This is the moment to which the whole course has been leading. We build a language model, completely by hand, without any library for learning.

It is tiny, and its stories are short. But it works in the same way as the large ones: it does nothing but guess the next word.
"""
WORDS = [("language model", "says how likely each next word is"), ("decoder", "only looks back, and writes word by word"), ("autoregressive", "what has been written is read again, to write the next word"), ("cross-entropy", "the surprise at the true next word"), ("Adam", "learning in which each weight has its own step size")]
CODE = ["tale", "Writer", "Writer.slopes", "learn", "write", "makes_sense"]
CASES = [("Time for a training step, n words, f floors", "O(f · (n² · d + n · d²))", "the same", "the same"), ("Time to write n words", "O(n) readings, each of the whole text", "the same", "the same"), ("Space", "O(weights)", "O(weights + n² · f)", "the same")]
MISTAKES = [("Looking ahead in training", "Then the surprise is zero, and it still cannot write anything"), ("Moving the answers by one place too few", "Then it only learns to repeat the last word"), ("Believing everything that it writes", "It writes what is likely, and not what is true")]
USE = ["To understand how language models work"]
AVOID = ["Real texts: for these, take the library and a much larger model"]
EXERCISES = [("There are 47 words, and all are equally likely. How large is the surprise?", "ln(47) = 3.85."), ("Why does the surprise not go down to zero?", "Nobody can know which colour or which helper comes next."), ("Why does the model know the toy at the end of the story?", "It looks back to the place where the toy was mentioned.")]
SOURCES = ["Radford and others, *Improving Language Understanding by Generative Pre-Training*, 2018; Eldan and Li, *TinyStories*, 2023, for the idea of simple stories."]
HERO = 3


def steps():
    return [
        step("A book of short stories", "A book of short stories",
             """Ben had a red drum. One day Ben lost the drum. A neighbour found it near the lake. Ben took the drum home and was happy. Four hundred such stories are in our book. The child, the colour, the toy, the helper and the place change every time. It sounds childishly simple. But something is hidden in it. Whoever wants to write such a story has to remember who it is about, and what was lost. If it began with a drum, then no ball can be found at the end. Can a machine learn that only by
             reading?""", dict(type="grid", rows=[["ben", "red", "drum"], ["mia", "blue", "kite"], ["tom", "tiny", "boat"]], col_labels=["who", "colour", "what"], cell_w=110, marks={"0,0": "hi", "0,2": "ok"}), "remember who it was, and what was lost"),
        step("Before the training", "At first, only babble",
             """We take two of our bricks, and put them on top of each other. Words and places go in at the bottom. At the top, there are points for each of the forty-seven words: how well would you fit next? That makes about thirty thousand weights, and at the beginning they are all pure chance. We let it write anyway. Mia bed tiny one doll Ida home. That is not a story. That is word soup! But remember this moment. The same machine, with the same plan, will write something sensible in a few seconds. Only the numbers inside will
             change.""", flow(("words and places", "cold"), ("brick", "hi"), ("brick", "hi"), ("points for each word", "ok"), box_w=130), "the plan is right, but the numbers are not"),
        step("Always guess the next word", "Always guess the next word",
             """How does it learn? With the simplest exercise in the world. We cover up the rest of a story, and ask: what comes next? If it is surprised by the true word, all the weights are moved a little, so that it is less surprised next time. At the beginning, the surprise is four. After fifty steps, less than a half. After a hundred, a quarter, and then it hardly gets any better. Why not down to zero? Because nobody can know who will find the toy. The rest of the surprise is the freedom of the
             storyteller.""", dict(type="chart", x=(0, 310), y=(0, 4.3), xlabel="steps", ylabel="surprise", xticks=[(1, "1"), (100, "100"), (300, "300")], yticks=[(0, "0"), (4, "4")], lines=[([(1, 4.02), (50, .44), (100, .24), (200, .24), (300, .24)], "ok")]), "some surprise always remains"),
        step("It writes", "It writes!",
             """And now the great moment. We give it a single word: Mia. It guesses the next one, writes it down, reads everything again, and guesses the next. Mia had a red ball. One day Mia lost the ball. A neighbour found it under the bed. Mia took the ball home and was happy. It is a complete little story, with a beginning and an end! Nothing else happens in a large language model, either. It never plans the whole answer. It always asks only one question: which word fits best
             next?""", flow(("read everything", "cold"), ("guess a word", "hi"), ("write it down", "ok"), back="and again from the start", box_w=150), "word by word, a story appears"),
        step("Does it make sense", "Did it only learn by heart?",
             """Perhaps it simply repeats stories from the book? We check that. We let it write a hundred of them. Ninety-three make sense from beginning to end: the child stays the same, and so does the toy. And eighty-eight of the hundred were not in the book. So it has made up new ones! It has not learned the stories by heart, but how such a story goes. And the other seven? There, it has mixed something up, and a ball suddenly becomes a car. It does not notice that itself. To the model, everything is only more or less
             likely.""", dict(type="group", items=[bars([("make sense", 93, "ok", "93"), ("do not", 7, "bad", "7")], w=150, top=100, title="of 100"), bars([("new", 88, "ok", "88"), ("from the book", 12, None, "12")], w=150, top=100, title="of 100")]), "it makes up stories of its own"),
        step("How sure is it", "How sure is it?",
             """We look into its head. Tom had a. What comes now? It gives blue, green and red a little more than twenty percent each. It is not sure, and it cannot be. Then we go on: Tom had a blue boat. One day Tom lost the. And now it says boat, with ninety-nine percent! It has looked back, found the boat, and knows that it must be mentioned again. That is exactly what looking at other words is for. Where there is freedom, it leaves things open. Where something is certain, it is
             certain.""", dict(type="group", items=[bars([("blue", 23, "hi", "23%"), ("green", 22, "hi", "22%"), ("red", 22, "hi", "22%")], w=140, top=100, title="tom had a ..."), bars([("boat", 99, "ok", "99%"), ("ball", 0, "dim", "0%"), ("kite", 0, "dim", "0%")], w=140, top=100, title="tom lost the ...")]), "it looks back, and finds the boat"),
        step("Always guess the next word", "What to remember",
             """To sum up. A language model does only one thing: it guesses the next word. You train it by showing it texts, and asking again and again what comes next. Whoever wants to guess well has to remember who it is about, and how such a story goes. When it writes, it reads its own words again and again, and adds one each time. It writes what is likely, and not what is true. You have just built a real language model by hand. Now we let the library help us, and the stories become
             longer.""", flow(("read", "cold"), ("guess the next word", "hi"), ("write it down", "ok"), back="until the end", box_w=155), "always only the next word"),
    ]
