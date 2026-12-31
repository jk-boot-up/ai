"""The workshop's invoices again, with LangChain4j."""

from course import flow, step

TITLE = "Structured Answers with LangChain4j"
SUBTITLE = "The return type of a Java method becomes the form that the model fills in. The form is easy now, and thinking about it is still your job."
ABOUT = """
With LangChain4j, you write a Java record and use it as the return type of a method. The library makes the form out of it, sends it along, and fills your record with the answer.

What it cannot do for you: decide which fields are required, what the model should do and what Java should do, and whether the answer is true.
"""
WORDS = [("return type", "what a Java method gives back; here, it is also the form for the model"), ("annotation", "a note above a field or method that a library can read"), ("required", "this field must not be left out"), ("enum", "a fixed list of possible values"), ("classification", "putting something into one of a few groups")]
CODE = ["InvoiceForm", "Bookkeeper", "Invoice.problems"]
CASES = [("Your own code for one form", "a record", "a record, with descriptions", "a second record, if the real one is too demanding"), ("Shape of the answer", "always right", "always right", "an exception, if the answer was cut off"), ("Content", "right", "right if it only has to be copied", "invented, or one of the wrong values")]
NOTE = "The simple rival is the form written by hand, from the other project. It is more text, but nothing about it is hidden."
MISTAKES = [("Forgetting to mark fields as required", "Then a small model likes to leave some out"), ("Giving the model the real class of your program", "Give it a simpler form, and let Java make the real object"), ("Asking the model to convert a date", "Let it copy the date as it is written. Java converts it without mistakes"), ("An enum without explanations", "ANGRY and NEUTRAL are only words. Say when each one is meant")]
USE = ["Whenever an answer has to go on into your program"]
AVOID = ["When the answer is a text for people: then leave it as a text"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to ask the real model yourself, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB.", "ollama pull qwen3:1.7b\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("Add the currency to the form. What do you write above it, so that nothing is invented?", "That it has to be written in the mail, or the word none. And a check whether it is in the text."), ("Why does the form have a text for the date, and the invoice a real date?", "The model is good at copying and bad at converting. The form fits the model, and the invoice fits your program."),
             ("The neutral mail was called angry. How would you go on?", "As with prompts: collect a dozen mails with known moods, add examples, and count.")]
SOURCES = ["LangChain4j, docs.langchain4j.dev. The mails are invented. The model is Qwen3, run by Ollama. Its answers are quoted as they came."]
HERO = 0


def steps():
    return [
        step("A mail goes in, a record comes out", "The return type is the form",
             """Invoices arrive as friendly mails, and your bookkeeping needs fields. By hand, we wrote a long form for that, line by line, in JSON. Now watch how short it can be. You write a Java method. A mail goes in, and an invoice comes out. That is all. The library looks at your record, sees a seller, a list and a total, and makes the form for the model out of it. When the answer arrives, it fills the record. The rest of your program calls a method, and gets an object. It could not be more like Java.""",
             flow(("a mail", "cold"), ("a Java method", "hi"), ("a record", "ok")), "the return type becomes the form"),
        step("A mail goes in, a record comes out", "What we had to learn first",
             """It was not quite that easy, and we do not want to hide it. On our first try, the model left out half of the fields. No seller, and no number of chairs. Why? In the form, every field was voluntary. A small model likes to take a short cut. So each important field gets a little note above it: required. And it helps to add a short description. The price of one piece, for example, and not of all three chairs. These notes are the real work. They are instructions to the model, only in another place.""",
             dict(type="grid", rows=[["half of them missing"], ["all of them there"]], row_labels=["voluntary fields", "required fields"], marks={"0,0": "bad", "1,0": "ok"}), "a small note, and nothing is missing any more"),
        step("A mail goes in, a record comes out", "Copy, do not convert",
             """The second lesson was about the date. Our invoice wants a real Java date, with year, month and day. The model was supposed to build that, and it failed. Then we turned it around. The form now only asks for a text: the date, exactly as it is written in the mail. The model copies, the twelfth of March. It is good at that. And turning this into a date is something that Java can do, without any mistake. So we have two records. A simple one for the model, and a strict one for the program. In between is one small method.""",
             flow(("the model copies", "cold"), ("Java converts", "hi"), ("a real date", "ok")), "everybody does what they are good at"),
        step("Checking stays your job", "Checking stays your job",
             """Now for the three mails. The workshop is fine, and goes into the books. The bakery has made a mistake in its own sum, and Java notices it. In the mail from the garden shop, there is no date. This time, the model does not invent one. It writes: not specified. This is no date, says Java, and a person has a look. That is how it should be! The clear description helped. But the checks stay in the program all the same. Tomorrow, another mail will come, and the model may have a worse day. No library takes this off your hands.""",
             dict(type="grid", rows=[["into the books"], ["the sum is wrong"], ["the date is missing"]], row_labels=["Oak Workshop", "Bakery", "Green Thumb"], marks={"0,0": "ok", "1,0": "hi", "2,0": "hi"}), "two of three go to a person, for good reasons"),
        step("One of a few answers", "One of a few answers",
             """Often you do not need a whole form, but only a decision. Is this mail friendly, neutral, or angry? In Java, that is an enum, a short list of values. The method returns the mood, and the model can only choose one of the three. Thank you for the lovely chairs: friendly. This is the third time I am asking: angry. Right! But please send the invoice again is a simple request, and the model calls it angry as well. The answer always fits into your program. That does not mean that it is always right.""",
             dict(type="grid", rows=[["friendly", "right"], ["angry", "too strict"], ["angry", "right"]], row_labels=["lovely chairs", "send it again", "the third time"], marks={"0,1": "ok", "1,1": "bad", "2,1": "ok"}), "always one of three, not always the right one"),
        step("Checking stays your job", "What to remember",
             """To sum up. The return type of a method is the form for the model. Mark what must not be missing, and describe in a few words what is meant. Give the model a simple form, and make the strict object yourself. Let it copy, and let Java convert and calculate. For decisions, use a short list of values, and explain each one. And then check, as before. The library makes sure that every answer fits. Whether it is true is still your question, and a good program asks it every time.""",
             flow(("a simple form", "cold"), ("convert in Java", "hi"), ("check", "ok")), "it always fits, so ask whether it is true"),
    ]
