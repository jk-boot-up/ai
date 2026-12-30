"""The story of a real model on its first day in a shop."""

from course import bars, flow, step

TITLE = "The Agent Loop"
SUBTITLE = "Six chairs and a folding table, what does that cost? A real model finds it out by itself, step by step, and with a wrong turning or two."
ABOUT = """
The loop is the same as in the version by hand: think, act, look at the result. But now, a real language model does the thinking. It works in a small shop, knows nothing about the articles, and has four tools.

You see that it likes to talk about what it is going to do, and how a small form gets it to act. You see it take wrong turnings and find its way back. And you see where it fails.
"""
WORDS = [("ReAct", "think and act in turns, one after the other"), ("structured output", "a form that the model has to fill in"), ("trajectory", "the whole way from the question to the answer, step by step"), ("recovery", "making a mistake, reading what was wrong, and doing it differently"), ("step limit", "how many rounds are allowed")]
CODE = ["find", "details", "calculate", "answer", "only_talks", "work", "right", "exam"]
CASES = [("Calls of the model for a task with s steps", "O(s)", "O(s)", "as many as the limit allows"), ("Words to read in all", "O(s)", "O(s²), the whole story is read every time", "O(s²)"), ("Space", "O(s)", "O(s)", "O(s)")]
NOTE = "The model is a small open one on a laptop, and what it says is kept in the file answers.json. Large models take fewer wrong turnings, but the loop around them looks just the same."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Letting the model decide whether it acts or only talks", "A small model then likes to announce what it is going to do. Give it a form with a field for the tool."), ("Giving an error message that does not help", "Use find first, to get the number: this one sentence has saved the day here"), ("Too tight a limit", "With five rounds, only half of the tasks are solved. Look at how many steps a good solution needs.")]
USE = ["If the way to the answer is not known beforehand, and mistakes do no harm"]
AVOID = ["If a mistake cannot be undone. Then a person has to look at it before the last step."]
EXERCISES = [("For six chairs and a folding table, eight tools were used. Which were necessary?", "Five: finding both, reading the details of both, and calculating once."), ("Why does the model have to write down a thought before each step?", "So that it says to itself what it already knows, and what is still missing."), ("Two of eight tasks go wrong. Who would notice this in real life?", "Nobody, unless somebody checks. The wrong answers sound just as friendly.")]
SOURCES = ["Yao and others, *ReAct: Synergizing Reasoning and Acting in Language Models*, 2022; Yao and others, *τ-bench*, 2024."]
HERO = 3


