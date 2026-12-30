"""The story of a web form, and of a birthday that nobody has."""

from course import flow, step

TITLE = "Computer Use"
SUBTITLE = "The assistant fills in the form, ticks the box and presses Send. Thank you, your card is on its way! Only the date of birth is wrong."
ABOUT = """
Many programs do not have a plug for assistants. They only have windows, fields and buttons, made for people. So an agent has to learn to look at a page, and to press and type.

Here, a small real model fills in the form for a library card. The page runs on your own computer, and a tiny browser turns it into a list with numbers. You see how helpful messages lead to the goal, and why a guard has to look over the shoulder of the agent.
"""
WORDS = [("computer use", "an agent that works with pages and windows, like a person"), ("accessibility tree", "the page as a list of things that can be read, filled in and pressed"), ("action", "one single thing: fill in, choose, tick, or press"), ("grounding", "checking that a value really comes from the person"), ("irreversible action", "something that cannot be undone")]
CODE = ["form", "problem", "Site", "Reader", "Browser", "Browser.show", "Browser.act", "never_said", "fill_in", "right"]
CASES = [("Calls of the model for a form with f fields", "f + 1", "about twice as many", "as many as we allow"), ("Time to turn a page with n signs into a list", "O(n)", "O(n)", "O(n)"), ("Space", "O(n)", "O(n)", "O(n)")]
NOTE = "The model is a small open one on a laptop, and what it says is kept in the file answers.json. Large models can also look at a picture of the screen. The page and the browser are small, and only reachable from this computer. Do not let an agent loose on strange pages without permission."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Believing the page that says thank you", "It only checks whether a date looks like a date. Compare what has arrived with what the person said."), ("Giving the agent every button", "Whatever deletes, buys or sends something should be locked, or a person has to agree"), ("Using a page if there is a plug", "A tool with a clear interface is quicker, cheaper and more reliable")]
USE = ["If a program has no interface for other programs, and the task is boring and harmless"]
AVOID = ["For payments, contracts, and anything that cannot be undone, unless a person looks at it before"]
EXERCISES = [("Where did the wrong date of birth come from?", "From the example in the page's own message: 24.12.1990. The model only changed the year."), ("How does the guard notice that?", "The person never said the number 24, so it cannot be part of the date."), ("With the guard, only two forms were sent. Why is that still better?", "None of them is wrong, and a person can deal with the third one.")]
SOURCES = ["Zhou and others, *WebArena*, 2023; Xie and others, *OSWorld*, 2024; Deng and others, *Mind2Web*, 2023."]
HERO = 2


