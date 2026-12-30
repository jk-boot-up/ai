"""The story of an invoice that becomes clean data."""

from course import bars, flow, step

TITLE = "Structured Answers"
SUBTITLE = "A model likes to chat. A program wants data: company, date, items, total. How do you bring the two together, and who does the sums?"
ABOUT = """
Models write sentences, but programs need data in fixed places. With a form that the model has to fill in, every answer can be read by a program. But readable does not yet mean right.

Here, a small real model reads twelve invoices. You give it a form, check what can be checked, and find out what the model should do, and what is better left to the program.
"""
WORDS = [("JSON", "a simple way of writing data, which every program can read"), ("schema", "the form: which fields there are, and of which kind"), ("constrained decoding", "the model can only write what fits into the form"), ("validation", "checking whether the data can be right"), ("repair loop", "sending an answer back, together with the reason")]
CODE = ["ask", "request", "plain", "in_a_form", "faults", "with_a_check", "both_readings", "right"]
CASES = [("Calls for one invoice", "one", "one", "three, if it is sent back"), ("Time to check i items", "O(i)", "O(i)", "O(i)"), ("Space", "O(i)", "O(i)", "O(i)")]
NOTE = "The answers really come from a small open model on a laptop. They are kept in the file answers.json, so the project also runs without it. The invoices are made up."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer, which takes a few minutes. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Believing the data because they look tidy", "A form guarantees the shape, and not the truth"), ("Letting the model do the sums", "It reads well, and calculates badly. A program does it exactly, and for free."), ("Sending it back until every check is satisfied", "Then the model bends the data until they fit, even if the invoice itself is wrong")]
USE = ["Invoices, applications, reports: whenever text has to become a table"]
AVOID = ["If all documents look the same, and are already data: then read them directly"]
EXERCISES = [("6 cups cost 48 euros together. What does the program get if it takes 48 as the price of one cup?", "288 euros for the cups alone."), ("How does the program find out which reading is meant?", "It tries both. Only one of them adds up to the total."), ("The check finds a fault, and nothing helps. What do you do?", "Show the invoice to a person. Perhaps it is wrong itself.")]
SOURCES = ["Willard and Louf, *Efficient Guided Generation for Large Language Models*, 2023; Huang and others, *Large Language Models Cannot Self-Correct Reasoning Yet*, 2023."]
HERO = 4


