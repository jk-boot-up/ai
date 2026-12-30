"""The story of a model that gets a calculator and a calendar."""

from course import bars, flow, step

TITLE = "Tool Use"
SUBTITLE = "A language model writes wonderfully, and calculates miserably. So give it a calculator. All it takes is one line of text."
ABOUT = """
A language model does not calculate. It writes down what sounds like a result. But it can learn to ask for help: it writes a line, a program reads the line, runs a tool, and writes the result underneath.

Here, you build this by hand, with a calculator and a calendar. You need nothing but text. A small real model does the talking.
"""
WORDS = [("tool", "a function that the model may ask for"), ("tool call", "the line in which it asks for it"), ("tool result", "what comes back, and is put into the conversation"), ("parsing", "finding the call in what the model has written"), ("allow list", "only what is on it is allowed, everything else is refused")]
CODE = ["calculator", "calendar", "alone", "find_call", "with_tools", "exam"]
CASES = [("Calls of the model for one question", "one, without a tool", "two", "as many as we allow"), ("Time to find the line in n letters", "O(n)", "O(n)", "O(n)"), ("Space for the conversation", "O(n)", "O(n)", "O(n)")]
NOTE = "The answers really come from a small open model on a laptop, and are kept in the file answers.json. Large models calculate better on their own, but they, too, are safer with a tool."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Running whatever the model writes", "Text from a model is like text from a stranger. Allow only what you know."), ("Saying only: error", "Say what the line should look like. Then the model gets it right the next time."), ("Letting it go on without a limit", "Count the rounds, and stop at some point")]
USE = ["For everything that can be looked up or worked out exactly: sums, dates, prices, the weather"]
AVOID = ["If a normal program could do it alone. Then you do not need a model for it."]
EXERCISES = [("Who does the calculation, the model or the program?", "The program. The model only writes down what should be calculated."), ("Why is the result put into the conversation?", "Because the model only knows what is written there."), ("Add a tool that tells the time. What do you have to change?", "One function, one entry in the list, and one line in the rules.")]
SOURCES = ["Schick and others, *Toolformer: Language Models Can Teach Themselves to Use Tools*, 2023; Yao and others, *ReAct*, 2022."]
HERO = 1


def steps():
    return [
        step("Alone", "Alone",
             """What is three hundred and eighty-seven times forty-six? The model answers at once, and in a whole sentence: seventeen thousand four hundred and forty-two. It sounds convincing. But it is wrong. It should be seventeen thousand eight hundred and two. Why? A language model does not calculate. It writes down what a result usually looks like. It is the same with dates. On which day did people first land on the moon? A Thursday, it says. It was a Sunday. Of ten such questions, it gets four right. You would not calculate that in your head, either. You would reach for a
             calculator.""", bars([("calculations", 3, "hi", "3 of 5"), ("dates", 1, "bad", "1 of 5")], w=270, top=5, title="right, without any help"), "it writes what a result looks like"),
        step("A line for the tool", "A line for the tool",
             """So we give it one. But how can a model that only writes text press a button? It cannot. It writes a line instead. We agree on that beforehand: if you need the calculator, write calculator, a colon, and the sum. Our program reads along. As soon as it finds such a line, it stops the model, works out the sum, and writes the result underneath. Then the model may go on. It reads the result as if it had always been there, and says, seventeen thousand eight hundred and two. It is like a surgeon who holds out a hand and says, scissors. Somebody else puts them
             there.""", flow(("the model asks", "cold"), ("the program calculates", "hi"), ("the result", "ok"), back="and it goes on writing", box_w=145), "it says what it needs, and somebody hands it over"),
        step("The calendar", "The calendar",
             """The calendar works in just the same way. The model writes calendar, and the date of the moon landing. The program looks it up, and writes: Sunday. And the model says, Sunday. For the program, a tool is nothing but a small function: text goes in, and text comes out. So you can add as many as you like. The weather, the prices in your shop, the room temperature. The model does not have to be trained again for that. You only write one more line into the rules, saying what the tool is called, and how to use it. That is how a text machine gets hands and
             eyes.""", flow(("which day?", "cold"), ("calendar", "hi"), ("Sunday", "ok"), box_w=135), "every tool is text in, and text out"),
        step("Ten questions", "Ten questions",
             """We ask all ten questions again, with the same model, and not a single number in it has changed. But now it has the two tools. Ten of ten are right, all the calculations and all the dates. Before, it was four. So the model has not become any cleverer. It has only learned to know its limits. It no longer guesses, but asks. What it does itself is the part that it is really good at. It understands the question, picks the right tool, and turns, how many minutes are there in thirty-seven hours, into a sum. A calculator could never do
             that.""", bars([("alone", 4, "bad", "4 of 10"), ("with tools", 10, "ok", "10 of 10")], w=280, top=10), "understanding is its part, calculating is not"),
        step("Do not trust the line", "Do not trust the line",
             """Now for a warning. The line comes from a model, and a model can write anything. What if it says: delete all my files? Many people take a shortcut here, and simply run whatever the line says as a program. Never do that! Our calculator knows numbers, brackets, and the four kinds of sums. Everything else is refused. It also says why, and what a correct line looks like. If somebody writes, next Friday, the calendar answers: write the date like this. With such an answer, the model can correct itself. So be strict with what comes in, and friendly in how you say
             it.""", dict(type="grid", rows=[["write it like 3 * (4 + 5)"], ["only numbers are allowed"], ["write it like 2031-05-17"]], row_labels=["3 +", "delete my files", "next Friday"], cell_w=195, marks={"0,0": "hi", "1,0": "bad", "2,0": "hi"}), "strict with the line, and friendly with the answer"),
        step("A line for the tool", "What to remember",
             """To sum up. A language model cannot calculate reliably, but it can ask. Agree on a line that it writes when it needs a tool. Your program finds the line, runs the tool, and puts the result into the conversation. The model reads it, and goes on. It decides what is needed, and the program does it. Allow only what you know, and explain what was wrong. And set a limit, so that it does not go on for ever. In the next version, you no longer have to look for the line yourself. The model fills in a card, and we will see how much depends on how the card is
             written.""", flow(("ask", "cold"), ("run", "hi"), ("read the result", "hi"), ("answer", "ok"), box_w=115), "the model asks, and the program acts"),
    ]