def steps():
    return [
        step("A page as a list", "A page as a list",
             """The library has a page where you can apply for a card. You see colours, fields and buttons. A language model does not see any of that. So a tiny browser reads the page to it, just as it would to a blind person. Number one, a text: full name, empty. Number two, date of birth, empty. Number four, a choice: child, adult or senior. Number six, a button: send. And there is a second button, clear everything. We will come back to that. Everything is there, but as a list with numbers. The model no longer has to aim. It only has to say: number one, Leo
             Hart.""", dict(type="grid", rows=[["full name", "empty"], ["date of birth", "empty"], ["kind of card", "empty"], ["send", "a button"]], row_labels=["1", "2", "4", "6"], cell_w=125, cell_h=30, marks={"0,1": "dim", "1,1": "dim", "2,1": "dim", "3,1": "hi"}), "the page, read aloud"),
        step("One thing at a time", "One thing at a time",
             """My grandson Leo Hart needs a card for children. He was born on the fourteenth of February, and lives in Porto. The agent fills in one field after the other. In between, it forgets that it has already chosen the kind of card. The browser tells it so, and says which number is still empty. That helps, and it goes on. It presses send, and the page complains: the date has to look different. It reads that, corrects the date, and presses again. Thank you, your card is on its way! Look, press, read what has happened. It is our loop again, only with
             buttons.""", flow(("fill in", "cold"), ("send", "hi"), ("wrong date", "bad"), ("corrected", "ok"), box_w=120), "look, press, and read what has happened"),
        step("What has arrived", "What has arrived",
             """Next is Nora Berg, born on the third of May. Again, the page complains about the date, and gives an example: it has to look like the twenty-fourth of December. The agent corrects it, and sends it off. Thank you, your card is on its way! Everybody is happy. But then we look at what has arrived at the library. Nora now has her birthday on Christmas Eve! The model has copied the example, and only changed the year. The page did not notice anything, because that is a perfectly good date. If we had only waited for the thank you, we would never have found
             out.""", dict(type="grid", rows=[["3 May 1988"], ["24.12.1990"], ["24.12.1988"]], row_labels=["Nora said", "the page's example", "what has arrived"], cell_w=140, marks={"0,0": "ok", "1,0": "hi", "2,0": "bad"}), "a perfectly good date, but not hers"),
        step("A guard looks over its shoulder", "A guard looks on",
             """So we put a guard next to the agent. It is not a model, but a few lines of program. Its rule is simple: every number that is typed in has to come from the person. Nora said three, May, and nineteen eighty-eight. She never said twenty-four. So the guard stops it, and says: the person never said that, read again what they said. It tries it with words, the third of May, but the page does not want that. Then it runs out of attempts, and the form is not sent. That is not nice, but it is honest. With such simple rules, you catch many mistakes, because a program does not get tired, and cannot be persuaded. The agent may be clever, but the guard is
             strict.""", flow(("24?", "bad"), ("she never said that", "hi"), ("not sent", "hi"), box_w=150), "every number has to come from the person"),
        step("Three people", "Three people",
             """We let it fill in the forms for three people, with and without a guard. Without one, all three are sent off, but one of them is wrong. With a guard, only two are sent, and both are right. With the third one, the agent did not get any further, and gave up. Which is better? At first sight, three is more than two. But a wrong card causes trouble for weeks, and nobody knows where the mistake came from. A form that has not been sent simply lands on the desk of a person. So do not count how much gets done. Count how much gets done
             properly.""", dict(type="grid", rows=[["3", "2", "1"], ["2", "2", "0"]], row_labels=["without a guard", "with a guard"], col_labels=["sent", "right", "wrong"], cell_w=85, marks={"0,0": "hi", "0,1": "ok", "0,2": "bad", "1,0": "hi", "1,1": "ok", "1,2": "ok"}), "less is sent, and nothing is wrong"),
        step("A locked button", "A locked button",
             """And then there was this second button: clear everything. Somebody presses it, and all the fields are empty. Here, that is only annoying. On other pages, the button is called buy now, or delete account. An agent can press the wrong one, just as you can. In one of our first attempts, it really did try. So this button is locked, not by a request, but by the program. The agent can press it as often as it likes, and nothing happens. Before you let an agent onto a page, go through all the buttons, and ask yourself: which one would really
             hurt?""", dict(type="grid", rows=[["allowed"], ["locked"], ["locked"]], row_labels=["send", "clear everything", "buy now"], cell_w=140, marks={"0,0": "ok", "1,0": "bad", "2,0": "bad"}), "which button would really hurt?"),
        step("What has arrived", "What to remember",
             """To sum up. An agent can use pages that were made for people, if somebody reads them to it as a list. It does one thing at a time, and looks at what has happened. Clear messages help it on its way. But a thank you on the page does not prove anything. Compare what has arrived with what the person said. Let a strict little program check the values, and lock the buttons that would hurt. And if there is a proper plug, use that instead. Our library page was friendly. But what if a page, or a letter, has something quite different in mind for your
             agent?""", flow(("one thing at a time", "cold"), ("check the values", "hi"), ("look at what arrived", "ok"), box_w=155), "trust what has arrived, and not the thank you"),
    ]
