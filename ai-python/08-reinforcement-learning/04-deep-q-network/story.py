"""The story of a pole that must not fall."""

from course import bars, flow, step

TITLE = "Deep Q-Network"
SUBTITLE = "Balance a pole on a cart. No situation ever comes twice, so a network takes the place of the table."
ABOUT = """
Balance a broomstick on your hand: it never stands exactly as it did before. A table with one row for each situation is useless here.

So a network guesses the numbers. But it only learns in a stable way with two tricks: a memory from which it practises, and a calm copy of itself. In this form, computers learned dozens of old video games.
"""
WORDS = [("deep Q-network", "a network that says how good each action is"), ("replay buffer", "the memory from which it practises"), ("target network", "the calm copy, which follows slowly"), ("episode", "one game, from the start to the fall"), ("continuous state", "exact numbers, not a list of situations")]
CODE = ["Poles", "Memory", "Player", "school", "exam"]
CASES = [("Time for one lesson, handful b, w weights", "O(b · w)", "O(b · w)", "O(b · w)"), ("Space", "O(w + memory)", "O(w + memory)", "O(w + memory)"), ("Learning", "a few thousand pushes", "it goes up and down", "it falls apart, without the two tricks")]
MISTAKES = [("The time is over, and it counts as a fall", "Then it believes that standing for long is bad. Only a real fall ends all hope."), ("Learning only from the last few steps", "They are all alike, and it forgets the rest. Draw from the memory at random."), ("The goal moves with every step", "Use a calm copy for the goal")]
USE = ["A few possible actions, and situations made of numbers or pictures"]
AVOID = ["Actions that are numbers themselves, such as how far to turn the wheel"]
EXERCISES = [("The pole stands, and the calm copy hopes for 20. What should the number be, with patience 0.99?", "1 + 0.99 · 20 = 20.8."), ("And if the pole has fallen?", "Only 1: after that, nothing more comes."), ("Why is a pole that moves fast to the right hard to save?", "The cart has to get under it, and there is not enough time.")]
SOURCES = ["Mnih and others, *Human-level Control through Deep Reinforcement Learning*, 2015; Barto, Sutton and Anderson, 1983, for the pole on the cart."]
HERO = 0


def cart(lean, mark="ok"):
    x = 2 + lean
    return dict(type="chart", x=(0, 4), y=(0, 3), w=190, h=150, xticks=[], yticks=[], segments=[(2, .5, x, 2.6, mark), (1.4, .5, 2.6, .5, "cold"), (1.4, .2, 2.6, .2, "cold"), (1.4, .2, 1.4, .5, "cold"), (2.6, .2, 2.6, .5, "cold")])


def steps():
    return [
        step("A pole on a cart", "Balance a broomstick",
             """Have you ever balanced a broomstick on your hand? You do not think about it. If it leans to the right, your hand goes to the right. Now a cart should learn that. On it stands a pole, and it can only be pushed to the left or to the right. Fifty times every second it has to decide. If you push at random, the pole falls after twenty steps. If you always push against the side it leans to, it stands for forty-one. The goal is two hundred. It only gets one point for every step in which it is still
             standing.""", dict(type="group", items=[cart(0), cart(.6, "hi"), cart(1.4, "bad")]), "left or right, fifty times a second"),
        step("A network in place of a table", "No situation comes twice",
             """The taxi had five hundred situations. How many are there here? The place of the cart, its speed, the angle of the pole, and how fast it is falling. All of them are exact numbers. There are infinitely many situations, and none ever comes back in just the same way. A table is no use. But if the pole leans a little more to the right than before, the right thing to do is nearly the same! A network can do exactly that: it carries over what it knows to similar situations. Four numbers go in. Out comes how good each push
             is.""", flow(("four numbers", "cold"), ("a network", "hi"), ("how good is left, how good is right", "ok"), box_w=185), "what is similar gets a similar answer"),
        step("Without the two tricks", "A memory to practise from",
             """Simply putting in a network does not work, though. Two things go wrong. The first: the network learns from what is happening right now. One hundred similar moments come in a row, and it forgets everything it knew before. So we give it a memory. Every experience goes in there: the situation, the push, and what happened. When practising, it draws a colourful handful from it, old and new, good and bad. It is like looking at an old photo album, to keep the memories
             alive.""", flow(("experience", "cold"), ("memory of 20,000", "hi"), ("a colourful handful", "ok"), box_w=165), "practise with old and new experiences"),
        step("Without the two tricks", "A calm copy",
             """The other problem is even trickier. The network should learn: one point, plus the best hope afterwards. But this hope comes from the network itself! So it is chasing its own tail. If it changes its mind, its goal changes at the same time. That builds up, and everything falls apart. The solution is a calm copy of the network, which only follows slowly. It provides the goals. Without the memory or without the calm copy, our pole falls after nine steps, and it stays that way even after a long
             practice.""", bars([("with both tricks", 200, "ok", "200"), ("without the memory", 9, "bad", "9"), ("without the calm copy", 9, "bad", "9")], w=280, title="steps until it falls"), "without the tricks, it falls apart"),
        step("It practises", "It practises",
             """Now with both tricks. Sixteen poles practise at the same time. After four thousand pushes, it still looks hopeless: nine steps, even worse than by chance. It has only just begun to have an opinion, and it is the wrong one. After eight thousand pushes, suddenly, two hundred! That is less than three minutes of real time. This jump is typical. For a long time nothing seems to happen, and then everything clicks at once. Whoever gave up at the first mark would have missed
             it.""", dict(type="chart", x=(0, 25), y=(0, 220), xlabel="thousand pushes", ylabel="steps", xticks=[(4, "4"), (8, "8"), (24, "24")], yticks=[(0, "0"), (200, "200")], lines=[([(4, 9), (8, 200), (12, 200), (16, 200), (20, 200), (24, 200)], "ok")]), "for a long time nothing, and then a jump"),
        step("What does it think", "What does it think?",
             """We ask it what it expects. If the pole stands upright, both pushes are worth fourteen. If it leans to the right, it is a little less, and pushing right is slightly better. If it is falling fast to the right, only three or five are left. It knows: this will hardly go well any more. But right is still the better push, because the cart has to get under the pole. It is just what your hand would do. We did not teach it any physics. It let the pole fall many hundreds of times, and drew its own
             conclusions.""", dict(type="grid", rows=[["14", "14"], ["12", "13"], ["3", "5"]], row_labels=["upright", "leans to the right", "falling fast"], col_labels=["push left", "push right"], cell_w=110, marks={"1,1": "ok", "2,1": "ok", "2,0": "bad"}), "the cart has to get under the pole"),
        step("A network in place of a table", "What to remember",
             """To sum up. If no situation ever comes twice, a network takes the place of the table. It guesses how good each action is, and carries this over to similar situations. So that it does not fall apart, it needs two tricks. It practises with a colourful handful from its memory. And a calm copy of itself provides the goals. With exactly this method, a computer learned forty-nine old video games, only from the moving picture and the points. In many of them, it was better than a
             human.""", flow(("a network", "cold"), ("a memory", "hi"), ("a calm copy", "ok"), box_w=145), "a network, a memory, and a calm copy"),
    ]
