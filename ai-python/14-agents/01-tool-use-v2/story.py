"""The story of eleven questions and three cards."""

from course import bars, flow, step

TITLE = "Tool Use"
SUBTITLE = "The model picks a card, fills it in, and hands it over. With good cards, it is always right. With bad ones, it gropes in the dark."
ABOUT = """
By hand, we had to look for a line in the text. Today's models are trained for tools: they get a card for each one, and give back a filled-in form.

Here, you make the cards out of ordinary functions. The model decides by itself whether it needs a tool, and which one. And you find out that the few words on the card decide about everything.
"""
WORDS = [("function calling", "the model fills in a form for a function"), ("schema", "which fields there are, and what may be in them"), ("argument", "what is filled in"), ("type hint", "the note in the program that says whether something is text or a number"), ("tool choice", "the decision which tool is used, or none")]
CODE = ["calculate", "weekday", "date_after", "card", "run", "talk_to", "score"]
CASES = [("Calls of the model", "one, without a tool", "two", "as many as we allow"), ("To read for each question, with t tools", "O(t)", "O(t)", "O(t), all the cards are read every time"), ("Space", "O(t)", "O(t)", "O(t)")]
NOTE = "The answers really come from a small open model on a laptop, and are kept in the file answers.json."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Writing a card in one minute", "The model knows nothing but the card. Say what the tool does, when it helps, and what the input looks like."), ("Offering fifty tools at once", "All cards are read every time, and similar ones get mixed up"), ("Trusting that the form is filled in sensibly", "The fields may be right, and the content nonsense. Check it.")]
USE = ["Whenever a model is supposed to do something, and not only to talk"]
AVOID = ["If the order of the steps is always the same. Then a normal program calls the functions."]
EXERCISES = [("Where does the text on the card come from?", "From the function itself: its name, its description, and its type hints."), ("With bad cards, 4 of 11 choices are right. What has changed in the tools?", "Nothing at all. Only the names and the descriptions."), ("Why is it good that no tool is used for the opposite of cold?", "It would be of no use, and would cost time and money.")]
SOURCES = ["Patil and others, *Gorilla: Large Language Model Connected with Massive APIs*, 2023; Qin and others, *ToolLLM*, 2023."]
HERO = 4


def steps():
    return [
        step("A card for each tool", "A card for each tool",
             """You have a new colleague who is very willing, but sits in a room without windows. They can only reach the outside world with cards. On each card, there is a tool. One calculates with two numbers. One says which day of the week a date is. And one says which date it is some days later. Below that, there are fields: a number, a sign, another number. We do not write these cards by hand. The program reads them off the functions themselves, from the name, the description, and the notes in the code. So the card always fits the
             tool.""", dict(type="grid", rows=[["calculates", "number, sign, number"], ["day of the week", "a date"], ["date some days later", "a date, a number"]], row_labels=["calculate", "weekday", "date after"], cell_w=155, marks={"0,0": "hi", "1,0": "hi", "2,0": "hi"}), "what the tool does, and what it needs"),
        step("The model fills in the card", "It fills in the card",
             """My parcel was sent on the twenty-fifth of February, and takes nine days. When will it arrive? Nobody has mentioned a tool. But the model takes the third card, and fills it in: the date, and the number nine. The program works it out: the sixth of March. And the model turns it into a friendly sentence. By hand, we had to look for a line in the text, and hope that it was written properly. Now a form comes back, neatly divided into fields. Today's models have practised that in their training. It is like the difference between a note on a napkin, and an order
             form.""", flow(("in nine days?", "cold"), ("the card, filled in", "hi"), ("the sixth of March", "ok"), box_w=150), "an order form instead of a napkin"),
        step("No tool at all", "No tool at all",
             """What is the opposite of cold? For that, nobody needs a calculator. Does our model notice? Yes, it leaves all the cards on the table, and answers by itself. The answer is a bit long-winded, but it says warm. That sounds like a small thing, but it is not. Imagine somebody who has just got a new hammer, and now treats everything like a nail. Each needless call costs time, and perhaps money. So whoever tests an assistant with tools should also ask questions for which no tool is needed. We have three of those among our eleven, and it gets all three
             right.""", flow(("the opposite of cold?", "cold"), ("no card", "dim"), ("warm", "ok"), box_w=155), "not everything is a nail"),
        step("Check what was filled in", "Check what was filled in",
             """The form is tidy, but is the content right, too? The field for the date might say, the ninth of March. That is a date for you and me, but not for our function. Or a field stays empty. Or the model invents a tool that does not exist, a weather service, for example. So before we run anything, we check it. And as before, we do not just say no. We say which field is missing, or which tools there really are. This text goes back to the model, and it can try again. A good shop assistant would do the same: we do not have that one, but we have these
             three.""", dict(type="grid", rows=[["not a proper date"], ["missing: day"], ["there is no such tool"]], row_labels=["the ninth of March", "an empty field", "weather"], cell_w=165, marks={"0,0": "bad", "1,0": "bad", "2,0": "bad"}), "first check, and only then run"),
        step("Good cards and bad cards", "Good cards and bad cards",
             """Now an experiment. We take the same tools and the same model, and change only the text on the cards. The names are now tool A, tool B and tool C, and for each of them it says: a useful tool. That is about what many programmers write in a hurry. What happens? With the good cards, the choice was right eleven times out of eleven. With the bad ones, it is four. And instead of eight right answers, there are two. Nothing is broken. The model is simply groping in the dark, because it sees nothing but the card. These few words are the most important lines in the whole
             program.""", bars([("good cards", 11, "ok", "11 of 11"), ("bad cards", 4, "bad", "4 of 11")], w=280, top=11, title="the right choice"), "the same tools, with different words on them"),
        step("Good cards and bad cards", "What to remember",
             """To sum up. A tool is an ordinary function with a card. On the card, it says what the tool does, and what it needs. The model decides whether it needs one, and which, and fills in the form. Your program checks it, runs it, and gives back the result, or a helpful complaint. Take your time over the words on the card, and write them as if for a new colleague. And test questions that need no tool as well. So far, one tool was enough each time. But often, one step only leads to the next. For that, we need a loop, and this is how a tool user becomes an
             agent.""", flow(("a good card", "ok"), ("a check", "hi"), ("a clear answer", "ok"), box_w=140), "write each card as if for a new colleague"),
    ]
