"""The story of a plug that fits everywhere."""

from course import bars, flow, step

TITLE = "Tool Protocol"
SUBTITLE = "In the past, every telephone had its own charger. Then came one plug for all of them. For tools that assistants use, there is such a plug, too."
ABOUT = """
An assistant is only really useful when it has tools: a calendar, a search, a kitchen list. But if every assistant needs its own cable to every tool, nobody can keep up with the work.

Here, you build both sides of a common plug yourself, a server that offers tools and a client that uses them, with nothing but lines of text in between. It follows the Model Context Protocol. No model is needed for it.
"""
WORDS = [("MCP", "Model Context Protocol: a common language between assistants and tools"), ("server", "the side that offers tools"), ("client", "the side that uses them"), ("JSON-RPC", "questions and answers as lines of text, each pair with the same number"), ("schema", "says what a tool needs, and of which kind")]
CODE = ["Server", "Server.tool", "Server.call", "Server.answer", "Client", "Client.ask", "Client.tools", "Client.call", "in_store", "use_up"]
CASES = [("Time to find a tool among n", "O(1)", "O(1)", "O(1)"), ("Time to list them", "O(n)", "O(n)", "O(n)"), ("Cables for a assistants and t tools", "O(a + t), with the plug", "the same", "O(a · t), without it")]
NOTE = "This is a small part of the protocol: saying hello, listing tools, and using them. The real one can also offer documents and finished prompts."
MISTAKES = [("Printing something else on the same line", "The server talks through its output. A stray print there destroys the conversation."), ("A poor description", "The model chooses a tool only by its name and description. Write them as if for a new colleague."), ("Plugging in servers from strangers without looking", "A server is a program on your computer, and may do whatever you may do")]
USE = ["If several assistants are to use the same tools, or if tools come from somebody else"]
AVOID = ["If one program uses only its own two functions: then call them directly"]
EXERCISES = [("5 assistants are to use 20 tools. How many cables are there with and without the plug?", "25 with it, and 100 without it."), ("Why does each question have a number?", "So that it is clear which answer belongs to it."), ("What happens if a tool fails?", "The assistant gets the reason as an answer, and can try something else.")]
SOURCES = ["Model Context Protocol, specification at modelcontextprotocol.io; JSON-RPC Working Group, *JSON-RPC Specification*, 2010."]
HERO = 2


def steps():
    return [
        step("Say hello", "One plug for all",
             """Do you remember the drawer full of chargers? Every telephone had its own plug, and it was always the wrong one. Then people agreed on one plug, and suddenly, everything fitted. Assistants had the same trouble. Each of them needed its own cable for the calendar, for the mail, and for the search. So there is now a common plug for tools. We build both sides of it. On one side, there is a kitchen, a small program of its own. On the other side is an assistant that has never seen this kitchen before. First of all, they say hello, and tell each other their
             names.""", flow(("the assistant", "cold"), ("hello", "hi"), ("the kitchen", "ok"), back="lines of text", box_w=140), "two programs that have never met"),
        step("What can you do", "What can you do?",
             """Then the assistant asks: what can you do? The kitchen hands over a card for each tool. In store: how many of a thing are there? It needs the name of a thing. Use up: takes some pieces off the shelf. It needs a name and a number. That is all the assistant ever gets to know. It does not see how the tools work inside. A model reads these cards, and decides by them which tool it takes. So the description is not just for show. If you write something unclear on it, the tool will be used wrongly, or not at all. Write it as if for a new
             colleague.""", dict(type="grid", rows=[["how many are there?", "a thing"], ["takes some off the shelf", "a thing, a number"]], row_labels=["in store", "use up"], col_labels=["what it does", "what it needs"], cell_w=170, marks={"0,0": "hi", "1,0": "hi"}), "a card for each tool"),
        step("Use a tool", "Use a tool",
             """Now the assistant uses one. It writes a line of text: question number three, please use the tool in store, and the thing is eggs. The kitchen reads the line, looks on the shelf, and answers with a line, too: this is the answer to number three, six. So there are six eggs. That is the whole secret. No magic, only lines of text that go back and forth. That is why the two sides can be written in different languages, and even run on different computers. And the number makes sure that answers are not mixed up, just like the number on a ticket in a
             cloakroom.""", flow(("3: how many eggs?", "cold"), ("look on the shelf", "hi"), ("3: six", "ok"), box_w=145), "the number links question and answer"),
        step("Something goes wrong", "Something goes wrong",
             """What if the assistant makes a mistake? It asks for butter. The kitchen does not crash. It says: there is no shelf for butter, only for eggs, milk and flour. With this answer, the assistant can do something. Then it wants to use up two eggs, but writes the word two in place of a number. The kitchen says kindly: pieces has to be a number. The assistant corrects itself, and now it works. Four eggs are left. Always check what comes in, and always say what was wrong. A model that gets a clear reason usually does it right the second
             time.""", dict(type="grid", rows=[["no such shelf"], ["has to be a number"], ["done, 4 left"]], row_labels=["butter", "eggs: two, as a word", "eggs: two, as a number"], cell_w=170, marks={"0,0": "bad", "1,0": "bad", "2,0": "ok"}), "a clear reason helps to do it right"),
        step("Count the plugs", "Count the cables",
             """Is it worth the trouble? Let us count. With three assistants and four tools, you would need twelve special cables. With the common plug, there are seven: one for each assistant, and one for each tool. That is not much of a difference. But with ten assistants and fifty tools, it is five hundred cables, compared with sixty plugs. And if somebody invents a new tool, it works with all the assistants on the same day. One word of warning, though. Whoever plugs in a strange server lets a strange program onto their computer. So do not plug in everything that you find in the
             street.""", bars([("special cables", 500, "bad", "500"), ("plugs", 60, "ok", "60")], w=280, title="10 assistants and 50 tools"), "multiplied, or only added"),
        step("Use a tool", "What to remember",
             """To sum up. Assistants and tools need a common language. The tools are offered by a server, and used by a client. First they say hello, then the server shows its cards, and then the tools are used, line by line, each question with a number. Inputs are checked, and mistakes are explained. The server knows nothing about the model, and the model knows nothing about how the tool works inside. And only plug in what you trust. You now know what the wire looks like. In the next version, a library does all of that, and a tool takes only three
             lines.""", flow(("hello", "cold"), ("the cards", "hi"), ("use a tool", "ok"), box_w=135), "one plug that fits everywhere"),
    ]
