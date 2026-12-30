"""The story of a kitchen that cooks for all of its guests at the same time."""

from course import bars, flow, step

TITLE = "Many Visitors at the Same Time"
SUBTITLE = "Twelve guests, one small cook, and everybody gets a letter at every step. And what happens if somebody simply leaves?"
ABOUT = """
By hand, we only calculated what would happen. Now a real model is at work: a tiny network that has learned a few recipes by heart, and writes them letter by letter. The visitors come while it is working, and nobody waits for anybody else.

You see how several visitors sit at one table, how the letters reach each of them at once, how a place becomes free if somebody leaves, and why it is polite to say no in good time.
"""
WORDS = [("continuous batching", "after every step, whoever has finished gets up, and the next one sits down"), ("streaming", "each letter is sent on its way at once"), ("asynchronous", "waiting without keeping anybody else from working"), ("cancellation", "a visitor leaves, and their work is stopped"), ("back pressure", "saying no when the waiting room is full")]
CODE = ["Cook", "Kitchen.order", "Kitchen.answer", "Kitchen.step", "Kitchen.run", "evening"]
CASES = [("Steps for n visitors with answers of length m, and s seats", "O(m), if everybody has a seat", "O(n · m / s)", "O(n · m), with one seat"), ("Wait for the first letter", "one step", "a few steps", "until a seat becomes free"), ("Space", "O(s) minds", "O(s) minds", "O(s) minds, and the waiting room")]
NOTE = "We count steps, and not seconds, so that the numbers are the same on every computer. On a graphics chip, a step for eight visitors takes hardly longer than a step for one."
MISTAKES = [("Going on although nobody is reading any more", "People close windows all the time. Without a check, the model writes for empty chairs."), ("Letting the waiting room grow without end", "In the end, everybody waits so long that nobody is satisfied"), ("Mixing up the visitors", "Each of them has their own row of numbers. If one gets up, all the rows have to move up correctly.")]
USE = ["Whenever more than one person at a time talks to a model"]
AVOID = ["For work at night that nobody is waiting for. There, large groups of similar length are simpler."]
EXERCISES = [("With one seat, it takes 510 steps, and with eight, 123. Why not eight times fewer?", "The guests come one after the other, and in the end, some seats stay empty while the longest answer is being finished."), ("The cake guest leaves after 10 steps. When is the tea ready?", "After 30 steps, and not after 129."), ("Why is it better to turn somebody away than to let them wait?", "They know at once where they stand, and can come back later. And the others are still served quickly.")]
SOURCES = ["Yu and others, *Orca: A Distributed Serving System for Transformer-Based Generative Models*, 2022; the documentation of vLLM."]
HERO = 1


def steps():
    return [
        step("A small cook", "A small cook",
             """Meet our cook. It is a tiny network with about forty thousand weights, and it has learned six recipes by heart. If you ask for tea, it says: wait three minutes. It does not say that in one go, but letter by letter, just as large language models write word by word. One step of the model, one letter. And for each guest, it keeps a single row of numbers in mind, which says how far it has got. That is the important thing. If every guest has a row of their own, you can put several rows underneath each other, and work on all of them at
             once.""", flow(("a guest", "cold"), ("a row of numbers", "hi"), ("a letter", "ok"), back="next step", box_w=135), "one step, one letter"),
        step("Twelve guests", "Twelve guests",
             """Twelve guests come, one soon after the other. Some want a cake, which has a long recipe, and others only an egg. If only one of them may sit at the table, the evening takes five hundred and ten steps. The first letter comes after about two hundred and fifty. With four at the table, it is only a hundred and sixty-four steps. And with eight, a hundred and twenty-three, and the first letter is there after three or four. After every step, whoever has finished gets up, and the next one sits down. Does the food suffer? No. Everybody gets letter for letter the same answer as
             alone.""", bars([("one at the table", 510, "bad", "510"), ("four", 164, "hi", "164"), ("eight", 123, "ok", "123")], w=270, title="steps for the whole evening"), "eight at one table, and the same answers"),
        step("Letter by letter", "Letter by letter",
             """What does a guest see of all this? As soon as there is a letter, it is put into their letterbox, and they take it out straight away. After one step, there is a W. After six, wait, and the beginning of the next word. After nineteen, the whole sentence is there. In the program, the guest is waiting, but without holding anybody up. While they wait, the kitchen goes on working. It is like in a restaurant where the waiter brings each course as soon as it is ready. Nobody sits in front of an empty table for an
             hour.""", dict(type="grid", rows=[["W"], ["Wait t"], ["Wait three minutes."]], row_labels=["1 step", "6 steps", "19 steps"], cell_w=190, marks={"0,0": "cold", "1,0": "hi", "2,0": "ok"}), "each letter is sent on its way at once"),
        step("Somebody leaves", "Somebody leaves",
             """Somebody has ordered a cake, and somebody else is waiting for tea. There is only one seat. The recipe for the cake is long, and so the tea is not ready until step a hundred and twenty-nine. But what if the cake guest loses patience, and closes the window after ten steps? A careless kitchen would go on writing the whole recipe, for an empty chair. Ours checks before every step who is still there. The seat becomes free, and the tea is ready after thirty steps. With large models, that saves real money, because people close windows all the
             time.""", bars([("the guest stays", 129, "bad", "129 steps"), ("the guest leaves", 30, "ok", "30 steps")], w=260, title="until the tea is ready"), "no recipes for empty chairs"),
        step("A full waiting room", "A full waiting room",
             """And then the bus arrives. Thirty people want an egg at the same moment. There is room for ten in the waiting room. What about the others? You could squeeze all of them in. But then they would wait for ever, become angry, and ask again, and that makes it worse still. So the kitchen says straight away: sorry, we are full, please come back in a moment. Twenty of them hear that, at once, and not only after ten minutes. That is not impolite. It is the honest answer, and the ten who are inside are served
             quickly.""", flow(("30 come", "cold"), ("10 are let in", "ok"), ("20 hear at once: full", "hi"), box_w=155), "an honest no is better than an endless wait"),
        step("Twelve guests", "What to remember",
             """To sum up. A model can work for many visitors in one step, if each of them has a row of numbers of their own. After every step, some get up, and others sit down. Each letter is sent off at once. If somebody leaves, stop their work, and if it is full, say so immediately. The answers are the same as if everybody had been alone. Now the kitchen is running, day and night. But the guests of today are not those of last year. How do you notice that the world outside has changed, before the first complaints
             arrive?""", flow(("sit together", "cold"), ("send at once", "hi"), ("free the seat", "ok"), box_w=140), "together, at once, and with an honest no"),
    ]
