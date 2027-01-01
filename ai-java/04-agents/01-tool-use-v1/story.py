"""The story of a garden shop, whose model may ask a Java program for help."""

from course import bars, flow, step

TITLE = "Tool Use"
SUBTITLE = "The model says that there are no rakes, although twelve are in the shop. Then it may ask a Java method, and suddenly it knows. But it should not add up."
ABOUT = """
A language model can only write text. It cannot look into your stock, and it is bad at arithmetic. But it can write down what it would like to know. Your program reads this wish, calls one of its methods, and gives the result back.

That is the whole secret behind assistants that do something. Here, it is built in plain Java, so that you see who really does the work.
"""
WORDS = [("tool", "a method of your program that the model may ask for"), ("tool call, or function calling", "the wish of the model, with a name and arguments"), ("arguments", "what goes into the method"), ("thinking", "the model makes notes for itself before it answers"), ("enum", "a fixed list of possible values")]
CODE = ["Tool.call", "Helper.ask", "Tool.Parameter"]
CASES = [("Calls to the model for one question", "one, if no tool is needed", "two: the wish, and the answer", "two; more steps come in the next project"), ("Time on a small computer", "a second, without thinking", "about ten seconds, with thinking", "a minute, if it thinks in circles"), ("The answer", "right, because Java knows it", "right", "wrong, if the model has to add up by itself")]
NOTE = "The simple rival is a page that shows stock and price. It is faster and never wrong. The model is worth it when people ask in their own words."
MISTAKES = [("Letting the model calculate", "It got both prices right, and the total wrong. Give it a tool for the total"), ("Trusting the arguments", "They are text from outside, like a form on a website. Check every one"), ("A free text where only a few values are possible", "It asked for rakes, and the article is called rake. A fixed list solves that"), ("Running dangerous tools without asking", "Looking up is harmless. Ordering, paying and deleting need a person who agrees")]
USE = ["Facts that change: stock, prices, appointments, weather", "Calculations, searches and everything that must be exact"]
AVOID = ["When it is always the same call: then just make it, and give the result to the model"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to ask questions of your own, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB. With thinking, one answer takes about ten seconds on a computer with 8 GB.", "ollama pull qwen3:1.7b\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question or a tool. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("Write a tool that gives the price of a whole shopping list. Why is this better than two prices?", "Then the sum is made in Java. The form with the library does exactly that."), ("The model once sent a number of pieces to the tool count, which has no such parameter. Why did nothing bad happen?", "Our program only reads what it knows, and ignores the rest. That is a good habit."),
             ("Which of your own methods would you never give to a model?", "For example everything that deletes, pays, or sends something to other people, at least not without a person in between.")]
SOURCES = ["The shop is invented. The model is Qwen3 with 1.7 billion numbers, run by Ollama. Its wishes and answers are quoted as they came. Larger models need less help."]
HERO = 1