def steps():
    return [
        step("The first day", "The first day",
             """It is the first day in a small shop. The new colleague is a language model. It is friendly, and it speaks well, but it knows nothing about the shop. There are eight articles: lamps, tables, chairs, and a blanket. And there are four tools. One finds the number of an article. One shows the price and the stock. One calculates. And with the last one, it gives the answer to the customer. Eight customers are already waiting. Nobody has told it in which order to use the tools. It has to find that out by itself, just like our seeker in the strange
             flat.""", dict(type="grid", rows=[["finds the number"], ["price and stock"], ["calculates"], ["tells the customer"]], row_labels=["find", "details", "calculate", "answer"], cell_w=165, marks={"0,0": "hi", "1,0": "hi", "2,0": "hi", "3,0": "ok"}), "four tools, and no instructions about the order"),
        step("Only talking", "Only talking",
             """What do three floor lamps cost together? The model says: I need to find the numbers of the floor lamps, and then calculate the total cost. Let me find them first. That sounds excellent. And then? Nothing. It only talked, and did not touch a single tool. It was like that with all eight customers. You surely know somebody like that, too. So we give it a form. In every round, there are three fields: what are you thinking, which tool are you using, and what goes into it. All of them have to be filled in. So it still may talk, but it cannot get away without
             acting.""", dict(type="grid", rows=[["first I need the number"], ["find"], ["floor"]], row_labels=["thought", "tool", "input"], cell_w=195, marks={"0,0": "cold", "1,0": "hi", "2,0": "hi"}), "whoever fills in the form has to act"),
        step("Think, act, look", "Think, act, look",
             """Now it works. First, it thinks: I need the number of the lamp. It uses find, and gets number A ten. Then it thinks: now I need the price. It uses details, and reads: forty-nine euros, three in stock. Then it calculates three times forty-nine, and gets a hundred and forty-seven. And at last, it tells the customer. Nobody has told it this order. After every result, it has asked itself: what do I know now, and what is still missing? It is the same loop as with the lost key. Only that the thinking is no longer done by our rules, but by a
             model.""", flow(("find: A10", "hi"), ("details: 49 euros", "hi"), ("3 times 49", "hi"), ("147 euros", "ok"), box_w=135), "after each result: what is still missing?"),
        step("A longer way", "A longer way",
             """Six wooden chairs and a folding table. What does the new colleague do? They are in a hurry, and simply guess a number. They end up with the lamp. They guess again, and there is no such article. But the tool does not just say no. It says: use find first, to get the number. And then something nice happens. The model thinks: I need to use find. From then on, it does everything properly. The chairs forty-five euros each, the table sixty, together three hundred and thirty. Correct! It took eight tools, where five would have been enough. But it found its own way out of the
             mess.""", flow(("guessed", "bad"), ("use find first", "hi"), ("found", "ok"), ("330 euros", "ok"), box_w=125), "one helpful sentence, and it finds its way back"),
        step("Learn from mistakes", "What the tools say",
             """Let us look at that sentence again, because it is worth gold. There is no article called lamp. Use find first, to get the number. The first part says what was wrong. The second part says what to do. Many programs only say, error four hundred and four. A person already gets annoyed with that, and a model is completely lost. The same with the search. If somebody looks for something bright, it answers: try a single word, such as lamp or table. So when you write a tool for an agent, do not only think of the case where everything works. The mistakes are where it
             learns.""", dict(type="grid", rows=[["error", "gives up, or guesses"], ["use find first", "does it right"]], row_labels=["bad", "good"], col_labels=["the tool says", "the model"], cell_w=150, marks={"0,0": "bad", "0,1": "bad", "1,0": "ok", "1,1": "ok"}), "say what was wrong, and what to do"),
        step("How long may it work", "How long may it work?",
             """How many rounds do we allow? With three, it solves nothing at all. That is hardly enough for the shortest way. With five, it is four of the eight tasks. With seven, five. With nine, six. And with twelve, it stays at six. So more time does not always help. At some point, whoever has not found the answer yet will not find it later, either. It is useful to know this number. If the limit is too low, you stop good work. If it is too high, you pay for running in circles. Here, nine rounds would be a good
             choice.""", bars([("3 rounds", 0.05, "bad", "0 of 8"), ("5 rounds", 4, "hi", "4 of 8"), ("7 rounds", 5, "hi", "5 of 8"), ("9 rounds", 6, "ok", "6 of 8"), ("12 rounds", 6, "ok", "6 of 8")], w=270, top=8), "more time only helps up to a point"),
        step("Where it goes wrong", "Where it goes wrong",
             """And the other two? Somebody asks about the garden chair. The model guesses a number, gets the lamp by accident, and says: the floor lamp is available. It did not notice that this was not the question at all. And with the two desk lamps and the blanket, it searches for both at the same time, finds only the blanket, and in the end charges for that twice. Seventy euros, it says, kindly and firmly. It should be eighty-five. That is the uncomfortable part. A wrong answer sounds exactly like a right one. So if money depends on it, somebody has to
             check.""", dict(type="grid", rows=[["the floor lamp is available"], ["70 euros, not 85"]], row_labels=["the garden chair?", "2 lamps, 1 blanket?"], cell_w=190, marks={"0,0": "bad", "1,0": "bad"}), "wrong, but just as friendly"),
        step("A longer way", "What to remember",
             """To sum up. An agent with a language model runs in the same loop as any other: think, act, look. Give it a form, so that it acts, and does not only announce things. Let it write down a thought before each step. Write tools that say what was wrong, and what to do next. Set a limit, but find out first how many steps are needed. And do not trust an answer because it sounds friendly. A small model already manages six of eight tasks in this way. But tomorrow, it will have forgotten all its customers. It could do with a good
             memory.""", flow(("think", "cold"), ("act", "hi"), ("look", "ok"), back="until the answer is there", box_w=125), "the loop stays the same, and the model thinks"),
    ]
