"""The story of a staff handbook that answers questions, and names the page."""

from course import flow, step

TITLE = "Answers from Documents"
SUBTITLE = "Without the handbook, the model invents 28 days of holiday. With the right page in front of it, it says 27, and where that is written."
ABOUT = """
A language model does not know your company. It has never read your handbook, and still answers every question about it, friendly and invented.

The way out is simple: look up the right page first, put it in front of the model, and only then let it answer. This is called retrieval augmented generation, or RAG. Here, it is built in plain Java, from the search by meaning and one call to a model.
"""
WORDS = [("RAG", "short for retrieval augmented generation: look it up first, then answer"), ("retrieval", "looking up the pieces that fit"), ("grounding", "the answer is based on a text that can be checked"), ("source", "the page where it is written"), ("hallucination", "an invented fact that sounds right")]
CODE = ["Assistant.ask", "Assistant.lookUp", "Assistant.prompt"]
CASES = [("One question to n pages", "O(n) comparisons, and no call to the large model, if no page fits", "O(n), and one call", "O(n), and a long wait for the answer"), ("What the model reads", "one page", "two pages", "never the whole handbook"), ("The answer", "right, with its page", "right, but too long", "wrong, because the wrong page was found")]
NOTE = "The simple rival is to give the whole handbook to the model with each question. For seven short pages, that would even work. For seven hundred, it is too expensive or too long."
MISTAKES = [("Not allowing it to say no", "Tell the model exactly what to write when the answer is not on the pages"), ("Hiding the source", "Name the page. Then people can check it, and they will trust it more"), ("Blaming the model for everything", "Look at the pages that were found first. If the right one is missing, no model can help"), ("Showing pages to people who may not see them", "Filter by rights before the search")]
USE = ["Questions about your own texts: handbooks, contracts, notes", "Facts that change often: replace the page, and the answer changes"]
AVOID = ["Questions about everything at once, such as: how many pages mention money?", "When a simple search that shows the page is enough"]
BEFORE = [("Optional: use the real models", "Everything runs with recorded answers. If you want to ask questions of your own, install Ollama from ollama.com, and fetch both models once. The downloads have 1.4 GB and 45 MB.", "ollama pull qwen3:1.7b\nollama pull all-minilm\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question or a page. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("The rule for dogs changes. What do you have to do?", "Replace the page, and put it on the map again. The model stays as it is, nothing has to be trained."), ("How do you find out whether a wrong answer was the fault of the search or of the model?", "Look at the pages that were found. If the answer is on one of them, it was the model. If not, it was the search."),
             ("Why is the model not asked at all when no page is near enough?", "It saves a call, and it cannot invent anything. But the limit must be low, because good pages often have small numbers, too.")]
SOURCES = ["The company and its handbook are invented. The map of meanings comes from all-MiniLM, and the answers from Qwen3, both run by Ollama. They are quoted as they came."]
HERO = 1


def steps():
    return [
        step("Without the handbook", "A confident stranger",
             """A new colleague asks: how many days of holiday do I get? We pass the question on to a language model. It says: you are entitled to twenty-eight days. That sounds like an official letter! Only, it is wrong. In this company, it is twenty-seven. The model has never seen our handbook. And may I bring my dog? Yes, it says, if it is properly trained. That is made up as well. Imagine that somebody plans a trip with this one extra day. The model is not malicious. It is a confident stranger, whom nobody has shown the rules.""",
             dict(type="grid", rows=[["28 days", "27 days"], ["if it is trained", "if the others agree"]], row_labels=["holiday", "dogs"], col_labels=["the model says", "the handbook says"], marks={"0,0": "bad", "1,0": "bad", "0,1": "ok", "1,1": "ok"}), "it answers, although it cannot know"),
        step("Looking it up", "First look it up",
             """What would a good colleague do? Look it up first, and then answer. So we build exactly that. The handbook has seven pages, and each one gets its place on the map of meanings. When a question comes, we look for the two nearest pages. For the holidays, page three is clearly in front. And then something nice happens. Somebody writes: I feel terrible today. There is no such sentence in the handbook, and not even the word terrible. But the nearest page is the one about illness. This is where the search by meaning from the beginning of this chapter pays off.""",
             flow(("I feel terrible today", "cold"), ("the map of meanings", "hi"), ("page 5: Illness", "ok")), "the right page, without a single common word"),
        step("What the model gets to read", "The page on the table",
             """Now comes the trick, and it is surprisingly simple. We put the pages into the prompt. You answer questions of the staff. Use only the pages below. And under that is the page, with its number and its text. After that comes the question. So the model does not have to remember anything. It only has to read, and that is something it is really good at. It is like an exam with an open book. Nothing about the model has been changed, and nothing has been trained. The knowledge comes along with each question.""",
             flow(("rules", "cold"), ("the right pages", "hi"), ("the question", "cold"), ("an answer", "ok")), "an exam with an open book"),
        step("With the handbook", "Twenty-seven, on page three",
             """We ask again. How many days of holiday? Twenty-seven, and twenty-five in the first year. Right! May I bring my dog? Yes, on the ground floor, if all colleagues in the room agree. Also right, and this time it is our own rule. My phone is gone! Tell the help desk at once, with the correct number. And for each answer, we show which pages were read. That is worth a lot. Whoever has doubts opens page three and reads it. An answer with a source can be checked. An answer without one has to be believed.""",
             dict(type="grid", rows=[["27 days", "page 3"], ["on the ground floor", "page 20"], ["call the help desk", "page 14"]], row_labels=["holiday", "dog", "phone"], marks={"0,0": "ok", "1,0": "ok", "2,0": "ok", "0,1": "cold", "1,1": "cold", "2,1": "cold"}), "an answer that can be checked"),
        step("With the handbook", "The handbook says nothing about that",
             """And now the most important question. Does the company pay for my gym? There is nothing about it in the handbook. The search still brings two pages, about bicycles and about trips, because it always brings something. A careless assistant would now make a gym out of the bicycle. But we have given it a way out. If the answer is not on these pages, write exactly: the handbook says nothing about that. And that is what it does. Such a sentence is part of every good prompt. A model that may not say no has to invent something.""",
             flow(("my gym?", "cold"), ("bicycles, trips", "hi"), ("nothing about that", "ok")), "a good assistant is allowed to say no"),
        step("Looking it up", "Who made the mistake?",
             """Sooner or later, an answer will be wrong. Then do not change the prompt at once. First ask: was the right page found? If it is missing, the model had no chance, and you have to improve the search. If the page was there, and the answer is still wrong, then it was the model. This one question saves you days of work. That is why our search can be called on its own, and shows how near each page is. By the way, in practice, it is usually the search. The model gets the blame, because it is the one who speaks.""",
             dict(type="tree", nodes=[("q", "a wrong answer", "bad"), ("a", "right page found?", "hi"), ("b", "no: the search", "cold"), ("c", "yes: the model", "cold")], edges=[("q", "a"), ("a", "b"), ("a", "c")]), "look at the pages first"),
        step("What the model gets to read", "What to remember",
             """To sum up. A language model does not know your documents, and will not tell you so. So look up first, and then answer. Put the pages on the map of meanings once. For each question, take the nearest ones, and place them in front of the model, with the rule to use nothing else. Allow it to say that nothing is written about it. Show the page along with the answer. If something is wrong, look at the search first. And if a rule changes tomorrow, you just replace the page. Nothing has to be trained again.""",
             flow(("look it up", "cold"), ("read it", "hi"), ("answer with the page", "ok")), "look it up first, then answer"),
    ]
