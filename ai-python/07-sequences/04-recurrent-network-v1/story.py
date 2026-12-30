"""The story of a reader and the little word not."""

from course import bars, flow, step

TITLE = "Recurrent Network"
SUBTITLE = "Read one word after another, and keep a memory. Then even the little word \"not\" is understood."
ABOUT = """
"The film was good, and not long." "The film was not good." The same words, and the opposite opinion. If you only count, you have no chance.

A recurrent network reads as you do: one word after another. After every word, it rewrites its memory. Here it is built by hand, and the blame walks back through time.
"""
WORDS = [("recurrent", "its own memory comes in again at the next word"), ("hidden state", "the memory: a list of numbers"), ("backpropagation through time", "the blame walks back word by word"), ("vanishing gradient", "the further back, the less blame arrives"), ("gradient clipping", "steps that are too large are cut back")]
CODE = ["Reader", "BagOfWords", "opinions"]
CASES = [("Time for n words, memory m", "O(n · m²)", "O(n · m²)", "O(n · m²)"), ("Space for reading", "O(m): only the memory", "O(m)", "O(m)"), ("Space for learning", "O(n · m)", "O(n · m)", "O(n · m): every memory is needed on the way back")]
MISTAKES = [("The memory of the last sentence is still there", "Begin every sentence with an empty one"), ("Steps that explode", "Cut them back to a fixed length"), ("Expecting it to remember for long", "After about twenty words, hardly anything is left")]
USE = ["Short sequences in which the order matters"]
AVOID = ["Long texts: the beginning is forgotten"]
EXERCISES = [("Why does counting get only half of the opinions right?", "\"Not\" and \"good\" occur in good and in bad opinions equally often."), ("Is there a different table of weights for each word position?", "No, the same one is used again and again. That is why any length works."), ("What is the memory before the first word?", "All zeros.")]
SOURCES = ["Elman, *Finding Structure in Time*, 1990; Bengio, Simard and Frasconi, 1994, for the memory that fades."]
HERO = 2


def steps():
    return [
        step("Opinions", "The little word not",
             """People write short opinions. The play was quite lovely. The song was not boring. The film was just sad, and not long. Who likes it, and who does not? You see it at once. But look closely: the word not turns everything round, if it stands before the opinion. In not long, it has nothing to do with it. A program that only counts words is lost here. It is right in forty-eight percent of the cases. It would be no worse if it tossed a
             coin.""", dict(type="grid", rows=[["the song was not boring", "likes it"], ["the film was sad and not long", "does not"]], cell_w=230, marks={"0,1": "ok", "1,1": "bad"}), "the same small word, with a different effect"),
        step("A memory that is written anew", "How do you read?",
             """How do you read a sentence yourself? Not all at once, but one word after another. And you keep in mind what has come so far. That is exactly what we build now. The network has a memory of sixteen numbers. At first, it is empty. Then the first word comes. From the word and the old memory, it makes a new one. Then the next word comes, and again: word plus old memory becomes new memory. It always uses the same weights. So it can read a sentence of any
             length.""", flow(("a word", "cold"), ("mix it with the memory", "hi"), ("new memory", "ok"), back="with the next word", box_w=170), "word plus old memory becomes new memory"),
        step("Watch it read", "Watch it read",
             """After twelve rounds, it gets every new opinion right, one hundred percent. Let us look inside while it reads. After each word, we ask: does it sound as if they liked it? The film was: sixty-five percent. Then comes not, and really. It is still undecided. And then good. In that moment, it falls to zero! It has remembered the not, and has turned the good round. In the other sentence, good comes without a not, and it stays at one hundred, even though a not follows
             later.""", dict(type="group", vertical=True, items=[dict(type="grid", rows=[["was", "not", "really", "good"], ["65%", "95%", "87%", "0%"]], cell_w=80, marks={"0,1": "hi", "1,3": "bad"}), dict(type="grid", rows=[["was", "good", "and", "not", "long"], ["65%", "99%", "88%", "99%", "100%"]], cell_w=80, marks={"0,1": "ok", "1,4": "ok"})]), "does it sound as if they liked it?"),
        step("The blame walks back through time", "Back through time",
             """How did it learn that? Only at the end does it find out whether it was right. Then the blame has to go back. From the last word to the one before, and so on, up to the beginning. It really walks back through time! At every word, it is multiplied by the same weights. In this way, the not in the middle also finds out that it was important. If you roll the sentence out in front of you, it looks like a deep network with one layer for every
             word.""", flow(("not", "hi"), ("really", None), ("good", None), ("wrong!", "bad"), back="the blame walks back word by word", box_w=120), "from the end back to the beginning"),
        step("The blame walks back through time", "It forgets quickly",
             """You can already guess the problem. In every step back, some of the blame gets lost. At the last word, there is zero point four seven. Ten words earlier, zero point zero five, only a tenth of it. At the beginning of a long sentence, almost nothing arrives. We test it. Not, then one small word, then good: it understands. But put twenty small words in between, and it says thirty-seven percent, so it is no longer sure. It has almost forgotten the not. Its memory is
             short.""", bars([("at the last word", .469, "ok", "0.469"), ("ten words earlier", .052, "hi", "0.052"), ("at the beginning", .0275, "bad", "0.028")], w=280, title="blame that arrives"), "the further back, the less arrives"),
        step("A memory that is written anew", "What to remember",
             """To sum up. A network with a memory reads word after word. Each time, it mixes the new word with what it already knows, always with the same weights. So the order counts, and it can understand a small word like not. When learning, the blame walks back through time, from the end to the beginning. On the way, it gets weaker, so the network forgets quickly. It writes its whole memory anew at each word. What it lacks is a diary, in which important things simply
             stay.""", flow(("word", "cold"), ("plus old memory", "hi"), ("new memory", "ok"), back="again and again", box_w=150), "good for short sentences, but it forgets quickly"),
    ]
