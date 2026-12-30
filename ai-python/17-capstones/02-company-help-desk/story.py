"""The story of a help desk, from a pile of papers to a service."""

from course import flow, step

TITLE = "A Help Desk for the Company"
SUBTITLE = "How many days of holiday do I get? The answer is in one of the papers. But in which one, and is it still true when the machine says it?"
ABOUT = """
Here, everything from three chapters comes together: cutting up papers, finding the right piece, answering with proof, taking an exam, and serving visitors over the network. Every part is small, and you have already built each of them.

A small bicycle company has six papers with rules. Its employees ask questions all day long. The desk answers in one sentence, shows where that stands, and says honestly when the papers do not contain it.
"""
WORDS = [("retrieval-augmented generation", "first find the right paper, and then answer with it"), ("hybrid search", "searching for equal words and for a similar meaning at once"), ("rank fusion", "making one list out of two"), ("proof", "a sentence that is really in the paper, letter by letter"), ("cache", "remembering what has already been answered")]
CODE = ["Desk", "Desk.find", "Desk.answer", "exam", "service"]
CASES = [("Time to search n pieces", "O(n)", "O(n)", "O(n)"), ("Calls of the model for one question", "none, if it is remembered", "one", "one"), ("Space for n pieces", "O(n)", "O(n)", "O(n)")]
NOTE = "With six papers, you could simply give all of them to the model. With six thousand, you cannot. The way of working is the same."
BIGGER = "To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real models", "Without this step, you see the recorded answers. With it, small open models answer on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && ollama pull all-minilm && LIVE=1 ./run.sh")]
MISTAKES = [("Starting with the model", "Start with the search. If the right piece is not found, the best model cannot help."), ("Showing answers without proof", "Then nobody can check them. Always name the paper and the sentence."), ("Trying out three questions, and going live", "Write an exam, with questions that nobody can answer as well")]
USE = ["Rules, manuals, minutes: wherever people keep on asking the same things"]
AVOID = ["If a wrong answer could hurt somebody, and nobody checks it"]
EXERCISES = [("Somebody asks about a stolen notebook. Why does the search for words fail?", "The paper says laptop, and lost. There is not a single word in common."), ("What happens if the model copies a sentence that is not in the paper?", "The program does not find it, and the desk says that it could not find anything."), ("The same question comes twice, once without a question mark. How often is the model asked?", "Once. The second answer comes from the memory.")]
SOURCES = ["Lewis and others, *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, 2020; Cormack, Clarke and Buettcher, *Reciprocal Rank Fusion*, 2009."]
HERO = 1


def steps():
    return [
        step("A pile of papers", "A pile of papers",
             """In a small company that builds bicycles, there are six papers with rules. Holidays, illness, travel, and so on. Nobody reads them, and everybody asks Ms Falk in the office. Twenty times a day! She would like to have some help. So first, we cut the papers into small pieces, two sentences each. The pieces overlap, like tiles on a roof. Why is that? Because one sentence often only makes sense together with the one before it. Ask him first, it says there. Ask whom? In this way, sixteen pieces are made, and each of them remembers which paper it comes
             from.""", flow(("6 papers", "cold"), ("16 pieces", "hi"), ("ready to be found", "ok"), box_w=135), "pieces that overlap, like tiles on a roof"),
        step("Two ways of searching", "Two ways of searching",
             """Somebody asks what error E forty-seven means. That is easy. We look for the piece in which exactly this sign occurs, and there it is, in the paper about bicycles. Then somebody asks: my notebook has been stolen, what now? In the paper, it says laptop, and lost. Not a single word is the same! The search for words brings something about holidays. The search by meaning, on the other hand, knows that a notebook is a laptop, and finds the right piece at once. So each of them can do something that the other one cannot. We let both of them search, and combine their
             lists.""", dict(type="grid", rows=[["bicycle", "holidays"], ["bicycle", "computers"], ["bicycle", "computers"]], row_labels=["by words", "by meaning", "both"], col_labels=["error E47", "stolen notebook"], cell_w=115, marks={"0,0": "ok", "0,1": "bad", "1,0": "ok", "1,1": "ok", "2,0": "ok", "2,1": "ok"}), "one knows the words, and the other one the meaning"),
        step("An answer with proof", "An answer with proof",
             """Now the model gets the best three pieces, and the question. When do I need a note from the doctor? It has to do two things. Copy the sentence in which that stands, and then answer. From the third day on, it says. And below it, you see the sentence from the paper. A simple program has looked it up, letter by letter. If the sentence were not there, the answer would never be shown to anybody. So nobody has to believe the machine. If you want to know for certain, you read the sentence yourself. Ms Falk liked that part
             best.""", flow(("three pieces", "cold"), ("copy the sentence", "hi"), ("look it up", "hi"), ("answer", "ok"), box_w=120), "nobody has to believe the machine"),
        step("Knowing when to stop", "Knowing when to stop",
             """What will my salary be next year? Nobody has written that down, for good reasons. Many assistants would now make up something friendly. Ours searches, finds three pieces that do not fit, and the model cannot copy any sentence that would help. So it says: I could not find that in our papers, please ask Ms Falk in the office. That is not a failure. It is one of the most valuable answers that there are. A new colleague who says, I do not know, but I know who does, is somebody you like to work
             with.""", flow(("search", "cold"), ("no proof", "bad"), ("ask Ms Falk", "ok"), box_w=135), "I do not know, but I know who does"),
        step("The exam", "The exam",
             """Before the desk may start, it has to take an exam. Eight questions have an answer in the papers, and three do not. We compare the three ways of searching. With words only, all eight are right, but it kept quiet only once, and made something up for the other two. With meaning only, it always keeps quiet when it should, but it gets only five right. With both together, seven are right, and it never makes anything up. That is not perfect. When somebody had forgotten a password, it copied the sentence next to the right one. But now we know that, and can work on
             it.""", dict(type="grid", rows=[["8 of 8", "1 of 3"], ["5 of 8", "3 of 3"], ["7 of 8", "3 of 3"]], row_labels=["by words", "by meaning", "both"], col_labels=["right", "kept quiet"], cell_w=110, marks={"0,0": "ok", "0,1": "bad", "1,0": "bad", "1,1": "ok", "2,0": "ok", "2,1": "ok"}), "both together: hardly a mistake, and nothing made up"),
        step("At your service", "At your service",
             """Now it goes into service. Any program in the company can send it a question, a telephone just as well as the page on the intranet. How expensive may my hotel be? A hundred and twenty euros a night. A minute later, a colleague asks the same thing, only without a capital letter and without a question mark. The desk remembers, and the model does not have to work again. And somebody just sends a question mark. That is turned away at the door. Everything runs on one small computer, and no paper ever leaves the building. For many companies, that is the most important point of
             all.""", flow(("a question", "cold"), ("asked before?", "hi"), ("answer at once", "ok"), box_w=140), "no paper ever leaves the building"),
        step("The exam", "What to remember",
             """To sum up. A help desk consists of small parts that you all know. Cut up the papers, and search in two ways. Let the model answer only with proof, and let a program check it. Let it say that it does not know. Write an exam, also with questions that have no answer, and only then open the door. And remember what has been asked before. The desk knows one place where everything stands. But what if the papers contradict each other, and somebody has to go through all of them, and compare? For that, we need an agent that does
             research.""", flow(("find", "cold"), ("prove", "hi"), ("examine", "hi"), ("serve", "ok"), box_w=115), "find it, prove it, examine it, and serve it"),
    ]
