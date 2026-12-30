"""The story of a taxi without a map."""

from course import flow, step
from taxi import school

TITLE = "Q-Learning"
SUBTITLE = "A taxi driver without a map. After a thousand rides, they know the town, although nobody ever explained it."
ABOUT = """
In the last project, the robot knew all the rules. The taxi driver does not. They do not know where the walls are, or that one has to pick up a guest first.

They only notice what happens: a cost, a complaint, or a happy guest. From that, they fill a table with one number for each situation and each action. That is enough.
"""
WORDS = [("Q-value", "how good an action is in a situation"), ("model-free", "without knowing the rules of the world"), ("temporal difference", "the surprise: what I now believe, minus what I believed before"), ("learning rate", "how much a new experience counts"), ("off-policy", "it learns the best way, even while it is trying out other ones")]
CODE = ["Town", "Driver", "drive", "school", "exam"]
CASES = [("Time for one lesson, a actions", "O(a)", "O(a)", "O(a)"), ("Space, s situations", "O(s · a)", "O(s · a)", "O(s · a): too large for real towns"), ("Lessons needed", "O(s · a) with luck", "many times that", "never finished, if some situations are never visited")]
MISTAKES = [("No curiosity", "Then it only knows the first way that it has found"), ("Curiosity in the exam", "There, it should show what it knows"), ("Rewarding the wrong thing", "If picking up a guest paid something, it would pick up and set down for ever")]
USE = ["Small worlds with a few thousand situations"]
AVOID = ["Pictures or exact numbers: no situation ever comes twice"]
EXERCISES = [("Why are there 500 situations?", "25 squares, 5 places for the guest (4 stops and the taxi), 4 destinations: 25 · 5 · 4."), ("The old number is 0, the step 0.5, the pay -10, and nothing better is known. What is the new number?", "0 + 0.5 · (-10 - 0) = -5."), ("Why is there a cost for every step?", "Otherwise it would not matter how long the ride takes.")]
SOURCES = ["Watkins, *Learning from Delayed Rewards*, 1989; Dietterich, 2000, for the taxi."]
HERO = 2


def steps():
    _, earned = school(3000)
    means = [(i + 50, max(-450, sum(earned[i : i + 100]) / 100)) for i in range(0, 2000, 100)]
    return [
        step("A taxi without a map", "The first day at work",
             """A taxi driver has their first day at work, in a town of five times five squares. They have no map. They do not know where the walls are. They do not even know that you first have to pick up a guest and then set them down. There are six things they can do: drive in four directions, pick up, and set down. Every step costs one. A mistake with the guest costs ten. Arriving brings twenty. And nobody says a word about how to do it. Could you learn like
             that?""", dict(type="grid", rows=[["stop", "", "", "", "stop"], ["", "", "", "", ""], ["", "", "taxi", "", ""], ["", "", "", "", ""], ["guest", "", "", "", "stop"]], cell_w=60, cell_h=42, marks={"0,0": "cold", "0,4": "cold", "4,0": "hi", "4,4": "cold", "2,2": "ok"}), "no map, and nobody explains anything"),
        step("A taxi without a map", "A table for everything",
             """The driver takes a large table. For each situation, there is a row: where am I, where is the guest, and where do they want to go? That makes five hundred. In each row, there are six numbers, one for each action: how good is that here? At the beginning, all three thousand numbers are zero. If they were right, driving would be child's play: find your row, and do what has the largest number. So the whole question is only how the right numbers get into the
             table.""", dict(type="grid", rows=[["0", "0", "0", "0", "0", "0"], ["0", "0", "0", "0", "0", "0"]], row_labels=["a situation", "another one"], col_labels=["north", "south", "east", "west", "pick up", "set down"], cell_w=76), "three thousand zeros"),
        step("One lesson", "A little surprise",
             """The driver tries something: set down a guest. But there is nobody in the taxi! That costs ten. They had expected zero, so the surprise is minus ten. They move the number half of the way: from zero to minus five. That was one lesson. After every step, it goes like this. What did I get, and what is the best that I can hope for from where I am now? Compare it with what I believed before. The difference is the surprise. Move your number a little in this
             direction.""", flow(("believed: 0", "cold"), ("happened: -10", "bad"), ("now: -5", "hi"), box_w=150), "move the number towards the surprise"),
        step("Day after day", "Day after day",
             """At first, things go terribly wrong. After a hundred rides, the taxi is even worse than at the start, because it now tries many things that cost ten. After five hundred, it earns minus twenty-eight on average. After a thousand, it is just above zero. After three thousand, it is seven point six, and a ride takes thirteen steps. Then it drives like an old hand. The knowledge has crept backwards: first it knew the last step before the goal, then the one before that, and so on, until the start of the
             ride.""", dict(type="chart", x=(0, 2000), y=(-460, 40), xlabel="rides", ylabel="earned", xticks=[(500, "500"), (1000, "1,000"), (2000, "2,000")], yticks=[(-400, "-400"), (0, "0")], lines=[(means, "ok")]), "first it gets worse, then very good"),
        step("A ride, step by step", "A ride with the driver",
             """We get in. South, pick up the guest, north, west, north, west, west, north, west, north, set down. No detour, no mistake. It drives neatly around all the walls. Yet it has never seen a map, and it could not draw you one. It cannot explain anything either. It just knows, on every square, what to do now. You may know this from your own way to work. Your feet find it by themselves, but it is hard to describe it to a
             stranger.""", flow(("south, pick up", "hi"), ("north, west, north ...", "cold"), ("set down", "ok"), box_w=170), "it knows what to do, but not why"),
        step("How curious should it be", "How curious should it be?",
             """And how much should it try things out? We give each of them only six hundred rides. Somebody without any curiosity is still at minus twenty in the exam. With a little curiosity, it is minus seventeen. And if they do something random in eight of ten steps, they lose terribly while learning, almost three hundred and fifty for each ride. But in the exam, they are the best, because they have seen every corner. So it depends. If learning costs nothing, try a lot. If real guests are sitting in the taxi, be
             careful.""", dict(type="grid", rows=[["-48", "-20"], ["-62", "-17"], ["-349", "+2"]], row_labels=["never at random", "a little", "very much"], col_labels=["while learning", "in the exam"], cell_w=120, marks={"2,0": "bad", "2,1": "ok"}), "trying a lot is expensive, but you learn more"),
        step("One lesson", "What to remember",
             """To sum up. If you do not know the rules, you can still learn. Keep a number for each action in each situation. After every step, compare: what happened, and what did I expect? Move the number a little towards the surprise. In this way, the knowledge creeps from the goal back to the start. You need curiosity, or you only know the first way. This works wonderfully as long as the table is small enough. But what if no situation ever comes twice? Then we need a network in place of the
             table.""", flow(("try", "cold"), ("be surprised", "hi"), ("correct", "ok"), back="after every single step", box_w=140), "try, be surprised, correct"),
    ]
