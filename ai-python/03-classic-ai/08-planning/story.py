"""The story of a robot that has to pack a suitcase."""

from course import bars, flow, step

TITLE = "Planning"
SUBTITLE = "A robot packs a suitcase. The shirt is dirty and the case is closed, so what has to happen first?"
ABOUT = """
Planning means finding actions, and their order, that lead from the world as it is to the world as it should be. Each action is described by two things: what it needs, and what it changes.

The robot does not get a list of steps. It gets a goal, and finds the steps itself. The same idea lives on in today's AI agents, which plan with tools in place of a suitcase.
"""
WORDS = [("action", "something that the robot can do"), ("precondition", "what has to be true before an action is possible"), ("effect", "what the action makes true, and what is no longer true"), ("goal", "what shall be true at the end; everything else does not matter"), ("plan", "actions in an order that works")]
CODE = ["Action", "plan", "check"]
CASES = [("Time, for n things that can be true", "the goal already holds: O(1)", "grows with the worlds that can be reached", "O(2ⁿ) worlds"), ("Space", "O(1)", "all worlds seen so far", "O(2ⁿ)"), ("Length of the plan", "the shortest", "the shortest", "no plan: this is noticed for certain")]
NOTE = "Two more dirty shirts make the search sixteen times larger. Real planners use a guess of the rest, as A* does, or solve independent parts one by one."
MISTAKES = [("Forgetting what an action destroys", "After washing, the shirt is no longer dirty, but it is not clean either: it is wet"), ("A goal that says too little", "Without \"suitcase closed\" in the goal, the robot leaves it open"), ("Trusting a plan without checking it", "Play it step by step. `check` is six lines long.")]
USE = ["Robots, logistics, games, and any task with clear actions"]
AVOID = ["A world that changes while you plan: plan a few steps, look again, and plan anew"]
EXERCISES = [("The robot may also use a dryer that dries everything at once. How do you describe it?", "One action that needs a wet shirt and wet socks and makes both clean, or one for each combination."), ("Why does the robot not put the wet shirt into the suitcase?", "Because packing needs a clean shirt. Without this condition it would do it, and the plan would be shorter."),
             ("Is there another plan with six steps?", "Yes, several. The book can go in first, for example, and washing can come before opening.")]
SOURCES = ["Fikes and Nilsson, *STRIPS: A New Approach to the Application of Theorem Proving to Problem Solving*, 1971."]
HERO = 3


def steps():
    return [
        step("What the robot sees and what it shall do", "The world as it is, and as it should be",
             """A robot shall pack a suitcase for a journey. This is what it sees: the suitcase is closed, the shirt is dirty, and the book is clean. And this is what we want: the shirt is packed, the book is packed, and the suitcase is closed again. We do not tell the robot how to do it. We only tell it the goal. A child would know at once that you have to open the suitcase first. But why do we know that? What do we have in our heads that the robot does not have?""",
             dict(type="grid", rows=[["suitcase closed", "suitcase closed"], ["shirt dirty", "shirt packed"], ["book clean", "book packed"]], col_labels=["now", "goal"], cell_w=190, marks={"0,1": "ok", "1,1": "ok", "2,1": "ok"}), "now, and later"),
        step("What the robot can do", "What does each action need?",
             """For each thing that the robot can do, we write down two facts. What does it need, and what does it change? Opening the suitcase needs nothing special, and afterwards it is open. Washing the shirt needs a dirty shirt, and afterwards it is wet. Mind that: it is not clean yet! Drying needs a wet shirt, and afterwards it is clean. Packing the shirt needs two things: a clean shirt, and an open suitcase. That is all the knowledge the robot gets. Nobody
             tells it an order.""", dict(type="grid", rows=[["dirty shirt", "wash", "wet shirt"], ["wet shirt", "dry", "clean shirt"], ["clean, case open", "pack", "packed shirt"]], col_labels=["needs", "action", "then"], cell_w=170, marks={"0,1": "hi", "1,1": "hi", "2,1": "hi"}), "what it needs, and what it changes"),
        step("Only some of it is possible now", "Try it in your head",
             """Now the robot begins to think. Which actions are possible at this moment? Only two: open the suitcase, or wash the shirt. It does not do anything yet. It only imagines both. After each one, the world would look a little different, and other actions would be possible. So it looks one step further, and one more. Does that remind you of the mouse in the maze? It is exactly the same search. Only here, a place is not a spot on the floor. It is a whole world: the case is open, the shirt is wet, the book
             is clean.""", dict(type="tree", nodes=[("n", "now", "hi"), ("a", "case open"), ("b", "shirt wet"), ("a1", "case closed again"), ("a2", "case open, shirt wet"), ("a3", "case open, book packed"), ("b2", "shirt clean")], edges=[("n", "a", "open"), ("n", "b", "wash"), ("a", "a1"), ("a", "a2"), ("a", "a3"), ("b", "b2", "dry")], text=15), "each action leads to another world"),
        step("The plan", "The plan",
             """After looking at sixteen different worlds, the robot has its plan. Open the suitcase. Wash the shirt. Dry the shirt. Pack the shirt. Pack the book. Close the suitcase. Six steps, and there is no shorter way. Nobody has told it that the case must be opened before packing, or that washing comes before drying. It follows from what each action needs. And before it begins, the robot can play the plan through once more, step by step, and check that it really works.""",
             flow("open", "wash", "dry", ("pack shirt", "hi"), ("pack book", "hi"), ("close", "ok"), box_w=100), "six steps, in an order that works"),
        step("A goal that cannot be reached", "When the goal is impossible",
             """Suppose we also ask for the sun hat, but there is no sun hat in the house. What does the robot do? It looks at all the worlds that it can reach. There are sixteen of them, and in none of them is a sun hat in the suitcase. So it says: there is no plan. That is much better than running around the house for ever. A good planner can tell you before the first step that something will not work.""", flow("16 worlds", ("no sun hat in any", "bad"), ("no plan", "hi")), "it knows this before the first step"),
        step("More things to pack", "When the suitcase gets full",
             """This sounds as if planning were easy. But let us pack more shirts. Each shirt can be dirty, wet, clean or packed. With two dirty shirts, there are thirty-two worlds. With four, there are over five hundred. And with six, more than eight thousand. Each new shirt makes four times as many. For a whole household, no computer could look at every world. Then you need what we already know: a good guess of the rest, or you split the task into small ones. Do the laundry first, and pack
             afterwards.""", bars([("2 shirts", 32, "ok"), ("4 shirts", 512, "hi"), ("6 shirts", 8192, "bad", "8,192")], w=320), "worlds that the robot had to look at"),
        step("The plan", "What to remember",
             """To sum up. A planner gets a goal, not a list of steps. For each action, it knows what the action needs, and what it changes. Then it searches through the worlds that it can reach, until the goal is true. The right order comes out by itself. If there is no plan, it finds that out too. But the number of worlds grows fast, so large tasks have to be split up. When you hear later that an AI agent makes a plan, remember the robot and its suitcase.""",
             flow("what is", ("actions: needs, changes", "hi"), ("what should be", "ok"), box_w=210), "from the world as it is to the world as it should be"),
    ]
