"""The story of a walker in the fog."""

from course import bars, curve, flow, step
from slopes import hill

TITLE = "Slopes and Gradients"
SUBTITLE = "A walker in thick fog feels how steep the ground is, and knows from that alone where the valley lies."
ABOUT = """
How does a computer learn? It makes a mistake, and then it asks for each of its numbers: if I turn this one up a little, does the mistake get larger or smaller? The answer is a slope.

The school word for it is "derivative", and it frightens many people. It should not. A slope says how fast something changes when you change something else a tiny bit. With many numbers there is one
slope for each of them, and the list of all slopes is called the gradient. This project measures them, without any rules to learn by heart.
"""
WORDS = [("slope, or derivative", "how much the height changes for each step along, measured with a very small step"), ("gradient", "the list of the slopes in all directions. It points to where it goes up the most."),
         ("chain rule", "when one change drives another, the slopes are multiplied"), ("minimum", "the lowest place; there the ground is flat")]
CODE = ["slope", "gradient", "chain", "hill"]
CASES = [("Time to measure n slopes", "O(n) calls", "O(n) calls", "O(n) calls, too slow for millions of numbers"), ("Space", "O(1)", "O(n)", "O(n)"),
         ("How exact", "a small step to both sides: many digits", "a step of 0.1 to one side: off by 0.1", "a far too small step: the computer sees no change at all, and says 0")]
NOTE = "A neural network has millions of numbers, and measuring each one is hopeless. The project about backpropagation finds all slopes in one single pass, with the chain rule."
MISTAKES = [("A step that is as small as possible", "Computers round. Something like 0.00001 to both sides is good."), ("Going in the direction of the gradient to get lower", "It points uphill. Go against it."),
            ("Believing that flat means lowest", "The top of a hill is flat too, and so is a small hollow half way down")]
USE = ["Checking slopes that were worked out in another way", "Functions with few numbers"]
AVOID = ["Training a network by measuring: use backpropagation"]
EXERCISES = [("What is the slope of the path at 4?", "2. The slope there is twice the distance from the lowest place, which is at 3."), ("At which place is the slope 10?", "At 8."),
             ("A tap fills 3 cups in a minute, and a cup has 2 decilitres. How many decilitres in a minute?", "3 times 2 is 6. That is the chain rule.")]
SOURCES = []


def path(points=(), lines=(), **more):
    return dict(type="chart", x=(0, 6), y=(-1, 11), lines=[(curve(hill, 0, 6), "cold"), *lines], points=list(points), xlabel="hundred metres from the village", ylabel="height in metres", **more)


def tangent(x, s, w=1.1):
    return [(x - w, hill(x) - s * w), (x + w, hill(x) + s * w)]


def steps():
    return [
        step("A path in the fog", "Lost in the fog",
             """You are on a walk in the hills, and thick fog comes down. You cannot see anything, not even your own feet. You want to get down to the valley, where the path is lowest. What can you do? You can feel the ground. If it goes down in front
             of you, you know which way to go. In this project, the path begins at a height of ten metres, falls to one metre, and rises again. The lowest place is three hundred metres from the village. But in the fog, we do not know that. We only
             know what we feel under our feet.""", path([(1, 5, "hi", "you are here")]), "a path that falls and rises again"),
        step("One step up, one step along", "How steep is it?",
             """How do we put a number on steep? We take a step forward, and ask: how much did the height change, and how long was the step? Then we divide. We stand one hundred metres from the village, at a height of five. If we go one whole unit
             forward, the height falls by three. So it is minus three for one step. But the path bends on the way. With a much smaller step, one tenth, it is minus three point nine. With one hundredth, it is almost exactly minus four. The smaller the
             step, the closer we come to the true value, which is minus four. This number is called the slope, or, at school, the derivative. It is no magic. It is up divided by along, for a tiny step.""",
             path([(1, 5, "hi"), (2, 2, "muted")], [(tangent(1, -4), "hi", "slope -4")]), "the smaller the step, the better the answer"),
        step("The slope tells the way", "The slope tells the way",
             """Now listen to what the slope says. At one hundred metres it is minus four. Minus means that it goes down when we walk forward. So the valley is ahead of us. At five hundred metres, the slope is plus four. It goes up when we walk forward, so
             the valley lies behind us. And at three hundred metres the slope is zero. The ground is flat. We have found the lowest place, without seeing anything! The size of the number helps too: a large slope means that it is steep, and that the valley is still
             some way off.""", path([(1, 5, "hi"), (3, 1, "ok"), (5, 5, "bad")], [(tangent(1, -4), "hi", "at 1: slope -4"), (tangent(3, 0), "ok", "at 3: slope 0"), (tangent(5, 4), "bad", "at 5: slope 4")]),
             "minus, zero and plus"),
        step("A landscape has more than one direction", "More than one direction",
             """A path only goes forward and back. In open country, you can walk in every direction. So we ask twice: how steep is it towards the east, while we do not move to the north? And how steep towards the north, while we do not move to the east?
             At our place, the answers are four and six. This list of two slopes is called the gradient. Together they point in the direction in which it goes up the most. We want to go down, so we do the opposite of what the gradient says: a little to the
             west, and a little more to the south. One small step, and we are down from a height of seven to about three. A model with a million numbers does just the same, only in a million directions.""",
             dict(type="chart", x=(-3, 3), y=(-2, 2), w=520, h=350, xlabel="east", ylabel="north", segments=[(2, 1, 1.6, .4, "ok", "head"), (2, 1, 2.4, 1.6, "bad", "head")], points=[(2, 1, "hi", ""), (0, 0, "ok", "lowest place")],
                  labels=[(2.45, 1.8, "gradient", "bad"), (1.2, .25, "our step", "ok")]), "the gradient is 4 and 6; we go against it"),
        step("One change drives another", "One change drives another",
             """There is one more idea, and it is the heart of how networks learn. A car uses two cups of fuel for each kilometre. It drives fifty kilometres in an hour. How much fuel does it use in an hour? Two times fifty, so one hundred cups. You simply multiply. When
             one thing drives another, and that one drives a third, the slopes are multiplied. This is called the chain rule. A neural network is a long chain of such steps, from the input to the mistake at the end. And with this rule, we can say how the
             very first number influences the very last one.""", flow(("time", None, "hours"), ("way", "hi", "50 km for each hour"), ("fuel", "ok", "2 cups for each km")), "50 times 2: the slopes are multiplied"),
        step("What measuring costs", "Good and bad ways to measure",
             """What does measuring cost? For each direction we feel the ground twice, one tiny step to each side. For two directions that is four times. For a thousand directions it is two thousand times. A model with a billion numbers would need two
             billion measurements for one single step. That is hopeless, and a later project shows the way out. Be careful with the size of the step, too. If it is large, the answer is only roughly right. But if it is far too small, the computer rounds
             it away, sees no change at all, and says that the slope is zero.""", bars([("2 directions", 4, "ok"), ("100 directions", 200, "hi"), ("1,000 directions", 2000, "bad", "2,000")], w=320), "two measurements for each direction"),
        step("The slope tells the way", "What to remember",
             """To sum up. The slope says how fast something changes when you change something else a tiny bit. Up divided by along. Minus means that it goes down ahead, plus means that it goes up, and zero means flat. With many numbers, there is a slope for each one,
             and the list is called the gradient. It points uphill, so to get lower, you go the other way. And when one change drives another, you multiply. In the next project, we walk all the way down to the valley.""",
             path([(1, 5, "hi"), (3, 1, "ok"), (5, 5, "bad")]), "feel the ground, and you know the way"),
    ]
