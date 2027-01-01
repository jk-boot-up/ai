"""The story of a waiter who still knows you tomorrow, and never forgets an allergy."""

from course import flow, step

TITLE = "Agent Memory"
SUBTITLE = "Mara tells the waiter that she is allergic to nuts. Tomorrow, he should still know it. But what may he write down, what must never get lost, and how does she get out of his notebook again?"
ABOUT = """
A language model forgets everything after each call. An assistant that knows its guests needs a notebook, and your program has to keep it.

The waiter in this project picks the facts out of what a guest says, writes them into a file, and reads them before each answer. An allergy is treated with special care: it is never overwritten, and Java itself takes the dangerous cakes off the card.
"""
WORDS = [("long-term memory", "what is still known tomorrow, kept in a file or a database"), ("short-term memory", "the conversation so far"), ("fact", "a short note with a kind and a value"), ("to extract", "to pick the facts out of a text"), ("the right to be forgotten", "people may have their data deleted")]
CODE = ["Waiter.listen", "Waiter.answer", "Notebook.add", "Card.safeFor"]
CASES = [("Finding the notes of one guest", "O(1) to O(log n)", "O(log n)", "O(log n), by the name of the guest"), ("What the model reads with n facts", "a few words", "O(n)", "too much, so only keep what is needed"), ("Calls to the model for each message", "one to answer", "two: listen and answer", "two, and the listening one thinks for a while")]
NOTE = "The simple rival is a form: name, allergies, drink. If you really need an allergy for certain, ask for it with a form. Nobody has to guess then."
MISTAKES = [("Leaving an allergy to the model", "It called an apple cake safe, although an allergy to apples was in its notes. Let Java take it off the card"), ("Overwriting everything with the newest", "For a favourite drink, that is right. For an allergy, it is dangerous"), ("Writing down what was never said", "Check that the word is really in the message"), ("Keeping everything for ever", "Collect only what you need, show it to people, and delete it if they ask for it")]
USE = ["Assistants that see the same people again", "Preferences that change now and then"]
AVOID = ["Facts that must be certain: take a form", "Anything that people would not want to have written down"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to say something else to the waiter, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB. Each message takes 10 to 20 seconds on a computer with 8 GB.", "ollama pull qwen3:1.7b\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a message, the rules or the card. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("What happens if Mara says that she is no longer allergic to nuts?", "Nothing is removed, since an allergy is only ever added. For that, a person should ask again, and then delete it on purpose."), ("Why is the whole file first written under another name?", "If the power fails while writing, the old notes are still complete. Half a file would be worse than an old one."),
             ("Table 4 is not a person. What would be better in a real café?", "A login or a guest card. Otherwise the next guest at the table gets Mara's notes.")]
SOURCES = ["The café and its guests are invented. The model is Qwen3 with 1.7 billion numbers, run by Ollama. Its answers are quoted as they came."]
HERO = 1


