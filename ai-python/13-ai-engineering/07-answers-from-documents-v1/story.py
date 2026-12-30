"""The story of a help desk that only believes its papers."""

from course import flow, step

TITLE = "Answers from Documents"
SUBTITLE = "Where is the key? When are the bins emptied? A good help desk does not guess. It looks it up, reads it out, and tells you on which page it is written."
ABOUT = """
A model only knows what it has learned, and if it does not know something, it likes to invent an answer. There is a way out: first look it up in your own documents, and only then answer.

Here, you build the core of it by hand: finding the passage, quoting it, naming the source, and honestly saying, that is not in my papers. There is no language model in it yet. You will see that most of the work is done before.
"""
WORDS = [("RAG", "retrieval-augmented generation: first look it up, and then answer"), ("grounding", "every answer rests on a passage in the documents"), ("citation", "naming the source, so that everybody can check it"), ("abstention", "rather no answer than an invented one"), ("threshold", "how sure it has to be before it answers")]
CODE = ["words", "Desk", "Desk.covers", "Desk.find", "Desk.answer", "really_there", "grade"]
CASES = [("Time for a question, s sentences", "O(s)", "O(s)", "O(s)"), ("Space", "O(s)", "O(s)", "O(s)"), ("Quality", "the question uses the words of the text", "some words are the same", "completely different words: it finds nothing")]
NOTE = "This desk gives whole sentences from the papers. The next version lets a language model put them into its own words."
MISTAKES = [("Answering at any price", "Without a limit, it answers every question, even those about which nothing is written"), ("Naming a source without checking it", "The page may exist, although the sentence is not on it. Compare word for word."), ("Forgetting old papers", "If an outdated page stays in the folder, it goes on being quoted")]
USE = ["Holiday homes, manuals, company rules: wherever the answer is written down somewhere"]
AVOID = ["If the answer is not in any document, but has to be thought out or calculated"]
EXERCISES = [("Why does an unknown word in the question count so much?", "It is nowhere in the papers. That is a strong sign that the question is about something else."), ("You raise the limit from 50% to 90%. What do you win, and what do you lose?", "Nothing is invented any more, but one question that could be answered stays open."), ("Why can the desk answer the question about the pool without any training?", "The knowledge is in the papers, not in the program. A new page is enough.")]
SOURCES = ["Lewis and others, *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, 2020; Rajpurkar and others, *Know What You Don't Know*, 2018."]
HERO = 1


def steps():
    return [
        step("A folder in the hall", "A folder in the hall",
             """You are renting a holiday home. It is late, you are tired, and you want to know the password for the internet. In the hall lies a folder with seven pages: arrival, heating, internet, and so on. You could leaf through it. It would be nicer if you could simply ask. A language model on its own is no help here. It has read half the internet, but not this folder. The worst thing is that it might invent a password, in a very friendly voice. So our help desk gets a strict rule. It may only say what is written in the
             folder.""", flow(("a question", "cold"), ("look into the folder", "hi"), ("read it out", "ok"), box_w=155), "it only says what is written there"),
        step("Find it and quote it", "Find it and quote it",
             """How does it find the right sentence? It takes the words of your question, without the small ones, and looks at how much of them a sentence covers. Rare words count more. Where is the internet password? The best sentence says: the password is on the back of the white box in the hall. The desk reads out exactly this sentence, and adds where it comes from, the page about the internet. That is important. Whoever knows the source can check it. A good teacher does not say either, just believe me. They say, look it up, it is on this
             page.""", dict(type="grid", rows=[["The password is on the back", "Internet"], ["glass into the green one", "Rubbish"]], row_labels=["password?", "glass?"], col_labels=["the quotation", "the source"], cell_w=175, marks={"0,0": "ok", "0,1": "hi", "1,0": "ok", "1,1": "hi"}), "the sentence, and where it comes from"),
        step("That is not in my papers", "That is not in my papers",
             """Now somebody asks: is there a swimming pool? There is not a word about it in the folder. What should the desk do? There is always some sentence that fits a little better than the others. A bad help desk would read it out, no matter how silly it is. Ours looks at how much of the question is covered. If it is too little, it says: that is not in my papers. That may sound disappointing. But think about it. If somebody admits that they do not know something, you believe them all the more when they do give you an
             answer.""", flow(("a question", "cold"), ("is enough covered?", "hi"), ("no: I do not know", "ok"), box_w=155), "an honest no is a good answer"),
        step("How sure is sure enough", "How sure is sure enough?",
             """How much has to be covered? That is a knob again. We ask twelve questions to which there is an answer, and eight to which there is none. Without any limit, all twelve are right, but it also answers the eight others, and every one of those is invented. If half of the question has to be covered, all twelve are still right, and only one is invented. If we are very strict, nothing is invented at all. But then one good question remains unanswered. What is better? For a holiday home, the middle is fine. For medicines, you would be very
             strict.""", dict(type="grid", rows=[["12", "8"], ["12", "2"], ["12", "1"], ["11", "0"]], row_labels=["no limit", "a little", "half", "very strict"], col_labels=["right, of 12", "invented, of 8"], cell_w=130, marks={"0,0": "ok", "0,1": "bad", "1,0": "ok", "1,1": "hi", "2,0": "ok", "2,1": "ok", "3,0": "hi", "3,1": "ok"}), "stricter means less invented, and less answered"),
        step("Check the quotation", "Check the quotation",
             """The bins are emptied every Tuesday, says the desk, and gives the page about rubbish as its source. Can we rely on that? As long as it only reads out, yes. But soon, a language model will do the talking, and it might turn Tuesday into Thursday. The source would still look quite serious. So we check it. Is this sentence really on this page, word for word? With Tuesday, yes. With Thursday, no. This check is just one line of program, and it is one of the most useful ones there are. A source that nobody checks is only
             decoration.""", dict(type="grid", rows=[["every Tuesday", "is there"], ["every Thursday", "is not there"]], row_labels=["read out", "one word changed"], cell_w=140, marks={"0,0": "ok", "0,1": "ok", "1,0": "bad", "1,1": "bad"}), "compare it word for word"),
        step("A new sheet of paper", "A new sheet of paper",
             """In spring, the owner builds a swimming pool. What do they have to do, so that the help desk knows about it? Train it anew? No! They put a new sheet of paper into the folder. The swimming pool is open from May to September. That is all. Before, the answer was: that is not in my papers. Now, it reads out the new sentence, and names the page. This is the great strength of this way. The knowledge is not in the program, but in the papers. You can change it, delete it, and see at any time where an answer comes
             from.""", flow(("a new page", "cold"), ("into the folder", "hi"), ("known at once", "ok"), box_w=150), "the knowledge is in the folder"),
        step("Find it and quote it", "What to remember",
             """To sum up. Do not let anybody guess who can look it up. Find the best passage, read it out, and name the source. If too little fits, say honestly that it is not in the papers. Check every quotation, word for word. And if something changes, change the papers, and not the program. Our desk has one weakness, however. It only reads out whole sentences, and it only understands you if you use the words of the folder. So first, we make the search better, and later, we let a model do the
             talking.""", flow(("look it up", "cold"), ("quote", "hi"), ("name the source", "hi"), ("or say no", "ok"), box_w=125), "look it up, and do not guess"),
    ]
