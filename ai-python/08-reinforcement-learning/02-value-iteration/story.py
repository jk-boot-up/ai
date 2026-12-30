"""The story of a robot on slippery ground."""

from course import flow, step
from grid import Grid, best_ways, drawing, value_iteration

TITLE = "Value Iteration"
SUBTITLE = "Goal, hole and slippery ground. How much is each square worth? The good news spreads from neighbour to neighbour."
ABOUT = """
A robot wants to reach its goal, and it may slip. The next step is not enough: it has to think about where that step will lead.

The answer is a number for each square: how good is it to stand here? Whoever knows these numbers only has to look at the neighbours. Here, the robot knows the rules of its world. Later, it will have to do without them.
"""
WORDS = [("state", "where you are"), ("action", "what you can do"), ("value", "how much is still to come from here, on average"), ("policy", "the plan: what to do in each state"), ("discount", "patience: what comes later counts a little less"), ("Bellman equation", "a square is worth as much as the best step from it")]
CODE = ["Grid", "worth", "value_iteration", "best_ways", "policy_iteration"]
CASES = [("Time for one round, s squares, a actions", "O(s · a)", "O(s · a)", "O(s² · a), if every step can lead anywhere"), ("Rounds until it is exact", "few with little patience", "O(log(1 / exact) / (1 - patience))", "the same"), ("Space", "O(s)", "O(s)", "O(s)")]
MISTAKES = [("Patience of exactly 1 in a world without an end", "Then the numbers can grow for ever"), ("Forgetting the cost of a step", "Then the robot does not mind walking in circles"), ("Following the numbers and not the steps", "The best neighbour is not enough on slippery ground. Count where you might slip.")]
USE = ["Small worlds whose rules are known: stores, machines, simple games"]
AVOID = ["If nobody knows the rules, or if there are billions of states"]
EXERCISES = [("The goal is worth 1, patience is 0.95, a step costs 0.02, nothing slips. How much is the square before the goal worth?", "0.95 · 1 - 0.02 = 0.93."), ("And the square before that one?", "0.95 · 0.93 - 0.02 = 0.86."), ("Why does the robot beside the hole go to the left, although the goal is below it?", "If it went down, it could slip to the right, into the hole.")]
SOURCES = ["Bellman, *Dynamic Programming*, 1957; Howard, 1960, for improving a plan."]
HERO = 2


def board(cells, marks=None, w=66):
    return dict(type="grid", rows=cells, cell_w=w, cell_h=48, marks={**{"1,1": "dim", "1,2": "dim", "2,3": "bad", "3,3": "ok"}, **(marks or {})})


def values(v, g):
    return [["" if x == "#" else f"{v[r, c]:.2f}" for c, x in enumerate(row)] for r, row in enumerate(g.plan)]


def steps():
    g = Grid()
    v, _, history = value_iteration(g)
    arrows = {"^": "↑", ">": "→", "v": "↓", "<": "←", "#": "", "O": "hole", "G": "goal"}
    plan = [[arrows[x] for x in row] for row in drawing(g, best_ways(g, v))]
    return [
        step("The world of the robot", "A robot on slippery ground",
             """A robot stands at the bottom left. At the bottom right is its goal, and above it there is a hole. In the middle stands a wall. The robot can go up, down, left and right. But the ground is slippery! In eight of ten steps, it goes where it wants to. In the others, it slides to the side. Each step costs a little energy. The goal brings one point, and the hole costs one. What should the robot do on each square, so that it gets as much as possible in the
             end?""", board([["", "", "", ""], ["", "wall", "wall", ""], ["", "", "", "hole"], ["start", "", "", "goal"]], {"3,0": "hi"}), "the goal and the hole are close together"),
        step("The good news spreads", "What is a square worth?",
             """The robot cannot only look at the next step. A square can look harmless, and still lead to disaster. So each square gets a number that says how good it is to stand here, all things considered. The goal is worth one, and the hole minus one. And the others? A square is worth what the best step from it brings: the worth of the square where you arrive, minus the cost of the step. What lies further in the future counts a little less. And because of the slipping, we take the
             average.""", flow(("my worth", "ok"), ("the best neighbour", "hi"), ("minus the step", "bad"), box_w=155), "a square is as good as its best way out"),
        step("The good news spreads", "The good news spreads",
             """But the neighbours do not know their worth either! No problem. We begin with zero everywhere, and only the goal and the hole know theirs. Then everybody asks their neighbours, and writes down a new number. After one round, only the square next to the goal has heard something: zero point seven four. After four rounds, the news has reached the start: zero point five. That is how a rumour spreads. After thirty-nine rounds, nothing changes any more. Now every square knows what it is
             worth.""", dict(type="group", items=[board(values(history[1], g), None, 52), board(values(history[4], g), None, 52)]), "after one round, and after four"),
        step("Follow the best neighbour", "Now it is easy",
             """If you know these numbers, the plan is easy. On each square, take the step that promises the most. At the bottom, it always goes right, towards the goal. At the top, it goes left, all the way round the wall, and not past the hole. Look at the square just above the goal's neighbour. The hole is beside it. You would think that it should go down at once. But the robot goes left! If it went down, it could slip to the right, straight into the hole. It takes a detour, because it knows that it is not
             perfect.""", board(plan, {"2,2": "hi"}), "beside the hole, it goes the other way"),
        step("How slippery is it", "Dry or slippery?",
             """If the ground is completely dry, it does something else. Beside the hole, it now goes straight down, because nothing can happen. As soon as it can slip, it goes left. Nobody told it to be careful. The care comes out of the numbers by itself, because it counts in what may go wrong. In all our tests, it arrived in one hundred percent of a thousand walks, even if it slips in six of ten steps. With its plan, there is not a single place from which it could fall into the
             hole.""", dict(type="grid", rows=[["down"], ["left"], ["left"]], row_labels=["dry", "slips in 2 of 10", "slips in 6 of 10"], cell_w=130, marks={"0,0": "hi", "1,0": "ok", "2,0": "ok"}, title="the step beside the hole"), "care comes out of the numbers"),
        step("The other way round", "The other way round",
             """There is another way that is just as good. Begin with any plan, even a foolish one: always go up. Work out how much each square is worth with this plan. Then ask at each square: is there a better step? If so, change the plan. And again, until nothing gets better. After seven rounds, the very same plan came out. This to and fro, how good is my plan, and how do I make it better, runs through this whole chapter. Even the largest programs that play games do nothing
             else.""", flow(("a plan", "cold"), ("how good is it?", "hi"), ("a better step?", "ok"), back="until nothing gets better", box_w=150), "judge the plan, improve it, and again"),
        step("Follow the best neighbour", "What to remember",
             """To sum up. If one step leads to the next, you need to know what a place is worth, and not only what it brings right now. A place is worth as much as the best way out of it. These numbers spread from the goal to all the others, from neighbour to neighbour. Then the best plan is simple: always take the most promising step. That only works if you know all the rules, though. What does somebody do who has no map, and does not know what will happen? They have to try it
             out.""", board(values(v, g)), "the worth of every square"),
    ]
