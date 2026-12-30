"""The story of an order desk, and of a referee who opens the books."""

from course import bars, flow, step

TITLE = "Did It Reach the Goal?"
SUBTITLE = "Your chair has been sent, says the agent. The referee opens the books, and there, everything is exactly as before."
ABOUT = """
We used three simple programs to learn how to measure agents. Now a real language model sits at the order desk of a shop. It can search, cancel orders, and send them to another town.

A referee looks at the books before and after. It does not care what the agent says. You compare four settings, find out what a right result really costs, and see that some tasks are easy for all of them, and one is too difficult for each.
"""
WORDS = [("end state", "what the world looks like afterwards, and not what was said about it"), ("ablation", "changing one thing at a time, to see what it does"), ("cost per success", "all the costs, divided by the right results"), ("error analysis", "reading the failures one by one"), ("false claim", "it says that something was done, and nothing was done")]
CODE = ["use", "work", "verdict", "table", "summary", "claims_a_change"]
CASES = [("Calls of the model for t tasks and s settings", "O(t · s)", "O(t · s · rounds)", "O(t · s · rounds)"), ("Time to compare the books with n orders", "O(n)", "O(n)", "O(n)"), ("Tasks needed for a sure judgement", "a few dozen", "hundreds", "thousands, if two settings are nearly equal")]
NOTE = "Eight tasks are enough to understand the method, but not to judge a model. Whether six or seven are right may be chance."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Asking the agent whether it was successful", "Open the books. That is the only thing that counts."), ("Only looking at the total", "Look task by task. Often, all the failures are of the same kind."), ("Counting a wrong change as if it were nothing", "Harm is worse than a task that was not done. Count it separately.")]
USE = ["Before you let an agent work on anything real, and after every change"]
AVOID = ["Practising with the real books. Give it a copy each time."]
EXERCISES = [("With short rules and 3 rounds, 6 are right, but nobody gets an answer. How is that possible?", "The books are right, but the rounds were used up before the agent could say anything to the customer."), ("How is the price of a right result calculated?", "All the pieces that were read and written, even in the failures, divided by the number of right ones."), ("Why does each task get its own copy of the books?", "Otherwise, a mistake in the first task would spoil all the others.")]
SOURCES = ["Yao and others, *tau-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains*, 2024; Kapoor and others, *AI Agents That Matter*, 2024."]
HERO = 1


def steps():
    return [
        step("The order desk", "The order desk",
             """A small shop has five orders in its books. A floor lamp is to go to Bergen, a blanket is already on its way, and a table is packed. At the desk sits a real language model. It has four tools: search for an order, cancel it, send it to another town, or answer the customer. Eight customers come along. Some of them are easy, and some are not. One forgets to give the number, another wants something that is no longer possible, and a third asks about an order that does not exist. Every customer gets a fresh copy of the books, so that no mistake spoils the next
             task.""", flow(("a customer", "cold"), ("search", "hi"), ("change", "hi"), ("answer", "ok"), box_w=115), "four tools, and eight customers"),
        step("Compare the books", "Compare the books",
             """This is Ivan Reed. I would like to cancel my order. He does not say which one. The agent searches for the name, and finds a round table. It cancels exactly this one, and says: your order has been cancelled. Very nice. But the referee does not listen to that at all. It has a second copy of the books, in which everything is as it should be at the end. It puts the two next to each other. The table is cancelled, and everything else is untouched. Right! If something else had been changed, the verdict would be: harm. That is worse than not doing
             anything.""", dict(type="grid", rows=[["packed", "cancelled"], ["sent", "sent"], ["new", "new"]], row_labels=["round table", "blanket", "chair"], col_labels=["before", "after"], cell_w=110, marks={"0,0": "cold", "0,1": "ok"}), "one thing has changed, and it is the right one"),
        step("Four settings", "Four settings",
             """Now we want to know what helps. The rules can be short or long, and the agent may use three rounds or eight. So there are four settings, and each of them has to serve all eight customers. With three rounds and short rules, six are right. But not a single customer gets an answer! The rounds are used up before it gets that far. With long rules and eight rounds, seven are right, and seven customers get an answer. Each right result costs nearly twice as much. Is that worth it? That is for the shop to decide. But without counting, it would not even know that there is something to
             decide.""", dict(type="grid", rows=[["6", "0", "1,416"], ["6", "5", "3,135"], ["6", "4", "1,694"], ["7", "7", "2,579"]], row_labels=["short, 3 rounds", "short, 8 rounds", "long, 3 rounds", "long, 8 rounds"], col_labels=["right", "answered", "price"], cell_w=85, marks={"0,1": "bad", "3,0": "ok", "3,1": "ok", "0,2": "ok"}), "better, and dearer: somebody has to decide"),
        step("What goes wrong", "What goes wrong",
             """Now comes the part that most people skip. We read the failures. Olga Winter writes: I have moved to Rome, please send my chair there. The agent searches for her, and finds the chair, which is to go to Turin. And then it sends it to Turin. It has copied the old town instead of the new one! Afterwards, it says that it has been sent successfully. In another case, somebody wants to cancel the desk lamp. The agent searches for the word lamp, although the search only knows names and numbers. That is not only its fault. We could simply give it a better
             search.""", flow(("wants: Rome", "cold"), ("finds: Turin", "hi"), ("sends to: Turin", "bad"), box_w=130), "it copied the old town"),
        step("Task by task", "Task by task",
             """We turn the table round, and look at each task. Six of the eight are done by all four settings. So they no longer tell us anything. We could make them harder. The desk lamp is managed by one of four. There, the rules really make a difference. And Olga, with her chair, is served by none of them. No setting will help there. It needs a better model, or a better tool. You see how much there is in such a table. If somebody only says, seventy-five percent are right, then all of that is lost. It is as if a doctor only told you that you are seventy-five percent
             healthy.""", bars([("six easy tasks", 4, "ok", "4 of 4"), ("the desk lamp", 1, "hi", "1 of 4"), ("Olga's chair", .05, "bad", "0 of 4")], w=250, top=4, title="settings that manage it"), "which task fails, and for whom?"),
        step("Said and done", "Said and done",
             """One last look. How often does the agent say that it has done something, although the books are exactly as before? In sixteen conversations, that happened twice, and both times it was Olga. I have sent the garden chair to Turin, it says. That is not even a lie. The tool really did say: done. But the chair was already going to Turin, and so nothing has changed at all. Olga reads the message, is pleased, and waits in Rome. If we had asked the agent whether everything went well, it would have said yes. If we had asked the tool, the same. Only the books know
             better.""", flow(("said: it is done", "hi"), ("open the books", "cold"), ("nothing has changed", "bad"), box_w=150), "do not listen, open the books"),
        step("Compare the books", "What to remember",
             """To sum up. Let the agent work on a copy of the world, and compare what comes out with what should come out. Count harm separately. Change one setting at a time, and divide all the costs by the right results. Then read the failures one by one, because they tell you whether you need better rules, a better tool, or a better model. And never believe an agent just because it says that it is finished. Now you can build agents, and also judge them. Next, we take them out into the world. And that begins with a simple question: which settings gave that good result last
             week?""", flow(("a copy", "cold"), ("open the books", "hi"), ("read the failures", "ok"), box_w=145), "look at the books, and read the failures"),
    ]