def steps():
    return [
        step("Without tools", "Nobody has looked",
             """You have a garden shop, and a language model answers the customers. How many rakes do you have? The model says: I do not have any rakes. That is a pity, because there are twelve of them standing behind you. How should it know? It has never been in your storeroom. In the last chapter, we put pages from a handbook in front of it. But the stock changes every hour. It is not on any page, it is in your Java program, and there is already a method for it. So could the model not simply ask this method?""",
             dict(type="grid", rows=[["I do not have any"], ["12 pieces"]], row_labels=["the model", "the storeroom"], marks={"0,0": "bad", "1,0": "ok"}), "the answer is in your program"),
        step("The model asks, and Java answers", "It writes a wish",
             """A model can only write text. So it writes a wish. With each question, we send along a description of our tools. There is one called count, and it tells how many there are. There is one called price. The model reads the question, and instead of an answer, it writes: please call count, with the article rake. And then it waits. Now it is our turn. Java reads the wish, calls the method, and sends the result back: twelve pieces. Only then does the model write its sentence. There are twelve rakes in the shop. The model has never touched anything. It only asked.""",
             flow(("a question", "cold"), ("a wish", "hi"), ("Java calls the method", "ok"), ("an answer", "cold")), "the model only asks, and Java does it"),
        step("In a hurry", "First think, then ask",
             """That did not work at once, by the way. At first, we let the model answer in a hurry. Do you have a spade? Yes, it says, without looking. But the spades are sold out! Another time, it wrote its wish as an ordinary text, and our program did not recognise it. Then we allowed it to think first. It makes some notes for itself, and then decides. Now it asks properly each time. The price for that is time, around ten seconds on a small computer. Larger models hardly need this help. With a small one, it is the difference between useless and useful.""",
             dict(type="grid", rows=[["yes, we have one", "nobody looked"], ["none left", "Java was asked"]], row_labels=["in a hurry", "think first"], marks={"0,0": "bad", "0,1": "bad", "1,0": "ok", "1,1": "ok"}), "a little patience makes it reliable"),
        step("Java checks every wish", "A wish is not a command",
             """Now look at the other side. The wish comes from outside, just like a form on a website. So do not trust it! At first, the model asked for rakes, in the plural, and our shop only knows the rake. So we give it a fixed list of articles to choose from. And we check every wish, before anything happens. Is the number of pieces missing? Is it a word instead of a number? Less than nothing? Then the method is not called, and the model gets a clear message back. Often it then corrects itself. Java has the last word, always.""",
             dict(type="grid", rows=[["pieces missing"], ["pieces: many"], ["pieces: minus 5"], ["a chainsaw"]], row_labels=["refused", "refused", "refused", "refused"], marks={"0,0": "bad", "1,0": "bad", "2,0": "bad", "3,0": "bad"}), "checked like a form on a website"),
        step("The model asks, and Java answers", "Please do not add up",
             """Fourteen watering cans: Java says one hundred and thirty-eight euros sixty, and the model passes that on. Right. But now three rakes and two wheelbarrows. The model asks for both prices, and that is clever. It gets fifty-five fifty, and one hundred and fifty-eight. Then it has to add them up. And it says: the total is one hundred and fifty-eight. It has simply forgotten the rakes! Two correct numbers, and still a wrong answer. Whoever believes that gives away fifty-five euros. So even a simple sum is a job for Java. We need a tool that gives the total.""",
             bars([("3 rakes", 55.5, "cold", "55.50"), ("2 wheelbarrows", 158, "cold", "158.00"), ("the model says", 158, "bad", "158.00"), ("right", 213.5, "ok", "213.50")], w=260), "two right numbers, and a wrong total"),
        step("When no tool is needed", "Not every sentence needs a tool",
             """Good morning! What does our helper do with that? It simply greets back, without asking any tool. So it decides by itself whether it needs help. That is practical, but it is also the weak point. In a hurry, it decided wrongly with the spade. So look from time to time at which tools were called, and for which questions. Write it down. And begin with tools that only look something up. If they are called too often, nothing bad happens. As soon as a tool orders, pays, or deletes something, a person should say yes first. We will come to that in this chapter.""",
             dict(type="grid", rows=[["no tool"], ["may run by itself"], ["a person says yes"]], row_labels=["a greeting", "looking up", "ordering, paying"], marks={"0,0": "cold", "1,0": "ok", "2,0": "hi"}), "looking is harmless, acting is not"),
        step("The model asks, and Java answers", "What to remember",
             """To sum up. A model cannot do anything but write. With tools, it writes down a wish, and your Java program decides and acts. Describe each tool in one clear sentence, and give a fixed list wherever only a few values are possible. Check every wish, as you would check a form. Let a small model think first. And let Java do all the arithmetic, even the simple sum at the end. So everybody does what they are good at. The model understands people, and your program knows the facts. Together, they are a really good shop assistant.""",
             flow(("understand", "cold"), ("ask", "hi"), ("Java knows", "ok"), ("explain", "cold")), "the model understands, and Java knows"),
    ]
