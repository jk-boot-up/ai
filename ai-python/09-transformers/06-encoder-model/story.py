"""The story of a network that learns by filling gaps."""

from course import bars, flow, step

TITLE = "Encoder Model"
SUBTITLE = "The ___ eats bones in the house. Whoever can fill such gaps has understood something about the world."
ABOUT = """
Do you remember exercises with gaps at school? A network can learn a language from nothing else. And nobody has to prepare any answers, for the text itself is the answer.

An encoder may look in both directions. It does not write, but it understands. That is why it works in search engines, and wherever texts are sorted.
"""
WORDS = [("encoder", "reads a whole text, in both directions"), ("masked language model", "learns by filling gaps"), ("self-supervised", "the answers come from the text itself, and not from people"), ("contextual embedding", "a row of numbers for a word in this sentence"), ("fine-tuning", "training a finished model a little further for a special task")]
CODE = ["sentence", "with_gaps", "Encoder", "learn", "fill", "right"]
CASES = [("Time for n words, d numbers", "O(n² · d)", "O(n² · d)", "O(n² · d)"), ("Space", "O(n · d)", "O(n²)", "O(n²)"), ("Right about a gap", "the sentence gives it away: always", "several words fit: the most frequent", "nothing gives it away: guessing")]
BIGGER = "The best-known encoder was trained on all of Wikipedia and thousands of books, for four days on special chips. The plan is the one used here. Ready-made ones can be used on any computer."
MISTAKES = [("Asking about all words, and not only about the gaps", "Then it learns to copy what stands there"), ("Too many gaps", "If hardly anything is left, nobody can guess it. About one in seven is usual, and one in four here."), ("Using it for writing", "It is made for reading. For writing, there is the next project.")]
USE = ["Sorting texts, searching, finding names, comparing meanings"]
AVOID = ["Writing longer texts"]
EXERCISES = [("The cat eats milk in the ___. Which words fit, and how sure can one be?", "House, barn and garden: about a third each."), ("Why is it sometimes impossible to guess the food if one only looks to the left?", "In \"it always eats ___ and barks\", the clue comes later."), ("Who wrote the answers for the training?", "Nobody. They are the words that were covered up.")]
SOURCES = ["Devlin and others, *BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding*, 2019."]
HERO = 0


def gap(*words, at, mark="hi"):
    return dict(type="grid", rows=[list(words)], cell_w=78, marks={f"0,{at}": mark})


def steps():
    return [
        step("Sentences with gaps", "Fill in the gap",
             """You surely know such exercises from school. The something eats bones in the house. What is missing? Dog, of course. You needed two things for that. You know our language, and you know something about dogs. Now comes a brilliant idea. If somebody can fill in gaps well, they must have understood quite a lot. So we let a network do only this exercise, thousands of times. We take sentences, cover up a few words, and ask what was there. Nobody has to write any answers, because we know what we have covered
             up.""", gap("the", "?", "eats", "bones", "in the", "house", at=1), "the text itself is the answer"),
        step("It fills gaps", "From nonsense to dog",
             """At the beginning, the network suggests loudly, garden and softly, with five percent each. That is pure nonsense. Then it practises, with four hundred handfuls of sentences. In each of them, about every fourth word is covered up. After that, we ask again. Who eats bones? Dog, with ninety-eight percent! Nobody has told it what a dog is. Nobody has told it that there are animals at all. It has only noticed that this word and bones often stand together. From many such small observations, something grows that looks a lot like
             knowledge.""", bars([("dog, before", 1, "bad", "under 5%"), ("dog, after", 98, "ok", "98%")], w=280, top=100, title="who eats bones?"), "only by filling gaps"),
        step("What it has found out", "What it has found out",
             """Let us test what else it knows. The cow eats, gap, in the barn. Grass, with ninety-four percent. The bird often, gap, softly in the garden. Sings. And now a harder one. It always eats cheese, and, gap, very softly. There is no animal in this sentence at all! But it says: squeaks. It must have thought of a mouse, although there is no mouse there. So it has connected food and sound with each other. We never gave it a table of animals. It has built something like that for
             itself.""", dict(type="grid", rows=[["cow", "grass", "94%"], ["bird", "sings", "97%"], ["cheese", "squeaks", "97%"]], col_labels=["the clue", "its answer", "how sure"], cell_w=110, marks={"0,1": "ok", "1,1": "ok", "2,1": "ok"}), "it thinks of a mouse that is not there"),
        step("Look in both directions", "Look in both directions",
             """What is special about this model? It may look to the left and to the right. We compare it with one that may only look to the left. If the animal is covered up, that one is right in only fourteen percent of the cases. The clue, such as the food, comes only later in the sentence! For the food, it is sixty-nine percent. Whoever can look in both directions always gets everything right. If you want to understand a text, you should read it to the end. That sounds obvious, but for a machine it is a decision in the building
             plan.""", dict(type="grid", rows=[["100%", "100%", "100%"], ["14%", "69%", "100%"]], row_labels=["both directions", "only to the left"], col_labels=["animal", "food", "sound"], cell_w=95, marks={"1,0": "bad", "1,1": "hi", "0,0": "ok", "0,1": "ok"}), "sometimes the clue comes later"),
        step("Sometimes nobody can know", "Honest about what it does not know",
             """The cat eats milk in the, gap. Where is it? In the house, in the barn, or in the garden? Nobody can know. And what does the network say? House with thirty-seven percent, barn with thirty-four, and garden with twenty-eight. So it spreads its guesses almost evenly. That is exactly right! It has learned where it can be sure, and where it cannot. A good answer is not always one single word. Sometimes the best answer is: it could be one of these three, and I cannot tell which of
             them.""", bars([("house", 37, "hi", "37%"), ("barn", 34, "hi", "34%"), ("garden", 28, "hi", "28%")], w=290, top=100, title="the cat eats milk in the ..."), "about a third each, and that is right"),
        step("The same word, two meanings", "A word with a meaning",
             """And now to the real treasure. We do not care about the gaps at all in the end. We want what the network thinks inside. Take the small word it. It eats bones and barks: here, a dog is meant. In another sentence, it is a cat. The word goes in with the same numbers every time. But it comes out with different ones. If the same animal is meant, they are close together. If not, they are further apart. In all six cases, we find the right one. So the word has taken up the meaning of its
             sentence.""", bars([("the same animal", 1.4, "ok", "1.4"), ("another animal", 2.2, "bad", "2.2")], w=280, title="distance between two \"it\""), "it now knows who is meant"),
        step("It fills gaps", "What to remember",
             """To sum up. An encoder reads a whole text, in both directions. It learns by filling gaps, and for that, you only need text, and nobody who writes answers. On the way, it finds out what belongs together in the world. The real result is not the filled gap, but the numbers inside, which hold the meaning of each word in its sentence. With them, you can sort and search texts. But an encoder cannot tell you a story. For that, we need a model that only looks back, and always writes one more
             word.""", flow(("cover up", "cold"), ("guess", "hi"), ("understand", "ok"), back="with thousands of sentences", box_w=140), "fill gaps, and understand along the way"),
    ]
