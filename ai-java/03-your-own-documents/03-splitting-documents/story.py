"""The story of the manual of a coffee machine, and of the best way to cut it."""

from course import bars, flow, step

TITLE = "Splitting Documents"
SUBTITLE = "The manual of a coffee machine is cut into pieces. Cut with a ruler, half of the answers are torn apart. Cut at the headings, almost all stay whole."
ABOUT = """
A search by meaning finds pieces of text. But who decides what a piece is? This boring question often matters more than the choice of the model.

Here, one manual is cut in three ways, and then takes an exam. For six questions, the search must find a piece that contains the complete answer. One piece of advice that is found everywhere turns out to be harmful here.
"""
WORDS = [("chunk", "the usual word for such a piece of text"), ("overlap", "the end of one piece is repeated at the start of the next one"), ("splitter", "the part of the program that cuts"), ("recall", "how often the right thing is found"), ("structure", "what the author has already divided: chapters, headings, paragraphs")]
CODE = ["Splitter.bySentences", "Splitter.byHeadings", "Exam.right"]
CASES = [("Cutting a text of n letters", "O(n)", "O(n)", "O(n)"), ("Complete answers, of six", "5, by headings", "4, by sentences", "0, with a ruler of 100 letters"), ("Pieces to be searched", "few and large", "in between", "many tiny ones")]
NOTE = "The simple rival is no cutting at all. A short manual can be given to the language model as a whole. That is right as long as it fits, and as long as reading everything each time is not too expensive."
MISTAKES = [("Cutting without looking at the document", "Read a few pages first. The author has often divided it already"), ("Repeating sentences because everybody does", "Here it made things worse. Try it with your own questions"), ("Pieces without their heading", "Then nobody knows what they are about"), ("Never looking at the pieces", "Print ten of them. You see most problems at once")]
USE = ["Before each search in long documents"]
AVOID = ["Short texts, such as recipes or single questions with their answers: they are pieces already"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to try questions of your own, install Ollama from ollama.com, and fetch the small model once. The download has 45 MB.", "ollama pull all-minilm\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question or the way of cutting. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("The question about the first coffee still finds the wrong piece. What could help?", "Take the two best pieces instead of one. Or add words to the heading, such as: before the first coffee."), ("How would you cut a table with prices?", "By rows, and each row keeps the headings of the columns."),
             ("Why is the exam unfair to the single large piece?", "It is unfair in its favour: one piece always contains everything. With a manual of three hundred pages, it would not fit any more.")]
SOURCES = ["The manual and the questions are invented. The map of meanings comes from all-MiniLM. All results are counted."]
HERO = 3