def steps():
    return [
        step("Without notes", "The waiter who forgets everything",
             """Mara likes to go to a small café, and she is allergic to nuts. Which cake can I eat, she asks. The waiter is a language model, and recommends the apple cake. That is right, but only by luck! He knows nothing about nuts. On an earlier attempt, he cheerfully offered her the nut cake. And even if she tells him today, he will have forgotten it tomorrow. A model remembers nothing between two calls. What it seems to remember is only the conversation that we send along. When the program ends, that is gone as well. So our waiter needs what good waiters have. A notebook.""",
             flow(("I am allergic", "cold"), ("the program ends", "hi"), ("all forgotten", "bad")), "a model remembers nothing by itself"),
        step("Listening", "What is worth a note?",
             """Should he write down every word? Then the notebook would soon be full of chatter about the weather. So we tell him what matters in a café. The name, allergies, and the favourite drink. After each message, the model picks out such facts. Hello, I am Mara. Note: name, Mara. I am allergic to nuts. Note: allergy, nuts. I love tea. Note: favourite drink, tea. Is it going to rain today? There is nothing to write down. And Java checks each note: is this word really in the message? If not, it was invented, and is thrown away.""",
             dict(type="grid", rows=[["I am Mara", "name: Mara"], ["allergic to nuts", "allergy: nuts"], ["I love tea", "drink: tea"], ["will it rain?", "nothing"]], marks={"0,1": "ok", "1,1": "ok", "2,1": "ok", "3,1": ""}), "only what matters, and only what was said"),
        step("The next morning", "Good morning, Mara",
             """The program is stopped, and started again the next morning. Only the file is left. Mara sits down and asks: which cake can I eat? The lemon cake, says the waiter. Do you still know my name? Yes, you are Mara. How does he do it? Before each answer, Java opens the notebook, and puts her notes into the instructions. So the model reads them as if for the first time, each time. At table seven, another guest asks the same: do you know my name? And he does not. That is important. Each guest has a page of their own, and nobody reads the page of somebody else.""",
             flow(("who is asking?", "cold"), ("her notes", "hi"), ("the answer", "ok")), "read the notes before each answer"),
        step("People change", "New, or in addition?",
             """A week later, Mara says: I drink coffee now, tea is boring. What should happen to the old note? For a drink, it is easy. The new one replaces the old one. Otherwise, the notebook would say both at some point, and the waiter would be confused. But with an allergy, the same rule would be terrible. On one attempt, our model misunderstood the coffee, and noted it as an allergy. And the nuts were overwritten! Imagine the next cake. So for allergies, there is another rule. They are only ever added, and nothing disappears by itself. Ask for each kind of fact: what is the worst that can happen?""",
             dict(type="grid", rows=[["tea", "coffee"], ["nuts", "nuts, apples"]], row_labels=["drink: replace", "allergy: add"], col_labels=["before", "after"], marks={"0,0": "", "0,1": "cold", "1,0": "hi", "1,1": "ok"}), "not every fact may be overwritten"),
        step("People change", "The cake that is not on the card",
             """Mara is also allergic to apples. It was in the notes, and the model had read it. And it said all the same: the apple cake is safe for you. That was in one of our trials, and it gave us a fright. A note is no guarantee, for a model can overlook it. So we have changed the plan. Java knows what is in each cake. Before the model is asked, Java takes everything with nuts and apples off the card. What is left is the lemon cake. And so the model recommends the lemon cake. It cannot do anything wrong, because it does not even know about the others. If something must never happen, do not ask for it nicely. Make it impossible.""",
             flow(("all cakes", "cold"), ("Java removes the dangerous ones", "hi"), ("the model recommends", "ok")), "make it impossible, do not ask for it nicely"),
        step("Please forget me", "Tear out my page",
             """One day, Mara says: please delete everything about me. May she ask for that? Of course. In many countries, it is even the law. For us, it is one line, because all of her notes are in one place, under her name. Her page is torn out, and the file no longer contains her name. It gets difficult if you have scattered such notes everywhere. In log files, in copies, and in old conversations. So think about deleting before you start to collect. An allergy is a matter of health, and that is especially sensitive. Write down only what you really need, and let people see what you know about them.""",
             flow(("please forget me", "cold"), ("one page", "hi"), ("gone", "ok")), "plan the deleting before the collecting"),
        step("The next morning", "What to remember",
             """To sum up. A model forgets everything, and your program has to keep the notebook. Decide which kinds of facts you need, and check that they were really said. Read the notes before each answer, and only those of this guest. New facts replace old ones, but not if a loss would be dangerous. Whatever must be certain is done by Java, and not by the model. And whoever wants to be forgotten is forgotten. Then Mara comes back, gets her lemon cake and her coffee, and feels at home.""",
             flow(("listen", "cold"), ("note it with care", "hi"), ("read it before you answer", "ok")), "a good waiter has a good notebook"),
    ]
