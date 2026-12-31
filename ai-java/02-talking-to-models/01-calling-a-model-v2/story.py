"""The bookshop again, with LangChain4j."""

from course import bars, flow, step

TITLE = "Calling a Model with LangChain4j"
SUBTITLE = "You write a Java interface with one method. The library writes the rest: messages, memory, errors, and the change to another model."
ABOUT = """
Calling a model by hand takes one class, and it grows with every wish: memory, several customers, other models, retries. LangChain4j is the best-known Java library that brings all of this along.

Its nicest idea is this: the model hides behind an ordinary Java interface. The rest of your program does not notice that an AI is behind it, and your tests do not need one.
"""
WORDS = [("AI service", "a Java interface that LangChain4j fills with life"), ("chat memory", "keeps the last messages, and sends them along"), ("memory id", "says whose conversation it is"), ("chat model", "the part that knows the address and the name of the model"), ("test double", "a simple stand-in for something expensive")]
CODE = ["Shop.model", "Shop.clerk", "Clerk"]
CASES = [("Time for one answer", "as fast as the model", "as fast as the model", "until the timeout"), ("Space for n customers with ten messages each", "O(n)", "O(n)", "O(n): old customers have to be cleared away at some point"), ("Lines of your own code", "one, for a single question", "about thirty", "more than by hand, for things that the library does not foresee")]
NOTE = "The simple rival is the class that we wrote by hand. For a single call, it is enough, and has no dependencies."
MISTAKES = [("One memory for everybody", "Then Ben reads what Olga said. Give every conversation its own id"), ("A memory without a limit", "Each question becomes slower and more expensive. Ten or twenty messages are often enough"), ("Using the class of a particular model everywhere", "Only one method should know it. The rest works with ChatModel or your own interface")]
USE = ["Java applications of any kind that talk to models", "When you want to stay free to change the model"]
AVOID = ["A single call in a small tool", "Teams that are at home in Spring: there, Spring AI may fit better"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to ask the real model yourself, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB.", "ollama pull qwen3:1.7b\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("Add a second method to the interface that translates a sentence into French. How much code does it need?", "Two lines: the method, and its own system message above it."), ("The memory keeps ten messages. After how many questions has it forgotten Olga's name?", "The rules do not count. Each question with its answer takes two places, so the fifth question after her introduction brings the eleventh message, and her name is gone."),
             ("Which method do you change to use a paid model?", "Only Shop.model. It returns a ChatModel, and nobody else knows which one.")]
SOURCES = ["LangChain4j, docs.langchain4j.dev. The model is Qwen3, run by Ollama. Its answers are quoted as they came."]
HERO = 1


def steps():
    return [
        step("One line", "The same question, one line",
             """Your bookshop already talks to a language model. You wrote a class for it, with addresses, JSON and error numbers. It works. But new wishes are coming in. It should remember customers, not only one of them, but hundreds. Next year you may want another model. And somebody has to test all of that! Before your class grows and grows, let us look at a library that brings it along. It is called LangChain for Java. The question about the sea is now one single line. And the answer is the same as before, because the same model is behind it.""",
             flow(("your program", "cold"), ("the library", "hi"), ("the model", "ok"), back="an answer"), "the library does the work in between"),
        step("The model behind a Java interface", "An interface without a class",
             """Now comes the best part. You write a Java interface. It is called Clerk, and has one method: answer. It takes a question, and returns a text. Above it, as an annotation, stand the rules: you are the helper of a small bookshop. And who writes the class for it? Nobody! The library makes it while the program is running. It adds the rules, sends everything, waits, and gives you the text. The rest of your shop only sees an ordinary Java interface. It does not even know that there is a model behind it.""",
             dict(type="tree", nodes=[("s", "your shop", "cold"), ("c", "Clerk: one method", "hi"), ("a", "a small model", "ok"), ("b", "a paid model", None), ("d", "a stand-in for tests", None)], edges=[("s", "c"), ("c", "a"), ("c", "b"), ("c", "d")]), "the shop only knows the interface"),
        step("It remembers, customer by customer", "Olga and Ben",
             """Do you remember? The model forgets everything after each call. By hand, we had to send the conversation along ourselves. Now the library does it. But whose conversation? Olga and Ben are writing at the same time. So the method gets one more thing: a mark for the customer. Olga asks for her name, and hears Olga. Ben asks, and hears Ben. Each has a memory of their own. If you forget this mark, something bad happens. Then Ben reads what Olga has written. With names, that is embarrassing. With invoices, it is a scandal.""",
             dict(type="grid", rows=[["loves the sea", "Your name is Olga."], ["loves space", "Your name is Ben."]], row_labels=["Olga", "Ben"], col_labels=["told it", "asks for the name"], marks={"0,1": "ok", "1,1": "ok"}), "a memory for each customer"),
        step("The details, if you want them", "How much is too much?",
             """How long should such a memory be? Everything in it is sent along and read again, with every single question. We allow ten messages. If an eleventh one arrives, the oldest one has to go. Only the rules always stay. Then a conversation never becomes slower than a certain limit. And if you want to know what a question has cost, you can ask for the details. Thirty-five pieces read, twenty-eight written, and it ended by itself. That is exactly what we counted by hand. The library does not hide it, it only keeps it out of your way.""",
             flow(("the rules stay", "ok"), ("the oldest goes", "bad"), ("ten messages", "hi"), ("a new one", "cold")), "a memory with a limit"),
        step("Testing without a model", "Testing without a model",
             """And how do you test a page with an AI in it? A real model is slow, and tomorrow it may say something else. Here, the interface shows its strength once more. For the test, you write a stand-in. In Java, that is a single line: it always answers, of course, and the name. The page does not notice the difference. The test takes no time, costs nothing, and always gives the same result. So you test your own code without the model. Whether the model answers well is another question, and it gets tests of its own.""",
             bars([("a real model", 100, "bad", "seconds, and not always the same"), ("a stand-in", 1, "ok", "no time, always the same")], w=190), "one line replaces the model"),
        step("When it goes wrong", "Only one place knows the model",
             """Which model is it, where does it live, how long do we wait? All this is in one small method, and nowhere else. If you change to another model, you change this method. And if something goes wrong, you get a clear answer. Here, we asked for a model that does not exist. By hand, that was a number and a text. Now it is an exception of its own, called model not found. Others say that you have asked too often, or that the time is up. So your program can react in the right way to each of them.""",
             dict(type="grid", rows=[["fix the settings"], ["wait a little, and try again"], ["apologise to the customer"]], row_labels=["not found", "asked too often", "time is up"], marks={"0,0": "bad", "1,0": "hi", "2,0": "hi"}), "each problem has a name of its own"),
        step("The model behind a Java interface", "What to remember",
             """To sum up. You describe what you want as a Java interface, and the library writes the class. The rules stand above the method. A mark says whose conversation it is, and each one has its own memory, with a limit. Only one small method knows which model is used. And for your tests, a single line replaces it. What has not changed is the model itself. It still claims that there are umbrellas in the storage room. A library makes it more comfortable. It does not make it more honest.""",
             flow(("an interface", "cold"), ("rules and memory", "hi"), ("any model", "ok")), "comfortable, but not more honest"),
    ]