def steps():
    return [
        step("The question", "Where do you cut?",
             """Your coffee machine is blinking red. How do I start removing the lime? The answer is somewhere in the manual. A search by meaning can find it, but first the manual has to be cut into pieces. If a piece is too large, it is about everything and nothing, and the search cannot place it on the map. If it is too small, half of the answer is missing. So where do we put the scissors? It sounds like a detail. But in practice, this question decides more often about good and bad answers than the choice of the model.""",
             flow(("the manual", "cold"), ("scissors", "hi"), ("pieces", "ok"), ("the search", "cold")), "a boring question, with great effect"),
        step("Cut with the ruler", "Cut with the ruler",
             """The simplest way is a ruler. After every two hundred letters, we cut, no matter what is written there. The search even finds a good place. Mix one bag of powder with half a litre of water, and pour it into the tank. Hold both b, u. And there the piece ends, in the middle of the word buttons! How long do you have to hold them, and which ones? Nobody knows, because that is on the next piece. A language model that gets this text would now have to guess. And you know how much they like doing that.""",
             dict(type="grid", rows=[["one bag of powder", "ok so far"], ["Hold both bu", "cut off"], ["ttons for five seconds", "on another piece"]], marks={"0,0": "ok", "0,1": "ok", "1,0": "bad", "1,1": "bad", "2,0": "hi", "2,1": "hi"}), "the ruler cannot read"),
        step("Whole sentences", "Whole sentences",
             """So let us be more careful, and only cut between two sentences. No word is torn apart any more. Many guides also recommend repeating the last sentence at the start of the next piece, so that nothing gets lost in between. We do that. What comes out? Wipe the pipe at once, because dried milk is hard to remove. And then, hard water leaves lime. That is the end of one chapter and the beginning of the next, mixed together. Each sentence is whole, but the piece does not know what it is about. Milk or lime?""",
             dict(type="grid", rows=[["dried milk is hard to remove", "milk foam"], ["hard water leaves lime", "removing lime"]], marks={"0,0": "hi", "0,1": "hi", "1,0": "cold", "1,1": "cold"}), "whole sentences, and mixed subjects"),
        step("With the heading", "The author has already cut",
             """Then we look at the manual itself. It has headings! First use, making coffee, milk foam, removing lime. The author has already thought about what belongs together. We only have to follow. Each chapter becomes one piece, and carries its heading in front. Removing lime: mix the powder, hold both buttons for five seconds, never use vinegar. There it is, the complete answer in one piece. The heading helps twice. The search knows what the piece is about, and so does the reader. Only if a chapter is very long, we cut it by sentences, and every part keeps the heading.""",
             dict(type="tree", nodes=[("m", "manual", "cold"), ("a", "First use", "ok"), ("b", "Milk foam", "ok"), ("c", "Removing lime", "hi"), ("d", "Guarantee", "ok")], edges=[("m", "a"), ("m", "b"), ("m", "c"), ("m", "d")]), "what belongs together stays together"),
        step("The exam", "An exam for scissors",
             """One question proves nothing, so we hold an exam. Six questions, and for each of them we know which words a complete answer needs. The ruler with one hundred letters does not manage a single one. With two hundred letters, it is three. Whole sentences bring four. And with the repeated sentence, which everybody recommends? Only two! It mixes the subjects even more. The headings win, with five of six. This does not mean that repeating is always bad. It means that advice from other people was made with other documents. Yours has to take its own exam.""",
             bars([("ruler, 100", 0, "bad", "0 of 6"), ("ruler, 200", 3, "hi", "3 of 6"), ("sentences", 4, "hi", "4 of 6"), ("repeated", 2, "bad", "2 of 6"), ("headings", 5, "ok", "5 of 6")], w=280, title="complete answers"), "the good advice was wrong here"),
        step("What is still missing", "Look at the one that is missing",
             """Which question went wrong? What do I do before the first coffee? The answer is in the chapter called first use. But the search finds: making coffee. Quite understandable, because the word coffee is all over it, and hardly appears in the right chapter. There are several ways out. You could fetch the two best pieces instead of one. Or combine the search by meaning with a search for words, which is coming soon in this chapter. And why not take the whole manual as one piece? For a few pages, that is a very good idea. For three hundred pages, it no longer fits.""",
             dict(type="grid", rows=[["First use", "the right one"], ["Making coffee", "found instead"]], marks={"0,0": "ok", "0,1": "ok", "1,0": "bad", "1,1": "bad"}), "the word coffee pulls it to the wrong chapter"),
        step("The exam", "What to remember",
             """To sum up. Before you can search in a document, it has to be cut, and that decides a great deal. A ruler tears answers apart. Whole sentences are better. The best place is where the author has already divided the text, and each piece keeps its heading. Collect some real questions, write down what a complete answer needs, and hold an exam. Do not believe any advice that you have not tried on your own documents, and this includes ours. And look at your pieces from time to time. It takes five minutes, and often it is a surprise.""",
             flow(("cut at headings", "cold"), ("hold an exam", "hi"), ("read the mistakes", "ok"), back="and improve"), "follow the author, and then measure"),
    ]
