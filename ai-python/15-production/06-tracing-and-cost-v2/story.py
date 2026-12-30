"""The story of receipts in a common language."""

from course import bars, flow, step

TITLE = "What Did This Answer Cost?"
SUBTITLE = "Six questions to a library, twenty-four steps, and a receipt for each of them. One question is far more expensive than the others."
ABOUT = """
We wrote our first receipts in our own way, and nobody else could have read them. There is a common format for them, called OpenTelemetry. Programs in all languages write it, and many finished tools draw charts from it.

A help desk with real models searches, writes and checks, and leaves a receipt for every step. You find out who reads the most, which question was the most expensive one, and why you should not trust a check only because it says yes.
"""
WORDS = [("span", "one step, with its beginning, its end, and some notes"), ("trace", "all the steps that belong to one question"), ("attribute", "a note on a step, such as the number of pieces read"), ("exporter", "takes the finished steps to a tool with charts"), ("redaction", "blacking out private things before they are written down")]
CODE = ["Desk", "Desk.model", "Desk.search", "Desk.answer", "Drawer", "receipt", "by_step", "without_numbers"]
CASES = [("Extra time for each step", "O(1)", "O(1)", "O(1), next to the model itself"), ("Space for q questions with s steps", "O(q · s)", "O(q · s)", "O(q · s), so often only a part of them is kept"), ("Time to find all the steps of a question", "O(s), with an index", "O(n)", "O(n), if you look through all of them")]
NOTE = "The prices are an example. Your own computer costs nothing for each piece, but the words that are read and written cost time there, too."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Inventing your own names for the fields", "Use the agreed ones, and finished tools will understand them straight away"), ("Writing down whole letters from customers", "Receipts are read by many people. Black out what is private before it is written, not afterwards."), ("Believing a check that always says yes", "Give it a few wrong answers now and then. If it still says yes, it is of no use.")]
USE = ["For every assistant that takes more than one step before it answers"]
AVOID = ["For a small experiment on your own table, where you can simply print what happens"]
EXERCISES = [("The question about the founder costs 0.109 cents, and the one about the opening hours 0.029. Why?", "The search found the long page about the history, and it was read twice: for writing, and for checking."), ("How do you know which steps belong to the same question?", "They all have the same number, the one of the trace."), ("The check confirmed all six answers. Is everything all right, then?", "No. One of them only said that it depends. The check says yes too easily.")]
SOURCES = ["The OpenTelemetry semantic conventions for generative AI; Sigelman and others, *Dapper, a Large-Scale Distributed Systems Tracing Infrastructure*, 2010."]
HERO = 3


