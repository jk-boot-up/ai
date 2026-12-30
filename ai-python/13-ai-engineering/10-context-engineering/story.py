"""The story of a desk that is empty, overloaded, and at last tidy."""

from course import bars, flow, step

TITLE = "Context Engineering"
SUBTITLE = "A model can only work with what lies on its desk. If something is missing, it guesses. And if something wrong lies there, it believes that."
ABOUT = """
Whatever a model gets to read before it answers is called its context: rules, papers, the conversation so far. Everything else, it does not know. So the art is to put the right things there, and nothing else.

Here, you ask a small real model for rooms in a large office, with an empty, an overloaded and a tidy desk. Then a single outdated card ruins everything. And a forgotten allergy shows why a long conversation needs good notes.
"""
WORDS = [("context", "everything the model gets to read before it answers"), ("context window", "how much fits onto the desk at most"), ("context rot", "old or wrong papers lead the model astray"), ("compaction", "making short notes out of a long conversation"), ("distractor", "something that looks as if it fits, but does not")]
CODE = ["card", "ask_for", "nearest", "exam", "whole", "only_the_end", "notes", "with_notes"]
CASES = [("Time for a question with p pieces on the desk", "O(p)", "O(p)", "O(p²), for very long texts"), ("Cost of a chat with n messages", "O(n), with notes", "O(n²), if everything is sent along", "O(n²)"), ("Space", "O(p)", "O(p)", "O(p)")]
NOTE = "The answers really come from two small open models on a laptop, and are kept in the file answers.json. Larger models get along better with a contradiction, but the same advice holds for them."
BIGGER = "To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real models", "Without this step, you see the recorded answers. With it, small open models answer on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && ollama pull all-minilm && LIVE=1 ./run.sh")]
MISTAKES = [("Putting everything there, just to be on the safe side", "You pay for every word, each time, and with very long texts, details get lost"), ("Leaving outdated papers in the folder", "One old card was enough to make every answer wrong"), ("Relying on a warning", "Asking the model to ignore something hardly helped. Take it away yourself.")]
USE = ["Every time you ask a model anything"]
AVOID = ["Nothing speaks against it. But first measure whether something is really missing or in the way."]
EXERCISES = [("The full desk has 558 pieces, and the tidy one 110. How much is saved with 1,000 questions?", "448,000 pieces."), ("Why did the model suggest hazelnuts to a family with an allergy?", "The allergy was mentioned at the beginning, and that had been cut off."), ("Why do notes with fixed fields work better than free ones?", "The field asks for what must not be in it. In the free notes, the model only wrote that there was something about diet.")]
SOURCES = ["Liu and others, *Lost in the Middle: How Language Models Use Long Contexts*, 2023; Shi and others, *Large Language Models Can Be Easily Distracted by Irrelevant Context*, 2023."]
HERO = 3


def steps():
    return [
        step("An empty desk", "An empty desk",
             """Imagine somebody who starts working in a large office today. You ask them: in which room do I find the person who looks after parking? Their desk is empty. There is no list, and nobody has told them anything. What should they say? An honest person would say, I do not know. Our model has been told to answer only with a number. So it says: one. We ask for twelve rooms, and not one is right. That is not the fault of the model. It only knows what it has learned, and what lies on its desk. This office was in none of its books. So everything depends on what we put
             there.""", bars([("right", 0, "bad", "0 of 12")], w=280, top=12), "an empty desk, and so it has to guess"),
        step("A mountain of paper", "A mountain of paper",
             """All right, then we put everything there. Twenty-four cards, one for each person, with name, task and room. Now all twelve answers are right! So should we always put everything there? Look at the price. For each question, the model reads more than five hundred pieces of words, although only a single card matters. With twenty-four people, you hardly notice that. With twenty-four thousand, it would no longer fit onto any desk. And when texts get very long, models tend to overlook something, above all in the middle. That happens to people as well, when they get a hundred pages in the
             morning.""", bars([("right", 12, "ok", "12 of 12")], w=280, top=12), "all right, but expensive"),
        step("Only what is needed", "Only what is needed",
             """So we tidy up. Before we ask the model, a search by meaning looks for the three cards that fit best. Only these are put on the desk. All twelve answers are still right, but now only a hundred and ten pieces have to be read, a fifth of what it was before. It is quicker and cheaper, and nothing gets lost in the pile. Why three cards, and not one? Because the search is wrong now and then. The two others are a safety net. It is like packing a suitcase. You take what you need, and a jumper just in case. But not the whole
             wardrobe.""", bars([("all the cards", 558, "bad", "558"), ("the nearest three", 110, "ok", "110")], w=270, title="pieces to read for each question"), "a jumper just in case, but not the whole wardrobe"),
        step("One wrong card", "One wrong card",
             """Now a small accident. An old card has been left lying on the desk. It has the same name on it, and the same task, but a different room, and it says: this card is from last year. The right card is there, too. What does our model do? It takes the old one. Every time! From twelve right answers, we fall to zero. Then we write into the rules: cards from last year are wrong, ignore them. That helps in one single case. So asking is not enough. If the program sorts out the old card beforehand, all twelve are right again. What is not on the desk cannot confuse
             anybody.""", bars([("a tidy desk", 12, "ok", "12 of 12"), ("with an old card", 0, "bad", "0 of 12"), ("and with a warning", 1, "bad", "1 of 12")], w=260, top=12, title="right"), "do not warn, but take it away"),
        step("A long conversation", "A long conversation",
             """A conversation is also something that lies on the desk, and it gets longer and longer. A mother orders a cake. At the very beginning, she says: no nuts, please, my son is allergic. Then they talk about bread, parking and opening hours. At the end, she asks whether hazelnuts or raspberries would look nicer. To save room, we have only kept the end of the conversation. The model recommends hazelnuts! With the whole conversation, it says raspberries. So we have it write short notes, with fixed fields: how many people, for when, what must not be in it. With these notes, it says raspberries again, with only half as much to
             read.""", dict(type="grid", rows=[["263", "raspberries"], ["107", "hazelnuts!"], ["134", "raspberries"]], row_labels=["everything", "only the end", "the end and notes"], col_labels=["pieces", "it suggests"], cell_w=125, marks={"0,0": "hi", "0,1": "ok", "1,0": "ok", "1,1": "bad", "2,0": "ok", "2,1": "ok"}), "a cut in the wrong place can be dangerous"),
        step("One wrong card", "What to remember",
             """To sum up. A model only knows what lies on its desk. Put there what it needs, and a small safety net. Leave out everything else, because it costs money and gets in the way. Take away outdated things yourself, and do not rely on a warning. And if a conversation gets long, make notes with fixed fields, above all about what must never be forgotten. Whenever a model gives a silly answer, first look at what it had in front of it. Very often, the mistake lies there. But how do you know whether a change has really helped? You need an exam, and somebody who marks
             it.""", flow(("what is needed", "ok"), ("nothing outdated", "hi"), ("good notes", "ok"), box_w=145), "tidy the desk before you ask"),
    ]