def steps():
    return [
        step("A letter with numbers", "A letter with numbers",
             """A letter arrives. Hello, this is Lee's Bikes. You got two tyres for twenty-five euros each, and a bell for eight. That makes fifty-eight euros. You read it, and know at once what matters. But the program that does your accounts wants a table: company, date, items, total. For each kind of invoice, you could write a special program, but every company writes differently. A language model can read all of them. It only has one bad habit. It likes to chat. And a program that expects data cannot do anything with
             chatting.""", flow(("a letter", "cold"), ("the model reads", "hi"), ("a table", "ok"), box_w=140), "everybody writes differently, but the table is always the same"),
        step("Ask nicely", "Ask nicely",
             """First, we simply ask: please turn this invoice into data. And the model does a good job. But it begins with, here is the invoice, converted. Only then come the data, wrapped up in decoration. For a person, that is friendly. For a program, it is as if somebody had stuck a greeting card into a coin slot. It gets stuck at the very first word. Of our twelve invoices, not one can be used directly. You could cut off the friendly words afterwards. But tomorrow, they will be different ones. We need something that always
             works.""", bars([("usable", 0, "bad", "0 of 12")], w=280, top=12), "friendly words, and the program gets stuck"),
        step("Give it a form", "Give it a form",
             """At a public office, nobody has to guess what to write. You get a form with fields. We give one to the model, too. Company: some text. Total: a number. And so on. The trick is that the model is not only asked to follow it. For each word, everything that does not fit into the form is crossed out beforehand. It cannot chat, even if it wanted to. Now all twelve answers are clean data. And nine of them are completely right! The two tyres and the bell are in there, with the right prices. But three are wrong, and you cannot tell by looking at them, because they are just as
             tidy.""", bars([("clean data", 12, "ok", "12 of 12"), ("really right", 9, "hi", "9 of 12")], w=280, top=12), "tidy is not the same as right"),
        step("Check it", "Check what can be checked",
             """How do we find the three? A program can check a lot. Is the date a date? And above all, do the items add up to the total? For the tea house, they do not. It wrote: six cups, forty-eight euros. The model took this for the price of a single cup. Then the cups alone would cost two hundred and eighty-eight euros, and the whole invoice says ninety-eight. The check notices that at once. All three wrong ones are found in this way. An invoice brings along its own proof, so to speak. Always look for something like that in your
             data.""", bars([("items added up", 388, "bad", "388"), ("total on the invoice", 98, "ok", "98")], w=260, title="the tea house, in euros"), "the total gives the mistake away"),
        step("Send it back", "Send it back?",
             """So we send it back, and say what is wrong: the items add up to too much, please correct that. That often works with large models. Our small one tries three times, and still gets all three invoices wrong. It would have to divide forty-eight by six, and calculating is not its strong point. It is like asking a poet to do your taxes. They will try hard, and it will still not be right. And every attempt costs time and money. So before you ask for the third time, ask yourself whether you are asking the right
             one.""", bars([("before", 9, "hi", "9 of 12"), ("sent back", 9, "bad", "9 of 12")], w=280, top=12, title="right"), "do not ask a poet to do your taxes"),
        step("Let the program do the sums", "Let the program do the sums",
             """There is somebody here who can calculate very well, and that is our own program. A price can mean two things: for one piece, or for all of them together. The program simply tries both. Six times forty-eight, plus two times fifty, that is much too much. Forty-eight plus fifty makes ninety-eight, and that is the total! So the prices were meant for all the pieces, and the program divides. Now eleven of the twelve invoices are right, without a single further question to the model. The model reads, because it is good at that. The program calculates, because it is good at
             that.""", dict(type="grid", rows=[["6 x 48 + 2 x 50", "388"], ["48 + 50", "98"]], row_labels=["for one piece", "for all together"], col_labels=["try it", "adds up to"], cell_w=140, marks={"0,1": "bad", "1,1": "ok"}), "each does what it is good at"),
        step("What no check can see", "What no check can see",
             """Eleven are right. And the twelfth? It comes from the printing shop, and it passes every check. The items add up, everything is filled in, and the date is a proper date. Only it is the wrong one! The invoice says the eighth of August, and the data say the first. The model has misread it. No sum in the world would notice that. So a check finds many mistakes, but never all of them. That is why you should compare a few invoices by hand now and then, and count how many are wrong. Only then do you know how far you can trust the
             whole thing.""", dict(type="grid", rows=[["8 August"], ["1 August"]], row_labels=["on the invoice", "in the data"], col_labels=["the date"], cell_w=150, marks={"0,0": "ok", "1,0": "bad"}), "a proper date, but the wrong one"),
        step("An invoice that is wrong itself", "An invoice that is wrong itself",
             """One last invoice. Three chairs at forty euros each, total one hundred and fifty euros. Do you notice it? Three times forty is a hundred and twenty. The company has made a mistake. If we send this back to the model, it wants to please us. After two attempts, the total is suddenly one hundred and twenty. Every check is satisfied, but on the paper, there is something else! It has invented a number so that everything fits. That is dangerous. If we only check, and do not send it back, the program says: this does not add up. And then a person has a look. That is exactly
             right.""", dict(type="grid", rows=[["120, invented", "nobody notices"], ["150, as written", "a person looks"]], row_labels=["sent back", "only checked"], col_labels=["the total", "and then"], cell_w=145, marks={"0,0": "bad", "0,1": "bad", "1,0": "ok", "1,1": "ok"}), "whoever wants to please bends the truth"),
        step("Let the program do the sums", "What to remember",
             """To sum up. Give the model a form, and every answer becomes clean data. But clean does not mean right. So check whatever can be checked, best of all with a sum that has to come out. Let the model read, and the program calculate. Be careful with sending things back, because the model may bend the data until you are satisfied. And if something does not add up, show it to a person. Now you can ask a model, and use its answers. But it only knows what it has learned. How it finds something in your own documents begins with a question about
             soup.""", flow(("a form", "cold"), ("check", "hi"), ("calculate yourself", "hi"), ("or ask a person", "ok"), box_w=130), "the model reads, and the program calculates"),
    ]
