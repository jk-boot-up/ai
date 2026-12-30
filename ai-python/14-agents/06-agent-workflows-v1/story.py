"""The story of five letters, a power cut, and Maria."""

from course import bars, flow, step

TITLE = "Agent Workflows"
SUBTITLE = "Not every task needs an assistant that decides everything by itself. Often, fixed steps are better, with a person who has the last word."
ABOUT = """
When money is involved, nobody wants to be surprised. So the way is fixed: read, check, pay. A model may help with the reading, but the rules decide, and large sums are approved by a person.

Here, you build such a process. It notes down after each step where it is, survives a power cut, and never pays anything twice. The model that reads the letters is only a stand-in.
"""
WORDS = [("workflow", "fixed steps, in a fixed order"), ("human in the loop", "at an important point, a person decides"), ("checkpoint", "the state is saved after every step"), ("idempotent", "doing it twice has the same effect as doing it once"), ("state machine", "each case is always at exactly one place")]
CODE = ["read", "Bank", "Bank.pay", "Process", "Process.step", "Process.go", "Process.decide", "Process.where"]
CASES = [("Steps for n letters", "O(n)", "O(n)", "O(n)"), ("Work lost after a power cut", "none", "one step", "one step"), ("Space", "O(n)", "O(n)", "O(n)")]
MISTAKES = [("Letting the model decide about money", "It may read and suggest. The limit belongs in the rules, where nobody can talk it out of it."), ("Paying without a key", "After a power cut, nobody knows whether it was paid. Then it is paid twice, or not at all."), ("Having a person approve everything", "After the fiftieth click, nobody reads any more. Only ask about what matters.")]
USE = ["If the steps are known, and mistakes are expensive: bills, contracts, applications"]
AVOID = ["If nobody knows beforehand which steps are needed, such as in research"]
EXERCISES = [("The power goes off after the payment, but before the saving. What happens after the restart?", "The payment is ordered again. The bank knows the key, and does nothing."), ("Why is the limit of 100 euros in the program, and not in the request to the model?", "A model can be mistaken or persuaded. A comparison in the program cannot."), ("What would happen without saving after each step?", "Everything would begin from the start, and every letter would be read and paid for again.")]
SOURCES = ["Anthropic, *Building Effective Agents*, 2024; Garcia-Molina and Salem, *Sagas*, 1987."]
HERO = 3


def steps():
    return [
        step("Five letters", "Five letters",
             """In a small office, five letters lie on the table. A train ticket for forty-eight euros. A hotel for three hundred and ten. A taxi, but the receipt is lost. A lunch, and a new office chair for more than five hundred euros. Everybody wants their money back. Should we give that to an assistant, and say: you will manage? With money, that is a risky idea. We know exactly what has to be done: read, check, pay. So we lay down a fixed track. The model may help with the reading, because it is good at that. But it is not allowed to decide which way to
             go.""", flow(("read", "cold"), ("check", "hi"), ("pay", "ok"), box_w=120), "a fixed track, like a tram"),
        step("The power goes off", "The power goes off",
             """The process begins with the first letter. It reads: train, forty-eight euros, with a receipt. It checks: that is a small sum, so it may be paid. It pays. And exactly at this moment, the power goes off. The money has gone, but the process had no time to write that down. What now? If we begin again from the start, the train is paid twice. If we leave it out, we may be wrong as well, because nobody knows whether the payment went through. This is not a rare accident. With thousands of letters, something like that happens every
             week.""", flow(("read", "ok"), ("checked", "ok"), ("paid, but not noted", "bad"), box_w=145), "paid, but nobody has written it down"),
        step("Go on where you were", "Go on where you were",
             """Two simple ideas save us. First, after every step, the process writes into a file where each case is. After the restart, it opens the file, and reads: the train is about to be paid. So it pays. A second time? Yes, and here comes the other idea. Every payment has a key, here the name of the case. The bank sees the key, and says: I have already done that one. And it does nothing. In the end, the bank was asked three times, and has paid two cases. It is like the button in a lift. You can press it ten times, and it still comes only
             once.""", bars([("asked", 3, "hi", "3 times"), ("paid", 2, "ok", "2 cases")], w=280, title="the bank"), "press as often as you like, it comes once"),
        step("Who has to wait", "Who has to wait?",
             """Now the process works through all the letters, and then stops. The train and the lunch are done. For the taxi, there is no receipt, so somebody has to ask back. And the hotel and the chair are waiting for a person, because they cost more than a hundred euros. This limit stands in the program, as a simple comparison. Why not just tell the model to be careful with large sums? Because a model can be mistaken, or it can be talked into something by a clever letter. A comparison cannot be talked into anything. So whatever must never go wrong belongs in the
             rules.""", dict(type="grid", rows=[["done"], ["waits for a person"], ["ask back"], ["done"], ["waits for a person"]], row_labels=["train, 48", "hotel, 310", "taxi, no receipt", "lunch, 62", "chair, 540"], cell_w=170, marks={"0,0": "ok", "1,0": "hi", "2,0": "bad", "3,0": "ok", "4,0": "hi"}), "the rules decide, and not the model"),
        step("A person decides", "Maria decides",
             """Maria comes back from her break, and finds two cases in the waiting room. The hotel? Yes, that was the trip to the customer. She approves it, and the process goes on and pays. The office chair? No, we have already ordered some. Refused, and nothing is paid. The process has all the time in the world. It can wait for a minute, or for three weeks, because everything is in the file. And for each case, there is a list: read, checked, approved by Maria, paid. If somebody asks in a year why the hotel was paid, the answer is there. That is good for the office, and good for
             Maria.""", flow(("waits", "cold"), ("Maria says yes", "hi"), ("is paid", "ok"), box_w=140), "only a person leads out of the waiting room"),
        step("How much is left for the person", "How much is left for Maria?",
             """How high should the limit be? If it is zero, Maria has to look at everything, except for the taxi without a receipt. That is four of five cases. It sounds safe, but it is not. Whoever has to approve a hundred cases a day no longer reads them after a while. They only click. With a limit of a hundred euros, it is two, and with four hundred, only one. So choose the limit in such a way that Maria sees what really matters, and has enough time for it. And have a small sample of the others checked as well. Trust is good, but now and then, you should have a
             look.""", bars([("limit 0", 4, "bad", "4 of 5"), ("limit 100", 2, "ok", "2 of 5"), ("limit 400", 1, "hi", "1 of 5")], w=280, top=5, title="cases on Maria's desk"), "whoever has to approve everything reads nothing"),
        step("Who has to wait", "What to remember",
             """To sum up. If the steps are known, lay down a fixed track. The model helps where language is needed, and the rules decide where to go. Save the state after each step, so that a power cut does no harm. Give everything that cannot be taken back a key, so that it never happens twice. And let a person decide where it matters, but only there. It is not very exciting, and that is exactly what is good about it. In the next version, a library takes over the saving and the waiting, and we only draw the
             track.""", flow(("fixed steps", "cold"), ("save each one", "hi"), ("a person decides", "ok"), box_w=145), "boring is good, when money is involved"),
    ]
