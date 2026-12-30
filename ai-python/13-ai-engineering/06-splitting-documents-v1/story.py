"""The story of a manual under the scissors."""

from course import bars, flow, step

TITLE = "Splitting Documents"
SUBTITLE = "Before a computer can search a manual, it has to be cut into pieces. If you cut in the wrong place, the answer falls apart."
ABOUT = """
A long text is cut into pieces, so that a search can find the right place, and a model does not have to read everything. It sounds like a minor detail, but it decides whether the answer is complete.

Here, you cut the manual of a coffee machine in four ways, and put the same twelve questions to each of them.
"""
WORDS = [("chunk", "one piece of a document"), ("chunking", "cutting a document into pieces"), ("overlap", "a strip that belongs to both neighbours"), ("chunk size", "how long a piece may be"), ("metadata", "what is stored with a piece, such as its heading or its page")]
CODE = ["by_length", "sentences", "by_sentences", "by_topic", "Search", "complete", "grade", "to_read"]
CASES = [("Time to cut a text of n letters", "O(n)", "O(n)", "O(n)"), ("Space with an overlap of v letters in pieces of g", "O(n)", "O(n · g / (g - v))", "very much, if v is nearly as large as g"), ("Quality", "each topic has a heading", "whole sentences", "a table is cut through the middle")]
NOTE = "The search that is used here only compares words. A search by meaning has the same trouble with torn pieces."
MISTAKES = [("Leaving out the heading", "Then a piece says that it takes 30 minutes, but nobody knows what does"), ("Cutting tables and lists", "A row without its heading is only a row of numbers"), ("Never reading the pieces yourself", "Print ten of them. If you do not understand a piece, the model will not either.")]
USE = ["Before every search in long documents"]
AVOID = ["If the whole document is so short that the model can simply read it all"]
EXERCISES = [("A text has 1,000 letters. The pieces have 200 letters, and overlap by 100. How many are there?", "Nine."), ("Why does each part of a long section get the heading again?", "So that each part says by itself what it is about."), ("Why not take pieces that are as large as possible?", "The model has to read more for each question, and pays for it. In a very long text, details also get lost.")]
SOURCES = ["Lewis and others, *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, 2020; Liu and others, *Lost in the Middle*, 2023."]
HERO = 4


def steps():
    return [
        step("A manual", "A manual",
             """The orange lamp on your coffee machine is on. You have to remove the limescale. How long does it take? The answer is somewhere in the manual. You leaf through it, look at the headings, and find the right page. For a computer, we prepare that. We cut the manual into pieces, and for each question, it fetches the piece that fits best. Only this one piece is read to give an answer. Our manual is short, with nine headings and about three hundred words. A real one has a hundred pages. And now everything depends on where we
             cut.""", flow(("the manual", "cold"), ("cut into pieces", "hi"), ("find the right piece", "hi"), ("answer", "ok"), box_w=130), "only one piece is read"),
        step("Scissors with closed eyes", "Scissors with closed eyes",
             """The simplest way is to close your eyes and cut. After every two hundred letters, snip. That is quickly programmed, and many people do it like this. We ask how long it takes to remove the limescale. The search even finds the right place. But the piece begins in the middle of a word, and it ends with: this ta. This takes, it should say, and then thirty minutes. The scissors went right through the answer! Of our twelve questions, only six get a complete answer. The search was good. It was the scissors that were
             bad.""", dict(type="array", items=["press", "the", "button", "This ta", "kes 30", "minutes"], marks={"3": "bad", "4": "bad"}), "snip, right through the answer"),
        step("A little overlap", "A little overlap",
             """There is a popular trick. The pieces overlap a little, like tiles on a roof. The last eighty letters of a piece are also the first eighty letters of the next one. If the scissors go through a sentence, there is a good chance that it is whole in the neighbour. That does help. Now eight of the twelve answers are complete. But we have more pieces, thirteen in place of eight, and so more to store and to search. And it is only luck. A longer answer can still be cut in two. We have made the damage smaller, but we have not removed the
             cause.""", dict(type="grid", rows=[["one", "both", "", ""], ["", "both", "two", "both"], ["", "", "", "both"]], row_labels=["piece", "next piece", "the one after"], cell_w=80, marks={"0,0": "cold", "0,1": "hi", "1,1": "hi", "1,2": "cold", "1,3": "hi", "2,3": "hi"}), "like tiles on a roof"),
        step("Whole sentences", "Whole sentences are not enough",
             """So we open our eyes, and only cut between two sentences. No sentence is torn any more. That must be better! But only six answers are complete, as few as in the beginning. Why? The piece it finds tells us about the milk pipe. Wipe it with a damp cloth, never use a needle. And at the very end stands the heading, removing limescale. The text that belongs to this heading is in the next piece! There it only says that it takes thirty minutes. But what takes thirty minutes? A sentence on its own often does not know what it is talking
             about.""", dict(type="grid", rows=[["milk pipe ...", "heading: limescale"], ["it takes 30 minutes", "what does?"]], row_labels=["one piece", "the next"], cell_w=165, marks={"0,1": "bad", "1,0": "hi", "1,1": "bad"}), "the heading and its text are separated"),
        step("One topic, one piece", "One topic, one piece",
             """Whoever wrote the manual has already done the work for us. They have used headings. So we cut exactly there. One topic, one piece. The heading always stays with its text. If a section is too long, we divide it between two sentences, and write the heading over each part again. It is like a letter with several pages, with your name on each of them. Now the piece says: removing limescale, and everything about it, including the thirty minutes. All twelve answers are complete. We have not improved the search at all, only the
             scissors.""", bars([("closed eyes", 6, "bad", "6"), ("overlap", 8, "hi", "8"), ("sentences", 6, "bad", "6"), ("by topic", 12, "ok", "12")], w=280, top=12, title="complete answers out of 12"), "cut where the writer has cut"),
        step("How large", "How large may a piece be?",
             """How large should a piece be? We try it. With a hundred letters, the pieces are tiny. The model has little to read, but only nine answers are complete. With two hundred, all twelve are complete, and the model reads thirty words for each question. With four hundred, they are just as good, but there is more to read. And if we do not cut at all? Then every answer is in there as well, but it reads three hundred words each time. With a manual of a hundred pages, that would be expensive. So take the smallest size at which the answers are still
             complete.""", dict(type="grid", rows=[["9", "14"], ["12", "30"], ["12", "38"], ["12", "305"]], row_labels=["100 letters", "200 letters", "400 letters", "not cut"], col_labels=["complete", "words to read"], cell_w=120, marks={"0,0": "bad", "1,0": "ok", "1,1": "ok", "2,0": "ok", "3,0": "ok", "3,1": "bad"}), "as small as possible, as large as necessary"),
        step("One topic, one piece", "What to remember",
             """To sum up. Before searching, a document is cut into pieces. Scissors with closed eyes tear answers apart. An overlap helps a little, and whole sentences alone are not enough, because they lose their heading. The best place to cut is where the topic changes, and each piece should say by itself what it is about. Read a few of your pieces yourself. If you do not understand them, nobody will. Here, we have written the scissors ourselves. In practice, there are finished ones, and they can also deal with tables and
             programs.""", flow(("a topic", "cold"), ("heading and text", "hi"), ("a complete answer", "ok"), box_w=150), "a good piece can stand alone"),
    ]
