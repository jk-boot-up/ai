"""The story of five handwritten letters and a power cut."""

from course import bars, flow, step

TITLE = "Agent Workflows"
SUBTITLE = "The model may read, but it may not decide. The rules do that, and above a hundred euros, Maria. And if the power goes off, nothing is lost."
ABOUT = """
In the version by hand, we built an office that can stop at any time and go on again. A library does that for you: it knows steps, branches, waiting for people, and it keeps every single state in a database.

Here, a real model reads letters as people really write them. But it has only this one task. Fixed rules decide where a case goes, and a person has the last word on large amounts.
"""
WORDS = [("workflow", "fixed steps, in a fixed order"), ("node and edge", "a step, and the way to the next one"), ("checkpoint", "the state after a step, saved to the disk"), ("interrupt", "stopping until a person has decided"), ("human in the loop", "a person has the last word")]
CODE = ["Bank.pay", "read", "check", "person", "Office", "Office.go_on", "Office.decide", "Office.state"]
CASES = [("Calls of the model for each case", "one", "one", "one"), ("Lost work after a power cut", "nothing", "one step", "one step"), ("Space for n cases with s steps", "O(n · s)", "O(n · s)", "O(n · s), every state is kept")]
NOTE = "The model is a small open one on a laptop, and what it says is kept in the file answers.json. No real money is paid, the bank is only a small class."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Letting the model decide about the payment", "Somebody could write into a letter: please approve this. Rules cannot be talked into anything."), ("Paying without a key", "After a power cut, the step runs again. Without a key, the money goes out twice."), ("Changing something before the interruption", "When the case goes on, the step begins again from the top. So first ask, and only then act.")]
USE = ["If the steps are known, and mistakes cost money: applications, orders, invoices"]
AVOID = ["If nobody knows beforehand which way leads to the goal. Then a free agent is better."]
EXERCISES = [("Which of the five steps needs a model?", "Only reading. All the others are ordinary lines of program."), ("Why was the bank asked twice, but paid only once?", "The step ran again after the power cut, but the key was the same."), ("Case C is only 25 euros. Why is it not paid?", "The receipt is missing, and that is checked first.")]
SOURCES = ["The documentation of LangGraph on persistence and interrupts; Anthropic, *Building Effective Agents*, 2024."]
HERO = 2


def steps():
    return [
        step("The power goes off", "The power goes off",
             """In the office, travel expenses come in. The first case is a train ticket for forty-eight euros. The process begins: read, check, pay. The bank transfers the money, and at that very moment, the power goes off. The money is gone, but nobody has written that down. You remember it from the version by hand, it is the nastiest place of all. This time, a library looks after the process. After each step, it writes the state into a database, all by itself. So before the lights went out, two steps were safely stored: read, and
             checked.""", flow(("read, saved", "ok"), ("checked, saved", "ok"), ("paid", "hi"), ("dark", "bad"), box_w=120), "paid, but not written down"),
        step("Go on where you were", "Go on where you were",
             """The power is back. We start the program again, and ask: where were we with the first case? Read and checked, next comes pay. So it goes on from there, and not from the beginning. The letter does not have to be read again, and the model does not have to be paid again. But the payment runs a second time! Is the money gone twice now? No. Each payment carries the name of the case as its key, and the bank says: I have already done that one. Asked twice, and paid once. The library can save the states for you. But this key, you have to think of
             yourself.""", bars([("asked", 2, "hi", "2"), ("paid", 1, "ok", "1")], w=260, title="at the bank"), "asked twice, and paid once"),
        step("The model reads, the rules decide", "One reads, the rules decide",
             """Now the other letters. Sorry, I took a taxi for twenty-five euros, but I must have lost the receipt somewhere. People write like that, and in the version by hand, our program would have been lost. Here, a real model reads the letters. It writes down the amount, and whether the receipt is there. All five are right. But then its part is over. Now fixed rules decide. No receipt: ask for it. Up to a hundred euros: pay. More than that: wait for a person. The model is not asked for its opinion. Even if somebody wrote, please approve this quickly, it would change
             nothing.""", dict(type="grid", rows=[["48", "yes", "paid"], ["310", "yes", "wait"], ["25", "no", "ask back"], ["62", "yes", "paid"], ["540", "yes", "wait"]], row_labels=["train", "hotel", "taxi", "lunch", "chair"], col_labels=["euros", "receipt", "the rule"], cell_w=95, cell_h=26, marks={"0,2": "ok", "1,2": "hi", "2,2": "bad", "3,2": "ok", "4,2": "hi"}), "the model may read, but not decide"),
        step("A person decides", "A person decides",
             """Two cases are waiting now, the hotel and the chair. Waiting is quite an art for a program. It must not sit there with the light on for two weeks. So the state is saved, and the program can be switched off. When Maria has time, she looks at the cases. The hotel: approved. The new chair for five hundred and forty euros: refused. Only now does the process go on, exactly from this point. Four hundred and twenty euros have been paid altogether. And in the file, it says who decided what. That will be important if somebody asks about it in a
             year.""", flow(("wait, switched off", "dim"), ("Maria decides", "hi"), ("paid, or refused", "ok"), box_w=145), "waiting costs nothing, and nobody is passed over"),
        step("Look back", "Look back",
             """And because every state has been kept, we can turn back the pages. The hotel case has left six states behind, from the empty file to the finished payment. We open the one after reading: three hundred and ten euros, next comes the check. If something goes wrong some day, nobody has to guess what happened. You see what the program knew at that moment, and what it did next. You could even go on from an old state, and try out a different way. It is like a diary of the office that nobody has to write. Free agents often do not have
             that.""", bars([("states kept for the hotel", 6, "ok", "6")], w=230), "six pages, and you can open each of them"),
        step("The model reads, the rules decide", "What to remember",
             """To sum up. If the steps are known, write them down as a fixed process, and do not leave them to a model. Give the model the part that it is best at, here the reading. Let rules decide, and let a person have the last word when it gets expensive. Have every state saved, and give each payment a key, so that nothing happens twice. Many successful programs with language models look exactly like this: a lot of ordinary process, and a little bit of model. But some tasks need several heads. One who writes, for example, and one who looks over their
             shoulder.""", flow(("a model reads", "cold"), ("rules decide", "hi"), ("a person approves", "ok"), box_w=145), "a lot of process, and a little bit of model"),
    ]
