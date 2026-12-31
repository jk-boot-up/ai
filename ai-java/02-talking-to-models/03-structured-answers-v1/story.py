"""The story of a workshop whose invoices arrive as chatty mails."""

from course import flow, step

TITLE = "Structured Answers"
SUBTITLE = "An invoice arrives as a friendly mail. The model fills in a form, Java makes a record of it, and then Java does not believe a word."
ABOUT = """
Programs cannot work with chat. They need fields: a seller, a date, a price. Modern models can be forced to fill in a form, a so called schema, and then every answer has the right shape.

But the right shape is not the right content. Here, a small model invents a date and a whole line, in perfect form. A few plain checks in Java notice it.
"""
WORDS = [("structured output", "the model may only write what fits the form"), ("schema", "the form: which fields there are, and of which kind"), ("record", "a Java class that only holds data"), ("parsing", "making an object out of a text"), ("validation", "checking whether the content can be true")]
CODE = ["Reader.ask", "Invoice.problems"]
CASES = [("Shape of the answer", "always right, with a form", "mostly right, by asking nicely", "a friendly chat, without a form"), ("Content", "right", "right if it is in the text", "invented, if something is missing"), ("Checking n lines", "O(n)", "O(n)", "O(n)")]
NOTE = "The simple rival is a regular expression. For one seller who always writes the same, it is faster, cheaper and never invents. With the tenth seller, it falls apart."
MISTAKES = [("Trusting an answer because it has the right shape", "The form guarantees the fields, not the truth"), ("An example value in the instructions", "The model copied our example date into the invoice. Describe the form, and do not fill it in"), ("Money as double", "Zero point one plus zero point two is not exactly zero point three. Use BigDecimal"), ("Forcing a field that may be missing", "Then the model has to invent something. Allow null")]
USE = ["Mails, notes and scans that have to become data"]
AVOID = ["Files that already have a structure: read those with an ordinary program"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to ask the real model yourself, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB.", "ollama pull qwen3:1.7b\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("Which check would notice that three chairs have become four?", "The sum: four times 45.50 plus 210 is not 346.50."), ("Which mistake would none of our checks notice?", "A wrong name of the seller, for example. One could check whether it appears in the text."), ("Take the example date out of the instructions, and run it with LIVE=1. What changes?", "Try it. Each small change can also change other answers, so look at all three mails.")]
SOURCES = ["The mails are invented. The model is Qwen3, run by Ollama, whose format option takes a JSON schema. Its answers are quoted as they came."]
HERO = 2


def steps():
    return [
        step("The mail", "An invoice in a friendly mail",
             """You have a small workshop, and invoices arrive as mails. Hello, thank you for your order. You get three wooden chairs for forty-five fifty each, and one table for two hundred and ten. Please pay three hundred and forty-six fifty. A person understands this at once. But your bookkeeping program wants fields. Seller, date, items, prices, total. Until now, somebody types this in every evening. Every seller writes a little differently, so a fixed pattern soon fails. Could a language model do the typing?""",
             flow(("a friendly mail", "cold"), ("?", "hi"), ("fields for the books", "ok")), "people write text, programs need fields"),
        step("Just asking", "Asking nicely",
             """We simply ask. Read the invoice out of the mail. And we get: sure! Here is the invoice from the workshop. Then a line, bold headings, and a list with the chairs. Everything is right, and for a person it even looks pretty. But our program can do nothing with it. Where does the price begin? And look closely: the model has written dollars. There was no currency in the mail at all. Tomorrow, with the next mail, it will look a little different again. We do not want a nice letter. We want a form that has been filled in.""",
             dict(type="grid", rows=[["Sure! Here is the invoice"], ["three chairs, in dollars"], ["a table"]], marks={"0,0": "bad", "0,1": "bad", "1,0": "bad", "2,0": "hi"}), "pretty, but useless for a program"),
        step("With a form", "A form to fill in",
             """So we give it a form. It says: there is a seller, and that is a text. There is a list of items, each with a name, a whole number, and a price. And there is a total. This is called a schema. Now something clever happens. At each step, the model may only choose word pieces that fit the form. Where a number belongs, it cannot write a word, even if it wanted to. Out comes clean JSON, every time. Java makes a record of it in one line, and the three chairs are now three real objects. That was the hard part, wasn't it?""",
             dict(type="tree", nodes=[("i", "Invoice", "hi"), ("s", "seller: text", "cold"), ("d", "date", "cold"), ("l", "items: a list", "cold"), ("t", "total: number", "cold")], edges=[("i", "s"), ("i", "d"), ("i", "l"), ("i", "t")]), "it can only write what fits the form"),
        step("Checking", "Java does not believe a word",
             """No, the hard part comes now. Two more mails arrive. We let Java check each invoice. Do the items really add up to the total? Is the price somewhere in the mail? The workshop is fine, and goes into the books. At the bakery, the rolls and the bread make twenty-four eighty. But the total says twenty-eight forty. Who is wrong here? This time it is not the model! The bakery itself has swapped two digits. The model has read it correctly, and the check has saved you some money. A person will write to the bakery.""",
             dict(type="grid", rows=[["346.50", "346.50", "into the books"], ["24.80", "28.40", "to a person"]], row_labels=["Oak Workshop", "Bakery"], col_labels=["items", "total", ""], marks={"0,2": "ok", "1,0": "bad", "1,1": "bad", "1,2": "hi"}), "a sum is quickly checked"),
        step("The other two", "Invented, and in perfect form",
             """The third mail comes from the garden shop. Five bags of soil, and no date anywhere. What does the model do? It writes: the thirty-first of January. Where does it get that from? From us! In the instructions, we had shown what a date looks like, with exactly this example. It simply copied it. And because it was in full swing, it added seven more bags of soil. Everything is in perfect form. No program would complain. If you only look at the shape, then you now pay for twelve bags.""",
             dict(type="grid", rows=[["no date", "31 January"], ["5 bags", "5 bags, and 7 more"], ["39.50", "39.50"]], row_labels=["date", "soil", "total"], col_labels=["in the mail", "on the form"], marks={"0,1": "bad", "1,1": "bad", "2,1": "ok"}), "the right shape, and the wrong content"),
        step("Checking", "Two questions catch it",
             """But our checks have noticed it, twice. The year is not in the text at all. And the items make ninety-four eighty, although the total says thirty-nine fifty. So this invoice also goes to a person. Notice how simple these checks are. No artificial intelligence, only a little addition, and a search in the text. Is what you claim written there? That is one of the most useful questions that you can ask a model. And money is calculated by Java, with exact decimal numbers. Never let a language model do sums if a computer is standing right next to it.""",
             flow(("the model reads", "cold"), ("Java checks", "hi"), ("into the books", "ok")), "the model reads, and Java calculates"),
        step("With a form", "What to remember",
             """To sum up. For a program, you need fields and not chat. Give the model a form, and it can only write what fits. Java turns that into a record. Allow a field to stay empty, or something will be invented for it. Put no example values into your instructions, because they like to come back. And then check. Does the sum match, and is it written in the text? What fails goes to a person. The form takes care of the shape. For the truth, you have to take care yourself.""",
             flow(("a form", "cold"), ("a record", "hi"), ("a check", "ok"), ("or a person", "hi")), "the shape is guaranteed, the truth is not"),
    ]
