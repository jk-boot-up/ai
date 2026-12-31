"""The staff handbook again, with LangChain4j."""

from course import bars, flow, step

TITLE = "Answers from Documents with LangChain4j"
SUBTITLE = "One more line, and the assistant looks up the handbook by itself. But half of its answers are wrong, until we change the order of two paragraphs."
ABOUT = """
With LangChain4j, looking up and answering is one more line in the assistant. The library searches, puts the pages into the message, and hands over the sources with the answer.

Convenient things have defaults, and somebody has chosen them. Here, one of them does not suit our small model at all. The project shows how to notice this, and how to change it.
"""
WORDS = [("content retriever", "the part that looks up the pieces that fit"), ("retrieval augmentor", "puts together looking up, sorting, and building the message"), ("content injector", "decides how pages and question stand in the message"), ("default", "what a library does if you say nothing"), ("source", "the piece on which an answer is based")]
CODE = ["Library.search", "Library.careful", "Library.answer"]
CASES = [("One question to n pages", "O(n), and no call, if no page fits", "O(n), and one call", "O(n), and one call"), ("Right, of six", "5, with our own order", "3, with the default", "0, without the handbook"), ("Your own code", "one line, with all defaults", "a template and a check", "each part exchanged for your own")]
NOTE = "The simple rival is the plain Java form. It has about a hundred lines, got all six questions right, and nothing in it is hidden."
MISTAKES = [("Keeping the defaults without looking at them", "Print once what the model really gets to read"), ("Believing that no page means no answer", "The library passes the question on without pages, and the model answers from memory. Check that yourself"), ("Changing the order without an exam", "Six questions with known answers are enough to see a difference as large as this one")]
USE = ["Applications with documents that may grow", "When the sources should be shown"]
AVOID = ["When you do not know yet how it works: build it by hand once, it takes an hour"]
BEFORE = [("Optional: use the real models", "Everything runs with recorded answers. If you want to ask questions of your own, install Ollama from ollama.com, and fetch both models once. The downloads have 1.4 GB and 45 MB.", "ollama pull qwen3:1.7b\nollama pull all-minilm\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question or a page. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("The question about the hotel is still wrong. How do you find out whose fault it is?", "Look at the pages: number eleven was found, and the price is on it. So it was the model. The Spring AI form of this project puts the pages next to the rules instead, and then the hotel is right, too."), ("Why is it a problem that the assistant knows the capital of France?", "It shows that it also answers without the handbook. The next question might be about the holidays of the company."),
             ("How would you let several departments search only their own pages?", "Give each page a note with the department, and use a filter in the search.")]
SOURCES = ["LangChain4j, docs.langchain4j.dev. The company and its handbook are invented. The answers come from Qwen3 and are quoted as they came. A larger model depends less on the order."]
HERO = 2


def steps():
    return [
        step("One more line", "One more line",
             """The staff handbook already answers questions. By hand, that took about a hundred lines. First we looked up the right pages, then we put them in front of the model. Now we hand this work to a library. We build an assistant as a Java interface, as before. And then comes one more line: here is a search, please use it. From now on, the library looks up the handbook before each answer. Nobody has to think of it any more. And along with the answer, it hands over the pages that were read. That is really convenient. So let us have a look at the results.""",
             flow(("a question", "cold"), ("the library looks up", "hi"), ("the model answers", "ok")), "looking up happens by itself"),
        step("One more line", "Three of six",
             """We hold a small exam, with six questions. Holidays, right. The dog, right. Illness, right. But then: how much may a hotel cost? The handbook says nothing about that. That is not true! It is on page eleven, and page eleven was found. My phone is gone: nothing about that, either. And at the gym, it tells us about bicycles. Three of six are wrong. And with our own hundred lines, all six were right. The model is the same, and the pages are the same. So what is different? We did not write it ourselves, so we have to look inside.""",
             bars([("by hand", 6, "ok", "6 of 6"), ("one more line", 3, "bad", "3 of 6")], w=280, title="right answers"), "the same model, the same pages"),
        step("The pages first, then the question", "The order makes the difference",
             """What does the model really get to read? The library puts the question first, and then the pages behind it. By hand, we had it the other way round. First the pages, and the question at the very end. That sounds like a trifle. But a small model pays the most attention to what it has read last. So we write our own template: the pages of the handbook, then the question. Two lines. And now five of six are right! The phone gets its number, and the gym an honest no. No new model, no new pages. Only a different order.""",
             dict(type="grid", rows=[["question", "pages", "3 of 6"], ["pages", "question", "5 of 6"]], row_labels=["the default", "our order"], marks={"0,2": "bad", "1,2": "ok", "0,0": "hi", "1,1": "hi"}), "two lines, and two more right answers"),
        step("The pages first, then the question", "Defaults are decisions, too",
             """Is the library bad, then? No. With large models, the order hardly matters, and the people who chose it surely had their reasons. But they did not know your model, and they did not know your handbook. Every convenient function contains decisions that somebody has made for you. How many pages, how near they must be, and in which order. Most of them are good. But you should know them, and be able to change them. So always print once what is really sent. It takes one minute. And hold your exam before and after, or you would never have noticed.""",
             dict(type="grid", rows=[["how many pages?"], ["how near?"], ["in which order?"]], marks={"0,0": "cold", "1,0": "cold", "2,0": "hi"}), "somebody has decided, and you may disagree"),
        step("When no page is found", "The capital of France",
             """And what if no page fits at all? What is the capital of France? The search finds nothing, quite rightly. And then the library simply passes the question on, without any page. The model happily answers: Paris. That is even true. But our assistant was only supposed to answer from the handbook! Today it is Paris, and tomorrow it is an invented rule about overtime. So we ask first: has the search found anything? If not, we give the answer ourselves, and the model is not asked at all. That is one line of ordinary Java, and it cannot be talked round.""",
             flow(("no page found?", "cold"), ("nothing about that", "ok"), ("otherwise ask", "hi")), "a check in Java cannot be talked round"),
        step("The pages first, then the question", "The one that is still wrong",
             """The hotel is still missing. Page eleven was found, and the price is written on it. So the search is innocent, and this time it really is the model. Along with it came the page about bicycles, with another amount in euros. Perhaps that confused it. What could you do? Put the pages in another place, or take a larger model. But be careful, and do not turn all the knobs at once. Change one thing, repeat the exam, and look at all six questions. Otherwise you repair the hotel, and break the dog. How to do this properly is shown at the end of this chapter.""",
             dict(type="grid", rows=[["found", "page 11"], ["not read properly", "the model"]], row_labels=["the search", "the answer"], marks={"0,0": "ok", "0,1": "ok", "1,0": "bad", "1,1": "bad"}), "this time, it was the model"),
        step("One more line", "What to remember",
             """To sum up. With a library, looking up before answering is one more line, and the sources come along for free. But look at what the model really gets to read. For small models, put the pages first, and the question at the end. Check yourself whether a page was found, and answer with a plain no if not. And keep a short exam at hand, with questions whose answers you know. It has shown us what no manual would have told us. Convenience is wonderful, as long as you check from time to time what is happening inside.""",
             flow(("look up", "cold"), ("pages first", "hi"), ("then the question", "ok")), "convenient, but look inside once"),
    ]
