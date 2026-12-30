"""The story of finished scissors, and of a table that must not be torn."""

from course import bars, flow, step

TITLE = "Splitting Documents"
SUBTITLE = "Real documents have chapters, sections and tables. Finished scissors know that, if you tell them what to look for."
ABOUT = """
In the version by hand, you learned where to cut. A library brings scissors for many kinds of documents: for texts with headings, for tables, and even for programs.

Here, you cut a manual with a table in three ways. The search is done by a real model that looks for meaning. You will see that the headings make all the difference.
"""
WORDS = [("text splitter", "finished scissors from a library"), ("recursive splitting", "first try a good place for cutting, and only if necessary a worse one"), ("metadata", "what goes along with a piece, here the path of its headings"), ("Markdown", "a simple way of writing headings and tables with plain signs"), ("chunk size", "how long a piece may be")]
CODE = ["blind", "gentle", "by_headings", "programs", "best", "complete", "grade"]
CASES = [("Time to cut a text of n letters", "O(n)", "O(n)", "O(n · l), with l kinds of places to try"), ("Time to search p pieces", "O(p)", "O(p)", "O(p)"), ("Space", "O(n)", "O(n)", "O(n), and the headings again for each piece")]
NOTE = "The places on the map come from a real small model. They are kept in the file answers.json, so the project also runs without it."
BIGGER = "To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real models", "Without this step, you see the recorded answers. With it, small open models answer on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && ollama pull all-minilm && LIVE=1 ./run.sh")]
MISTAKES = [("Taking the settings from an example on the internet", "The right size depends on your documents. Measure it with your own questions."), ("Cutting a table like a text", "A row without the first line is only a row of words"), ("Leaving the headings only in the metadata", "The search by meaning cannot see them there. Write them in front of the piece.")]
USE = ["For documents with a clear structure: manuals, contracts, web pages, programs"]
AVOID = ["If scanned pages have no headings at all. There, somebody first has to recognise what is what."]
EXERCISES = [("Why does the piece begin with: Trouble, Lamps?", "It is the path of headings, so that the piece says by itself what it is about."), ("Gentle scissors look for four kinds of places. In which order?", "Empty lines, ends of lines, ends of sentences, and gaps between words."), ("Why should a function not be cut in the middle?", "One half does not say what it is called, and the other half does not say what it does.")]
SOURCES = ["The documentation of LangChain about text splitters; Lewis and others, *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, 2020."]
HERO = 3


def steps():
    return [
        step("A manual with a table", "A manual with a table",
             """The red lamp on the coffee machine is on all the time. What should you do? The answer is in the manual, but not in a sentence. It is in a table. On the left stands the lamp, in the middle what it means, and on the right what to do. Real documents are like that. They have chapters, sections, tables, sometimes even pieces of programs. Now you could write your own scissors for each of them. But there are finished ones in a library, for all sorts of documents. We just have to choose the right ones. And that is not as harmless as it
             sounds.""", dict(type="grid", rows=[["red, blinking", "tank is empty", "fill in water"], ["red, all the time", "too hot", "wait 20 minutes"], ["yellow", "drawer is full", "empty it"]], col_labels=["lamp", "what it means", "what to do"], cell_w=130, marks={"1,0": "hi", "1,2": "ok"}), "the answer is in a table"),
        step("Cut gently", "Gentle scissors",
             """The most popular scissors are gentle ones. They first look for an empty line, and cut there. If there is none, they take the end of a line, then the end of a sentence, and only if nothing else is left, the gap between two words. That sounds sensible, and it is certainly better than cutting with closed eyes. With closed eyes, two of our ten questions get a complete answer. With the gentle ones, it is four. That is twice as many, but still less than half. Something important is still being cut off, and it is not a word, and not a
             sentence.""", bars([("closed eyes", 2, "bad", "2 of 10"), ("gentle", 4, "hi", "4 of 10")], w=280, top=10, title="complete answers"), "gentle, but something is still missing"),
        step("A torn table", "A torn table",
             """What happens to the question about the red lamp? The search brings us a piece about limescale. There is a lamp in it, too, but it is orange. The right row of the table was in another piece, all by itself: red, all the time, too hot, wait for twenty minutes. The search did not recognise it. Without its first line and without its heading, this row is only a few loose words. It no longer says that it is about lamps, or about trouble. Imagine that somebody tears one line out of a train timetable, and hands it to you. You would not know what to do with it,
             either.""", dict(type="group", vertical=True, items=[dict(type="grid", rows=[["lamp", "what it means", "what to do"]], cell_w=125, marks={"0,0": "dim", "0,1": "dim", "0,2": "dim"}), dict(type="grid", rows=[["red, all the time", "too hot", "wait 20 minutes"]], cell_w=125, marks={"0,0": "bad", "0,1": "bad", "0,2": "bad"})]), "one line, torn out of a timetable"),
        step("Headings go along", "The headings go along",
             """Now we take scissors that know headings. They cut only where a new section begins, and remember the whole path: the chapter is called Trouble, and the section is called Lamps. We write this path in front of the piece. The table stays whole. And with the same question, the search finds it at once. Trouble, lamps, red, too hot, wait for twenty minutes. All ten questions now get a complete answer, with only seven pieces. We have not taken a better model. We have only made sure that every piece knows where it comes
             from.""", bars([("closed eyes", 2, "bad", "2 of 10"), ("gentle", 4, "hi", "4 of 10"), ("by headings", 10, "ok", "10 of 10")], w=280, top=10, title="complete answers"), "every piece knows where it comes from"),
        step("A program is not a novel", "A program is not a novel",
             """Sometimes, the documents are programs. If you cut them like a novel, it goes wrong. With closed eyes, the scissors go right through the first line of a function. One half has the name, and the other half has the rest. Scissors for programs know the language. They know how a function begins, and they try to keep it in one piece. Here, we get exactly two pieces: a function that works out a price, and a till that adds it all up. Each of them makes sense by itself. There are such scissors for many languages, and for web pages as
             well.""", flow(("the price", "ok"), ("the till", "ok"), box_w=160), "two pieces, and each makes sense by itself"),
        step("Headings go along", "What to remember",
             """To sum up. Finished scissors save you work, but not the thinking. Gentle ones look for good places to cut, and that is better than nothing. If a document has headings, use them, and write the whole path in front of each piece. Leave tables whole. For programs, take scissors that know the language. And do not believe anybody who tells you the best size. Ask ten questions about your own documents, and count the complete answers. Now that we can find good pieces, the next step is to let somebody read them, and answer in a friendly
             way.""", flow(("a section", "cold"), ("with its headings", "hi"), ("found at once", "ok"), box_w=150), "cut where the document is divided"),
    ]
