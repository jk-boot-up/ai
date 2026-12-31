"""The story of a bookshop that asks a language model for the first time."""

from course import bars, flow, step

TITLE = "Calling a Model from Java"
SUBTITLE = "A language model is only a program at an address. A small bookshop asks it a question with nothing but the HTTP client of Java."
ABOUT = """
For a Java program, a language model is one more service. You send a piece of text to an address, and get a piece of text back. Everything else is habit.

Here, this is done without any AI library, so that you see what really travels over the wire. The model runs on your own computer, for free. Its real answers are recorded, so the project also works without it.
"""
WORDS = [("prompt", "the text that is sent to the model"), ("system message", "the rules, which come before the conversation"), ("token, or word piece", "a word or a part of one; models read, write and charge in these"), ("temperature", "how daring the choice of words is; zero always takes the most likely one"),
         ("stateless", "the model remembers nothing between two calls"), ("timeout", "how long you are willing to wait")]
CODE = ["Model.question", "Model.ask"]
CASES = [("Time for one answer", "a short answer: under a second", "some seconds", "until the timeout, here two minutes"), ("What the k-th question of a conversation costs", "O(1), if nothing is sent along", "O(k): everything so far is sent again", "too long for the model"), ("Quality", "the rules and facts are in the prompt", "polite and roughly right", "invented, and just as polite")]
NOTE = "The simple rival is a page with frequent questions. It is free, fast and never invents anything, but it only answers what somebody has thought of."
MISTAKES = [("Putting the JSON together with plus signs", "The first quotation mark in a question breaks it. Use a JSON library"), ("No timeout", "One day the model hangs, and your threads with it"), ("Expecting it to remember", "Send the conversation along each time"), ("Believing what sounds friendly", "Without your facts, it invents some. Later projects deal with that")]
USE = ["To understand what every AI library does", "One small call, when a library is too much"]
AVOID = ["Larger applications: memory, tools and other models come for free with a library"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to ask the real model yourself, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB. Then this command asks it for everything that is not recorded yet.", "ollama pull qwen3:1.7b\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("Change the rules so that the clerk also says how sure it is. What do you have to do, besides changing the text?", "Run it with LIVE=1. A new text is a new question, and it is not recorded yet."), ("Why does the last question of a long conversation cost more than the first one?", "Everything before it is sent and read again."),
             ("Which line of the class would you change to wait only ten seconds?", "The one with timeout. The exception is an HttpTimeoutException.")]
SOURCES = ["The model is Qwen3, a small open model, run by Ollama on a computer with 8 GB. Its answers are quoted as they came."]
HERO = 1


def steps():
    return [
        step("A question and an answer", "A new helper for the bookshop",
             """You have a small bookshop, and its website is written in Java. In the evening, customers ask questions, and nobody is there. So you want a language model to help. That sounds like a big step into an unknown world. It isn't! A language model is a program that waits at an address. You send it text, and it sends text back. We ask: which book would you give to a child who loves the sea? And it answers at once: The Sea and the Sand, by David Wiesner. How nice! But we will come back to this book.""",
             flow(("your Java program", "cold"), ("a question", "hi"), ("the model", "ok"), back="an answer"), "it is only a program at an address"),
        step("What was sent", "What travels over the wire",
             """What did we actually send? Three things, packed as JSON. First, the name of the model. Then the messages, each with a role and a text. And some settings. We set the temperature to zero, which means: always take the most likely word. So the same question gets the same answer, and that is good for tests. Java has everything for this on board. The HTTP client sends it, and only the JSON needs a library. The model read thirty-five word pieces, and wrote twenty-eight. Remember these pieces. Paid models send their bills by them.""",
             dict(type="grid", rows=[["which model"], ["who said what"], ["how daring, how long"]], row_labels=["name", "messages", "settings"], marks={"0,0": "cold", "1,0": "hi", "2,0": "ok"}), "three things, and nothing more"),
        step("Rules first", "Rules first",
             """Next question: do you have umbrellas? The model answers like a chatty stranger. No umbrella here, but many people carry one when it rains. It does not even know that it works in a shop! So before the question, we send the rules. You are the helper of a small bookshop. Answer in one short sentence. This is the system message. And now it says: yes, we have umbrellas in the storage room. Short, friendly, and in the right role. There is only one problem. You have no umbrellas. And no storage room, either.""",
             dict(type="grid", rows=[["chats about rain"], ["yes, in the storage room"]], row_labels=["without rules", "with rules"], marks={"0,0": "hi", "1,0": "bad"}), "the right tone, and an invented fact"),
        step("Rules first", "It would rather invent than stay silent",
             """Let us stop here, because this is the most important point. The model does not know your shop. Nobody told it anything about umbrellas. But its only job is to go on with the text in a likely way, and yes, we have some, is a likely answer. The book from the beginning is the same story. David Wiesner is real, and he did make a picture book about the sea. Only, it has another title. A model like this is a gifted talker, and not a lexicon. If it is to be right, you have to give it the facts. How to do that comes later in this course.""",
             bars([("sounds friendly", 100, "ok", "always"), ("knows your shop", 0, "bad", "never")], w=300), "friendly is not the same as right"),
        step("It remembers nothing", "It remembers nothing",
             """Olga writes: my name is Olga, and I love books about the sea. The model is delighted. Then she asks: what is my name? And it says: your name is unknown to us. How rude! But it is not rude. It has no memory at all. Each call is the first one in its life. So how do chat assistants manage it? With a simple trick. Your program keeps the conversation, and sends everything along each time. Then the answer is: your name is Olga. The price for that: more has to be read, seventy-four pieces instead of fifty-one.""",
             bars([("first message", 51, "ok", "51 pieces"), ("everything along", 74, "hi", "74 pieces")], w=280, title="read by the model"), "the memory lives in your program"),
        step("When it goes wrong", "When it goes wrong",
             """And if something goes wrong? We ask for a model that does not exist. The answer comes back with the number four hundred and four, just as with any web page. Our class turns it into an ordinary Java exception, with a readable text. Also very important is the timeout. A model may need some seconds for an answer. But if it hangs, your website must not hang with it. Here, we wait for two minutes at most. You see: these are all things that you know from every other service. Nothing about this is magic.""",
             flow(("ask", "cold"), ("wrong name", "bad"), ("an exception", "hi"), ("react to it", "ok")), "errors like those of any other service"),
        step("What was sent", "What to remember",
             """To sum up. A language model is a service at an address. You send its name, the messages and a few settings, and get text and a number of word pieces back. The rules come first. The model remembers nothing, so your program sends the conversation along. Set a timeout, and expect errors. And above all: it would rather invent something than stay silent. All this took one small class. In real projects, a library does this work for you. Now you know what it does.""",
             flow(("rules", "cold"), ("conversation", "hi"), ("answer", "ok"), back="keep it, and send it along"), "one small class, and no magic"),
    ]
