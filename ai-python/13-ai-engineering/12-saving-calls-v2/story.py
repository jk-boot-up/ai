"""The story of a memory that survives the night."""

from course import bars, flow, step

TITLE = "Saving Calls"
SUBTITLE = "In the evening, the library switches off its computer. In the morning, it still knows every answer. And twenty people who ask at once are served with one single call."
ABOUT = """
Our memory by hand was in the program, and gone as soon as it was switched off. In practice, it has to survive a restart, it has to cope with a crowd, and it should notice when two questions mean the same.

Here, the answers go into a small database, and a real model compares the questions by meaning. You look for the point at which saving turns into misleading people, and build in a second look.
"""
WORDS = [("persistent cache", "a memory that is still there after a restart"), ("semantic cache", "also takes the answer to a question that means the same"), ("cache stampede", "many ask for the same new thing at the same moment"), ("threshold", "from which similarity on two questions count as the same"), ("false hit", "an answer to a different question")]
CODE = ["Shop", "Cache", "Cache.nearest", "Cache.ask", "really_the_same", "day", "crowd"]
CASES = [("Time, if exactly the same question is known", "O(log n)", "O(log n)", "O(log n)"), ("Time to look for a similar one among n", "O(n)", "O(n)", "O(n)"), ("Paid calls for k people who ask at once", "one", "one", "k, without waiting")]
NOTE = "The paid model is only a stand-in that counts. The comparison by meaning and the second look really come from two small open models, and are kept in the file answers.json."
BIGGER = "To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real models", "Without this step, you see the recorded answers. With it, small open models answer on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && ollama pull all-minilm && LIVE=1 ./run.sh")]
MISTAKES = [("Choosing the limit by feeling", "Collect pairs of real questions, and count the wrong answers for several limits"), ("Letting everybody ask at once", "If something new becomes popular, a hundred calls are made for one answer. Let the others wait."), ("Keeping private answers for everybody", "Each person needs their own memory for what concerns only them")]
USE = ["If the same questions come again and again, from many people"]
AVOID = ["If a wrong answer costs more than a hundred saved calls"]
EXERCISES = [("With a limit of 0.5, there are 13 calls for 24 questions, and 2 wrong answers. How many calls were saved?", "11."), ("Why do the other 19 people have to wait for a moment?", "Somebody is already fetching the answer. Whoever waits gets it for free."), ("Why does the second look cost nothing here?", "A small model at home does it. Only the large one has to be paid for.")]
SOURCES = ["Bang, *GPTCache: An Open-Source Semantic Cache for LLM Applications*, 2023; Vattani and others, *Optimal Probabilistic Cache Stampede Prevention*, 2015."]
HERO = 3


def steps():
    return [
        step("It survives the night", "It survives the night",
             """In the evening, somebody asks at the library: when are you open? The program asks the paid model, and remembers the answer. Then the light goes out, and the computer is switched off. In the version by hand, everything would now be forgotten, because the memory was only in the program. This time, we write each answer into a small database, which is one single file. In the morning, the computer starts again. The same question comes, and there is not one new call. Several programs can also share this file. What one of them has paid for, all of them
             know.""", flow(("in the evening: paid", "hi"), ("switched off", "dim"), ("in the morning: free", "ok"), box_w=155), "what is written down survives the night"),
        step("Twenty at the same moment", "Twenty at the same moment",
             """At nine o'clock, the doors open, and twenty people ask the same new question at the same moment. The memory does not know it yet. Without precautions, all twenty would send off a call, and pay twenty times for one answer. So we do it like a family that wants to know when dinner is ready. One goes into the kitchen and asks, and the others wait at the door. The first question sets off, and the program notes that somebody is on their way. Everybody else waits for a moment, and gets the same answer. Twenty people, and one single
             call.""", bars([("without waiting", 20, "bad", "20"), ("one goes, the others wait", 1, "ok", "1")], w=240, top=20, title="paid calls"), "one goes into the kitchen, and the others wait"),
        step("Alike by meaning", "Alike by meaning",
             """In the version by hand, we counted common words. That could not tell extend a book from return a book. Now a real model compares the meaning. When are you open, and, what are your opening hours? They have hardly a word in common, and still get zero point seven three. How can I extend a book, and, can I keep it for longer? Zero point six nine. And extending and returning? Zero point five five. That is lower, as it should be. But the distance is not large. It is like with twins. If you look closely, you can tell them apart, but you should not be in a
             hurry.""", bars([("open, opening hours", .73, "ok", "0.73"), ("extend, keep longer", .69, "ok", "0.69"), ("extend, return", .55, "bad", "0.55")], w=240, top=1, title="how alike"), "like twins: do not be in a hurry"),
        step("How strict should it be", "How strict should it be?",
             """From what point on do we say, that is the same question? Twenty-four people ask about six different things, each in their own words. If we are very strict, there are twenty-four calls, and nothing is saved. With a limit of zero point seven, it is nineteen, but one person gets a wrong answer. With zero point five, thirteen calls, and two wrong answers. That is much better than counting words, where every second one was misled. But two out of twenty-four is still a lot. If you ask how to extend your book, and are told where to return it, you will be
             annoyed.""", dict(type="grid", rows=[["24", "0"], ["19", "1"], ["16", "2"], ["13", "2"]], row_labels=["0.9", "0.7", "0.6", "0.5"], col_labels=["calls", "wrong"], cell_w=110, marks={"0,0": "bad", "0,1": "ok", "1,0": "hi", "1,1": "hi", "2,0": "hi", "2,1": "bad", "3,0": "ok", "3,1": "bad"}), "the more is saved, the more goes wrong"),
        step("Have a second look", "Have a second look",
             """Can we have both, few calls and no mistakes? We try a second look. If two questions seem similar, a small free model at home is asked: would both people be satisfied with the same answer? For extending and returning, it says no. Correct! With that, there is not one wrong answer left. But there are twenty-three calls again, out of twenty-four. Our little helper is so careful that it says no nearly every time. So we have saved almost nothing. That happens. An idea can sound good, and be useless in the end. Without counting, we would have been proud of
             it.""", bars([("limit 0.5", 13, "ok", "13 calls, 2 wrong"), ("with a second look", 23, "bad", "23 calls, 0 wrong")], w=210, top=24), "careful, but so careful that nothing is saved"),
        step("How strict should it be", "What to remember",
             """To sum up. Write the answers into a file, so that they survive a restart. If many people ask for the same new thing, send only one, and let the others wait. Both of these are always right, and never lead to a wrong answer. Comparing by meaning saves more, but there is a price. So count the wrong answers for several limits, with your own questions, before you decide. And if in doubt, be strict. A call costs a fraction of a cent, but a customer who has been misled costs more. One question is left in this chapter: when is it better to train a model
             yourself?""", flow(("keep it in a file", "ok"), ("one asks for all", "ok"), ("similar: count first", "hi"), box_w=155), "saving is good, as long as nobody is misled"),
    ]
