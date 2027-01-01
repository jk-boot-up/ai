"""The story of a town library that opens its catalogue to every assistant."""

from course import flow, step

TITLE = "Tool Protocol"
SUBTITLE = "A town library wants every assistant to be able to search its catalogue. But each assistant is built differently. So they agree on a language: one message per line, and three questions are enough."
ABOUT = """
The Model Context Protocol, MCP for short, is an agreement on how assistants and tools talk to each other. Whoever offers a tool writes one server, and every assistant that knows the protocol can use it.

This project builds both sides in plain Java, without any library: a server with the catalogue, and a client that starts it and asks. No language model is needed for that, and so you see every message.
"""
WORDS = [("protocol", "an agreement on who says what, and how"), ("MCP", "the Model Context Protocol, for tools and assistants"), ("server", "offers the tools, here the library"), ("client", "the side of the assistant, which asks"), ("JSON-RPC", "questions and answers in JSON, and each has a number"), ("notification", "a message that expects no answer")]
CODE = ["Server.answer", "Client.tools", "Client.call"]
CASES = [("Connections for a assistants and t tools", "O(a + t) with a protocol", "O(a + t)", "O(a times t), if each pair has its own way"), ("One call", "well under a millisecond, when it is running", "as long as the tool needs", "the tool hangs, so set a time limit"), ("Starting the server", "once at the beginning", "a fraction of a second", "a new program for each question, please do not")]
NOTE = "The simple rival is a Java method, as in the projects before. If the tool and the assistant are in the same program, you need no protocol. It pays off when others want to use your tool."
MISTAKES = [("Printing something else to the normal output", "One friendly greeting there, and the client cannot read the line. Messages for people go to the error output"), ("Answering a notification", "It has no number, so nobody is waiting for an answer"), ("Treating each mistake in the same way", "An unknown tool is an error of the protocol. A missing word is a result that the model can read, and correct"), ("Starting any server from the internet", "It runs as a program on your computer, with all your rights. Only take those that you trust")]
USE = ["Tools for several assistants", "Tools that other people or teams offer"]
AVOID = ["A tool that only your own program uses", "Servers from unknown people"]
EXERCISES = [("Add a tool that says how many books there are. What has to be changed on the client?", "Nothing! It asks for the list, and the new tool is in it. That is the point of the protocol."), ("Why does each question have a number?", "So that the answer can be matched. A server may be working on several questions, and answer a short one first."),
             ("Let the server print a greeting when it starts. What happens?", "The client tries to read it as JSON, and fails. In this protocol, the normal output belongs to the messages alone.")]
SOURCES = ["The Model Context Protocol, modelcontextprotocol.io. This project shows a small part of it. The books are invented."]
HERO = 1


def steps():
    return [
        step("Getting to know each other", "A socket for every assistant",
             """A town library has a fine catalogue. The librarian would like every assistant to be able to search it. The one in the phone, the one at work, and the one at school. But each of them is built in another way. So the library would need a special solution for each. And the museum, and the swimming pool would need them as well. It is like travelling without an adapter: another plug in each country. The way out is a socket that looks the same everywhere. For assistants and tools, there is such a socket. It is called the Model Context Protocol. Build it once, and everybody can plug in.""",
             dict(type="grid", rows=[["a new solution for each pair"], ["one for each side"]], row_labels=["without", "with a protocol"], marks={"0,0": "bad", "1,0": "ok"}), "one socket for everybody"),
        step("Getting to know each other", "Two programs say hello",
             """How does it work? The assistant starts the library as a small program of its own. Then both talk, line by line, through the normal input and output. Each line is one message in JSON. At first, they say hello. The assistant says which version of the language it speaks. The library answers with its name, and says: I have tools. Then the assistant says: fine, I am ready. This last message has no number, so it expects no answer. That is all of the ceremony. It looks formal, but it means that both sides know whom they are dealing with.""",
             flow(("hello, I speak this", "cold"), ("hello, I have tools", "ok"), ("fine, I am ready", "hi")), "a short greeting, and both know where they stand"),
        step("What can you do?", "Tools that introduce themselves",
             """Now comes the best part. The assistant asks: what can you do? And the library sends a list. There is a tool called find book. It finds books by a word in the title or by the author. And it needs one input, a word. Does that look familiar? It is exactly the description that we gave to the language model in the other projects. Only now, it comes from the other program. So the assistant does not have to know anything about libraries. It passes this description on to its model. If the library gets a new tool tomorrow, it simply appears in the list.""",
             flow(("what can you do?", "cold"), ("find book, with a word", "ok"), ("tell the model", "hi")), "the tools describe themselves"),
        step("Using it", "Question and answer",
             """Let us use it. The assistant writes: please call find book, with the word whale. The library looks, and answers in one line. The Whale at Night is on the shelf. Whales and Men is borrowed. Question and answer carry the same number, and so they belong together. Who decided that it should be the word whale? In a real assistant, the language model did. Somebody asked it for a book about the sea. The model wishes for a tool, the assistant asks the library, and the result goes back to the model. Here we have left out the model, so that you can watch the messages alone.""",
             flow(("the model wishes", "hi"), ("the assistant asks", "cold"), ("the library answers", "ok"), back="two books"), "the assistant stands in the middle"),
        step("When something is wrong", "Two kinds of mistakes",
             """What if something goes wrong? There are two kinds of mistakes. Somebody asks for a tool called burn book. There is no such tool, thank goodness, and so the answer is an error. Something is wrong with the assistant itself, and a programmer should look at it. But if only the word is missing, that is different. Then the library sends a normal result, with the remark: this did not work, word is missing. The model reads that, and tries again with a word. So ask yourself who can correct the mistake. Is it the model? Then tell the model, and tell it kindly.""",
             dict(type="grid", rows=[["an error", "a programmer"], ["a result with a remark", "the model itself"]], row_labels=["unknown tool", "word is missing"], col_labels=["the answer", "who helps"], marks={"0,0": "bad", "0,1": "bad", "1,0": "ok", "1,1": "ok"}), "tell the one who can correct it"),
        step("The assistant only knows the protocol", "Whom do you let in?",
             """The assistant knows nothing about books, and can use the library all the same. That is wonderful, and a little dangerous. Because such a server is a program on your computer. It may read your files, just like any other program that you start. And its description of the tools goes straight to your model. If somebody writes nasty instructions into it, the model reads them as well. So only take servers from people that you trust. Look at which tools they bring along. And for everything that changes something, let a person say yes. A socket is practical, but you do not plug in everything that you find on the street.""",
             flow(("who made it?", "hi"), ("what can it do?", "hi"), ("a person says yes", "ok")), "do not plug in everything you find"),
        step("The assistant only knows the protocol", "What to remember",
             """To sum up. A protocol saves you from building a special solution for each pair. The Model Context Protocol is such an agreement for assistants and tools. The assistant says hello, asks what there is, and then calls a tool. Each message is one line, and question and answer carry the same number. Mistakes that the model can correct are sent to the model. Only use servers that you trust, for they are programs like all the others. And if only your own program needs the tool, take an ordinary method. Then you have saved yourself the whole conversation.""",
             flow(("hello", "cold"), ("what can you do?", "hi"), ("please do it", "ok")), "three questions, and everybody can join in"),
    ]
