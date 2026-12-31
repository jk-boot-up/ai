"""The story of three candidates who apply for the job of sorting letters."""

from course import bars, flow, step

TITLE = "Choosing a Model"
SUBTITLE = "A word list, a tiny model and a language model apply for the same job. All take the same exam, and the biggest one does not win."
ABOUT = """
Which model should you take? The honest answer is: the smallest one that does your job. To know which one that is, you need an exam with your own tasks, and not a table from the internet.

Here, three very different candidates sort letters to an online shop. They are compared by quality, by time and by size. And two of them can also work together.
"""
WORDS = [("benchmark", "an exam for models, always with the same tasks"), ("embedding model", "a small model that only puts texts on a map of meanings"), ("latency", "how long you wait for an answer"), ("cascade", "the small one answers first, and passes on what it is unsure about"), ("confidence", "how sure a model is; it can be sure and wrong")]
CODE = ["NearestExample.sort", "SmallFirst.sort"]
CASES = [("Time for one letter", "the word list: practically none", "the tiny model: about 17 thousandths of a second", "the language model: about a quarter of a second"), ("With n examples", "O(1), for the word list", "O(n), for the nearest example", "O(n) word pieces, in every prompt"), ("Right, of twelve", "11", "10", "9")]
NOTE = "The simple rival is the word list. It got nine of twelve, so everything else has to be clearly better than that to be worth the trouble."
MISTAKES = [("Taking the biggest model to be on the safe side", "For this job, it was slower, bigger and not better"), ("Trusting somebody else's exam", "Their tasks are not your tasks. A dozen of your own letters say more"), ("Seeing a winner in one letter of difference", "Eleven and ten of twelve is nearly a draw. Before a big decision, take a hundred or more"), ("Forgetting the other questions", "May the data leave the house, what is the licence, who runs it?")]
USE = ["Before each new project with a model", "Whenever a new model comes out: repeat the exam"]
AVOID = ["When a rule already solves the job completely"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to ask the real model yourself, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB.", "ollama pull qwen3:1.7b\nollama pull all-minilm\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("For which job would the tiny model fail completely?", "For everything where text has to be written. It only knows places on a map."), ("Letters now arrive in Spanish, too. What do you do first?", "Put Spanish letters into the exam, and repeat it. The tiny model has mostly learned English."),
             ("With a stricter limit, the two together became worse. Why?", "More letters were passed on to a model that is not better at this job. Passing on only helps if the other one knows more.")]
SOURCES = ["The letters are invented. The small model is all-MiniLM, and the language model is Qwen3 with 1.7 billion numbers, both run by Ollama. The times were measured once, on a computer with 8 GB, and will be different on yours."]
HERO = 1


def steps():
    return [
        step("The exam", "Three candidates",
             """Your online shop is looking for somebody to sort the letters: delivery, damage, bill, or question. Three candidates apply. The first is a word list. If the letter says broken, it is damage. Simple as that. The second is a tiny model that cannot speak at all. It only puts sentences on a map of meanings. Then it looks for the nearest solved example, and takes its department. The third is a language model that can write whole letters itself. Whom would you hire? Most people point to the third one at once. Let us rather have an exam.""",
             dict(type="grid", rows=[["looks for words"], ["finds the nearest example"], ["reads and writes"]], row_labels=["word list", "tiny model", "language model"], marks={"0,0": "cold", "1,0": "hi", "2,0": "ok"}), "who gets the job?"),
        step("The exam", "The same exam for everybody",
             """All of them get the same eight solved examples, or their own words, to prepare. Then come twelve letters that nobody has seen before. The word list gets nine. Respect! That is the mark that the others have to beat. The language model gets ten. And the tiny model, which cannot speak a word? Eleven! Of course, one letter more or less is not a big difference. With twelve letters, that may be luck. But one thing is certain. The big one is not clearly better at this job, and most people would have bet on it.""",
             bars([("word list", 9, "cold", "9 of 12"), ("tiny model", 11, "ok", "11 of 12"), ("language model", 10, "hi", "10 of 12")], w=290, title="in the right department"), "the biggest one does not win"),
        step("What they need", "What do they cost?",
             """Now we ask about the salary. The word list needs practically nothing. The tiny model takes about seventeen thousandths of a second for a letter. The language model needs about a quarter of a second, so fifteen times as long. And then the size. The tiny one has forty-five megabytes, like a few photos. The big one has thirty times as much. On your computer, that is still fine. But if a million letters arrive, or if you have to pay for each call, then this difference suddenly becomes the most important one.""",
             bars([("tiny model", 17, "ok", "17 ms, 45 MB"), ("language model", 260, "bad", "260 ms, 1359 MB")], w=200, title="for one letter"), "fifteen times as long, thirty times as big"),
        step("What the small one is unsure about", "It knows when it is unsure",
             """The tiny model has another nice quality. We can see how sure it is. How far is the best department ahead of the next one? With the cracked cup, it is far ahead. With the lamp for the bathroom, it is almost a tie, and that is exactly where it is wrong. So doubt is a useful signal! But be careful. With the wobbly table, it was just as unsure, and was right all the same. Being unsure does not mean being wrong. It only means: here, it would be worth asking somebody else.""",
             bars([("cracked cup", 33, "ok", "0.33, right"), ("wobbly table", 7, "hi", "0.07, right"), ("bathroom lamp", 6, "bad", "0.06, wrong")], w=280, title="how far ahead"), "doubt is a signal, and not a verdict"),
        step("The small one first", "The small one first",
             """That leads to an idea that is used a lot. The small one answers everything that it is sure about. Only the doubtful letters go to the big one. That is fast and cheap for most of them, and careful for the rest. We try it out. Four letters are passed on, and the result is eleven. The same as before! And if we pass on even more, it gets worse, only ten. Why? Because the big one is not better at this job. Asking a second person only helps if that person knows more. A nice idea is not enough, you have to measure it.""",
             dict(type="grid", rows=[["0", "11 of 12"], ["4", "11 of 12"], ["8", "10 of 12"]], row_labels=["almost never", "in doubt", "very often"], col_labels=["passed on", "right"], marks={"0,1": "ok", "1,1": "ok", "2,1": "bad"}), "passing on only helps if the other one knows more"),
        step("What they need", "The questions that are not in the exam",
             """Quality, time and size can be measured. But there are more questions, and they often decide. May these letters leave your house at all? If not, the model has to run on your own computer. Which languages do your customers write in? What does the licence allow? And what happens if the provider switches the model off next year? If the rest of your program only knows a small Java interface, then changing is easy. All three of our candidates sit behind the same interface. Exchanging one for another takes a single line.""",
             dict(type="grid", rows=[["may it leave the house?"], ["which ones do we need?"], ["one line, or a month?"]], row_labels=["the data", "languages", "changing"], marks={"0,0": "bad", "1,0": "hi", "2,0": "ok"}), "some questions are not answered by any number"),
        step("The exam", "What to remember",
             """To sum up. Do not begin with the biggest model, begin with an exam. Take your own tasks, and letters that no candidate knows. Let something very simple take part, too, because it is the mark to beat. Compare quality, time and size, and do not make too much of a small lead. A small model that knows its doubts can work together with a big one, but only if the big one is really better. And put everything behind one Java interface. Then you can simply repeat the exam when the next model comes along.""",
             flow(("your own exam", "cold"), ("the simplest first", "hi"), ("the smallest that is good enough", "ok")), "the smallest one that does the job"),
    ]
