"""The garden shop again, with LangChain4j."""

from course import flow, step

TITLE = "Tool Use with LangChain4j"
SUBTITLE = "A note above a Java method is enough, and the model may ask for it. This time there is a tool for the whole bill, and the total is right."
ABOUT = """
By hand, each tool needed a description, a check and a call. LangChain4j makes all of this from a note above an ordinary Java method.

That leaves time for the more important question: which tools should there be? A better tool solves the problem on which the model had failed before, the sum at the end.
"""
WORDS = [("@Tool", "the note above a method that the model may ask for"), ("tool specification", "the description that the library makes from it"), ("enum", "a fixed list of values, in Java a type of its own"), ("round trip", "a wish and its result, once there and back"), ("compiler flag", "a setting for the Java compiler, here to keep the names of parameters")]
CODE = ["ShopTools.bill", "ShopTools.count", "Helper"]
CASES = [("Round trips for one question", "none, if no tool is needed", "one", "four, then the library stops it"), ("Your own code for a tool", "one note", "a note, and a list of values", "a small record for complicated input"), ("The total", "right, because Java adds up", "right", "wrong, if you only offer single prices")]
NOTE = "The simple rival is the plain Java form. It has about a hundred lines, and shows you every message. With two tools, you can live with it. With twenty, you want the library."
MISTAKES = [("Parameters called arg0", "Java forgets their names when compiling. Switch on the flag for it, or write the name in a note"), ("A limit that is too short", "The thinking counts as well. Ours once used up everything, and the answer was empty"), ("No limit for the round trips", "A model that keeps asking would run for ever. Set a maximum"), ("Too many tools at once", "With twenty of them, a small model gets confused. Offer only the ones that fit")]
USE = ["Java applications whose methods already exist", "Several tools, or input with lists"]
AVOID = ["Tools that change something important, without a person who agrees"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to ask questions of your own, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB. With thinking, one answer takes about ten seconds on a computer with 8 GB.", "ollama pull qwen3:1.7b\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question or a tool. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("Add a tool that says when a sold-out article will be back. What do you need?", "A method in the stock, and a method with a note in the class with the tools. Nothing else has to change."), ("Why is the list of articles an enum, and what happens when the shop gets new articles every day?", "So the model can only choose what exists. With articles that change, the list has to be built while the program runs, or the tool answers with the known names."),
             ("Why is there a test with a model that never stops?", "Because it happens. The test makes sure that the limit really works.")]
SOURCES = ["LangChain4j, docs.langchain4j.dev. The shop is invented. The model is Qwen3 with 1.7 billion numbers, run by Ollama. Its wishes and answers are quoted as they came."]
HERO = 2


def steps():
    return [
        step("A note above the method", "A note is enough",
             """In the garden shop, the model may ask for the methods of our Java program. By hand, we wrote a description for each of them, a check, and the call. Now a library takes that off our hands. We write a note above an ordinary method: how many pieces of an article are in the shop. That is all. The library reads the note and the parameters, makes the description for the model, and calls the method when it is asked for. It is almost as if the model could suddenly speak Java. But only the methods with such a note are open to it, and nothing else.""",
             flow(("a Java method", "cold"), ("a note above it", "hi"), ("a tool", "ok")), "only what has a note is open"),
        step("A note above the method", "The parameter without a name",
             """At first, there was a funny mistake. The model read that the tool had a parameter called arg zero. What is that supposed to be? An article? A number? It had to guess. Java normally forgets the names of parameters when it compiles, because the computer does not need them. But our reader does! One small setting in the build file, and the names are kept. Then it says: article. And we make the articles a fixed list, as a Java enum. So the model can only choose what really exists. Good names are not only for people any more.""",
             dict(type="grid", rows=[["arg0", "what is that?"], ["article", "rake, spade, ..."]], row_labels=["before", "after"], marks={"0,0": "bad", "0,1": "bad", "1,0": "ok", "1,1": "ok"}), "the model reads your names"),
        step("The model asks, and Java answers", "A tool for the whole bill",
             """Do you remember the three rakes and the two wheelbarrows? The model had got both prices from Java, and then named a wrong total. We could now write into the rules: please add up carefully. That would be like telling somebody who cannot swim to swim carefully. We rather build a better tool. It takes a whole shopping list, and returns the bill with the total. The model only has to fill in the list. Three rakes, two wheelbarrows. Java adds up, and the answer is two hundred and thirteen euros fifty. Right! And it has only been asked once.""",
             dict(type="grid", rows=[["two prices", "158.00"], ["the whole bill", "213.50"]], row_labels=["before", "now"], col_labels=["the tool gives", "the model says"], marks={"0,1": "bad", "1,1": "ok"}), "do not ask for care, build a better tool"),
        step("The model asks, and Java answers", "Think about tasks, not about methods",
             """There is an idea behind this that is worth more than any library. Most people simply give the model all the methods they already have. Get price, get name, get number. And then the model has to put the small pieces together, and that is where it makes its mistakes. Ask yourself instead: what does the customer want? A bill. Is it in stock? So there should be a tool for exactly that. Few tools, each of them for a whole task, with everything difficult on the Java side. Then even a small model on your own computer is enough.""",
             dict(type="grid", rows=[["price, name, number, ..."], ["the bill, the stock"]], row_labels=["many small pieces", "whole tasks"], marks={"0,0": "bad", "1,0": "ok"}), "few tools, and each for a whole task"),
        step("The model asks, and Java answers", "It may not go on for ever",
             """Two limits are important. A model could ask again and again, and never come to an end. So we say: four rounds at most, and then the library stops with an error. We even have a test for that, with a pretended model that never stops asking. The other limit is the length of the answer. Our model thinks before it asks, and these thoughts count as well. Once, it brooded for so long over the rakes that nothing was left for the answer. It was simply empty! So leave enough room, and always be prepared for an empty answer.""",
             flow(("a wish", "cold"), ("the result", "ok"), ("four rounds at most", "hi"), back="again"), "a limit for rounds, and room for thoughts"),
        step("The model asks, and Java answers", "What you should write down",
             """Under each answer in our demo, there is a line that says what Java was asked, and what it replied. Keep this habit in real programs. When a customer complains later, it is clear at once who was wrong. Was the right tool called? With the right article? Was the result right, and only the sentence wrong? Without such notes, you can only guess, and blame the model. With them, it takes one minute. And you will find out which tools are never used. Throw those out, because everything that the model has to read costs time and attention.""",
             flow(("which tool?", "cold"), ("with what?", "cold"), ("which result?", "hi"), ("which sentence?", "ok")), "write down every wish and every result"),
        step("A note above the method", "What to remember",
             """To sum up. With a library, a note above a Java method makes it a tool. The model reads your names and descriptions, so write them as if for a new colleague. Use fixed lists wherever you can. Think about what the customer wants, and build a few tools for whole tasks, with the arithmetic inside. Set a limit for the rounds, and leave room for thinking. And write down what was asked, and what came back. Then your model becomes an assistant that does not claim things, but looks them up.""",
             flow(("good names", "cold"), ("whole tasks", "hi"), ("firm limits", "ok")), "build tools as if for a new colleague"),
    ]