def steps():
    return [
        step("One question, four steps", "One question, four steps",
             """Somebody asks the library: when are you open? The answer comes in one sentence. From Tuesday to Saturday, from ten to eighteen. But behind it, there is more than you would think. First, the desk searches for suitable pages. Then the model writes an answer. And then it is asked once more: is that really what the papers say? Around all of it, there is one large step, the question itself. Each of them gets a receipt, with a beginning and an end. And all four carry the same number. So you can find them again later, even if they ran on three different
             computers.""", flow(("search", "cold"), ("write", "hi"), ("check", "ok"), box_w=130), "three steps inside one question"),
        step("A common language", "A common language",
             """What does such a receipt say? The name of the model, how many pieces it has read, and how many it has written. For the opening hours, eighty-four were read, and nineteen written. That makes less than a fiftieth of a cent. The names of these fields are not our own invention. People all over the world have agreed on them, like on the plug for a charger. If you keep to them, you can connect a finished tool tomorrow, with charts and alarms, and it understands everything. And if you do not like it, you simply plug in a different
             one.""", dict(type="grid", rows=[["84"], ["19"], ["0.018"]], row_labels=["pieces read", "pieces written", "cents"], cell_w=120, marks={"0,0": "cold", "1,0": "hi", "2,0": "ok"}), "agreed names, like a plug that fits everywhere"),
        step("Who reads, and who writes", "Who reads, and who writes",
             """Now we add up all six questions. For writing the answers, the model read eight hundred and forty-four pieces, and wrote a hundred and twenty-seven. For checking, it read even more, nine hundred and twenty-eight, and wrote only twenty, because it just says yes or no. So most of what we pay for is reading, and not writing. Many people are surprised by that. They try to make the answers shorter. But an answer is only the tip of the iceberg. Under the water, there are all the pages that were put in front of it. And they are read
             twice.""", bars([("write: read", 844, "cold", "844"), ("write: written", 127, "hi", "127"), ("check: read", 928, "cold", "928"), ("check: written", 20, "hi", "20")], w=250, title="pieces"), "most of it is reading"),
        step("The most expensive question", "The most expensive question",
             """Which question costs the most? The receipts know. It is this one: who founded the library, and what happened after that? It costs more than three times as much as the one about the opening hours. Why? We follow its number, and find the search. It brought the long page about the history of the house. The same story is told there again and again. Without receipts, you would only have seen that the bill at the end of the month is too high. With them, you know which page somebody should shorten. That is the difference between grumbling and
             repairing.""", bars([("the founder", .109, "bad", "0.109"), ("a late book", .039, "hi", "0.039"), ("opening hours", .029, "ok", "0.029")], w=260, title="cents for one question"), "one long page makes it expensive"),
        step("Only one page", "Only one page",
             """So we try to save. Instead of two pages, the desk now gets only the best one. The bill falls from zero point two five one to zero point two three zero. That is less than we had hoped for. Why? Because the long page about the history is still in there, and it is the best one for its question. That is typical. You turn a screw that seems obvious, and little happens, because the money is somewhere else. Measure first, then turn, and then measure again. The check, by the way, has confirmed all six answers, both times. That sounds
             good.""", bars([("two pages", .251, "hi", "0.251"), ("one page", .230, "ok", "0.230")], w=270, top=.28, title="cents for six questions"), "a little cheaper, but the long page is still there"),
        step("A check that says yes to everything", "A check that says yes",
             """But is it? We look at one answer more closely. What does it cost if my book is late? With two pages, the model said that this depends on the policy of the library. That is no help at all. The page clearly says twenty cents a day. With only one page, it found the twenty cents. So less was even better here. And the check? It said yes both times. It is like a teacher who writes well done under every exercise. A receipt shows you what happened, and what it cost. Whether it was any good, you have to find out in a different
             way.""", dict(type="grid", rows=[["it depends", "yes"], ["20 cents a day", "yes"]], row_labels=["two pages", "one page"], col_labels=["answer", "the check"], cell_w=130, marks={"0,0": "bad", "1,0": "ok", "0,1": "bad", "1,1": "ok"}), "well done, under every exercise"),
        step("Nothing private", "Nothing private",
             """One last thing. Somebody writes: my number is, and then a telephone number, can you call me when the book is there? If that ends up on the receipt, it is suddenly in a tool that half of the company can look into. So the desk blacks it out, before anything is written down. The receipt only says: my number is hidden. That has to happen at the very beginning. What has once been written down is copied, saved, and forgotten in some corner. You cannot get it back. A good receipt knows what a question has cost, and not who has asked
             it.""", flow(("a telephone number", "bad"), ("black it out", "hi"), ("write it down", "ok"), box_w=145), "first black it out, and only then write it down"),
        step("The most expensive question", "What to remember",
             """To sum up. Every step leaves a receipt, and all the receipts of one question carry the same number. Use the agreed names, so that finished tools can read them. Most of the cost is reading. Look for the most expensive questions, and follow them down to the page that causes it. Black out what is private before you write it down. And do not trust a check that says yes to everything. But then, how do you know whether an assistant is really good? And how do you make sure that a small change does not secretly make it
             worse?""", flow(("a receipt for each step", "cold"), ("find the dear one", "hi"), ("repair it", "ok"), box_w=155), "follow the number down to the cause"),
    ]
