"""The story of an assistant that gets one plug after the other."""

from course import bars, flow, step

TITLE = "Tool Protocol"
SUBTITLE = "We have six eggs, says the assistant, although it has never seen the kitchen. Then it gets a plug, and says seven. That is true."
ABOUT = """
By hand, we wrote every line that goes back and forth. The official library does all of that. A tool takes three lines now, and any assistant that knows the protocol can use it.

Here, two small servers are running, a kitchen and a family calendar, as if they had been made by different people. A real model gets one plug after the other, and uses both as if they had always belonged together.
"""
WORDS = [("Model Context Protocol, MCP", "the common plug between assistants and tools"), ("server", "offers tools, and is a program of its own"), ("client", "the socket in the assistant"), ("resource", "something to read, without anybody doing anything"), ("transport", "the way the lines travel: through a pipe, or over the net")]
CODE = ["Home", "Home.plug_in", "Home.use", "Home.answer", "exam"]
CASES = [("Time to plug in a server with t tools", "O(t)", "O(t)", "O(t)"), ("Time for one call", "O(1), and what the tool needs", "O(1)", "as long as the tool takes"), ("Space", "O(t)", "O(t)", "O(t), and all the cards are read with each question")]
NOTE = "The answers of the model really come from a small open one on a laptop, and are kept in the file answers.json. The two servers really run each time, as separate programs."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Plugging in every server you can find", "A server is a strange program on your computer, and its descriptions are read by your model. Take only what you trust."), ("Ten servers with a hundred tools", "The model has to read all the cards each time, and picks the wrong one more often"), ("Vague rules for the model", "One unclear sentence in the rules, and it only gave empty answers here. Try several wordings.")]
USE = ["If a tool should work with several assistants, or an assistant with tools by other people"]
AVOID = ["For a single function in your own program. Then you can simply call it."]
EXERCISES = [("How does the assistant know that eggs have to do with the kitchen?", "The model reads it on the card of the tool. The program does not know it."), ("What is the difference between a tool and a resource?", "A tool does something, and the model decides about it. A resource is only read."), ("Add a tool for shopping to the kitchen. What has to be changed in the assistant?", "Nothing. It asks for the tools when it is plugged in.")]
SOURCES = ["The specification of the Model Context Protocol, modelcontextprotocol.io, and its library for Python."]
HERO = 2


def steps():
    return [
        step("Without a plug", "Without a plug",
             """A family asks its assistant: how many eggs do we have? We have six eggs, it says. That sounds helpful. But how does it know that? It has no eyes, and no connection to the kitchen. It has simply made up a likely number. In this kitchen, there are seven. Of five everyday questions, it gets only one right, and that is to say good morning. We could now write a tool for eggs into its program. But the kitchen was built by somebody else, and the calendar by yet another person. We do not want to rebuild the assistant for each of them. So we give it a
             socket.""", bars([("right", 1, "bad", "1 of 5")], w=280, top=5), "it has no eyes, and says six all the same"),
        step("Plug in the kitchen", "Plug in the kitchen",
             """The kitchen is a program of its own. With the library, a tool takes only three lines: its name, a sentence about what it does, and the shelf where it looks. The library does everything else, the greeting, the cards, the numbers on the messages. All that we wrote by hand. Now we plug it in. Kitchen says hello, and brings a tool called in store. Nothing in the assistant had to be changed. We ask about the eggs once more. This time, the model uses the tool, reads seven, and says seven. It can see into the kitchen
             now.""", flow(("how many eggs?", "cold"), ("the kitchen", "hi"), ("seven", "ok"), box_w=140), "the same assistant, with a plug"),
        step("And the calendar as well", "And the calendar as well",
             """Then comes the second plug, the calendar. It has been written by other people, and knows nothing about any kitchen. Now the assistant has two tools. What is on at the weekend, on Saturday? The model goes to the calendar, and not to the kitchen: the birthday of Ida, with eight guests. Nobody has told it that Saturday belongs to the calendar. It read that on the card. And when it is asked to say good morning to the children, it uses neither of them. All five questions are right now. Every new plug makes the assistant more capable, without anybody having to open it
             up.""", bars([("no plug", 1, "bad", "1 of 5"), ("both plugs", 5, "ok", "5 of 5")], w=280, top=5), "every plug makes it more capable"),
        step("More than tools", "More than tools",
             """A server can do more than offer tools. It can also lay out something to read. In this kitchen, there is a note on the door: please buy new eggs when there are fewer than four. That is not a tool, because it does nothing. It is called a resource. The difference is important. A tool may change something in the world, and the model decides when it is used. A resource can only be read, like a notice board. So nothing can go wrong with it. If you build a server, think about it: does somebody have to act here, or is it enough to
             read?""", dict(type="grid", rows=[["does something", "the model decides"], ["is only read", "nothing can happen"]], row_labels=["tool", "resource"], cell_w=150, marks={"0,0": "hi", "0,1": "hi", "1,0": "ok", "1,1": "ok"}), "a tool does something, a notice board is only read"),
        step("Something goes wrong", "Something goes wrong",
             """Somebody asks for butter. The kitchen says: no butter, there are only eggs, milk and flour. That is a good answer, because the model can go on with it. If nothing is filled in at all, the library refuses the call, without our having to do anything. By hand, that was several lines of work. And if the assistant asks for a tool that does not exist, it gets told so. One more thing, and it is important. Whoever plugs in a strange server lets a strange program into the house. Its cards go directly into the head of your model. So only take plugs from people whom you
             trust.""", dict(type="grid", rows=[["only eggs, milk, flour"], ["refused"], ["no such tool"]], row_labels=["butter", "nothing filled in", "dance"], cell_w=180, marks={"0,0": "hi", "1,0": "bad", "2,0": "bad"}), "every strange plug is a guest in your house"),
        step("And the calendar as well", "What to remember",
             """To sum up. With the library, a tool is a function with a good description, and the rest is done for you. Each server is a program of its own, and the assistant collects their tools when they are plugged in. The model chooses by the cards, no matter where a tool comes from. Besides tools, there are resources, which are only read. And you should only plug in what you trust. With so many tools, an assistant can do quite a lot. But should it really decide everything by itself, even about money? In an office, you would rather have fixed steps, and a person who approves
             it.""", flow(("a function", "cold"), ("a plug", "hi"), ("any assistant", "ok"), box_w=140), "built once, and used everywhere"),
    ]
