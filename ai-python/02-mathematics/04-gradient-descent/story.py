"""The story of the best price for lemonade."""

from course import bars, curve, flow, step
from descent import descend, loss_slope, profit

TITLE = "Gradient Descent"
SUBTITLE = "The best price for lemonade is found by small steps downhill. Almost every AI model learns in just this way."
ABOUT = """
Gradient descent is the way almost every model in this course learns, from a line through a few points to the largest language model. It is one sentence: feel the slope, take a small step
downhill, and repeat.

The only thing that you choose is the length of the steps, the learning rate. Most of the trouble with training comes from it, so this project tries five of them.
"""
WORDS = [("loss", "a number that says how bad things are. Learning means making it smaller."), ("learning rate", "how long the steps are, compared with the slope"), ("step, or update", "new place = old place - learning rate · slope"),
         ("converge", "to settle down: the steps become so small that nothing changes any more"), ("local minimum", "a valley that is lower than everything around it, but perhaps not the lowest of all")]
CODE = ["descend", "profit", "loss_slope"]
CASES = [("Steps", "1, with the perfect step length", "a few dozen", "never arrives: the steps are far too small, or it runs away"), ("Time of one step", "O(n) for n numbers", "O(n)", "O(n), times the number of examples"), ("Space", "O(n), only the place", "O(n)", "O(n)"),
         ("Quality", "one valley: always the best place", "several valleys: a good one", "it ends in a poor valley, because of the start")]
MISTAKES = [("A learning rate that is too large: the loss jumps up and down, or grows without end", "Divide it by ten and try again"), ("A learning rate that is too small: nothing seems to happen", "Multiply it by three until the loss falls clearly"),
            ("Going along the slope and not against it", "Minus, not plus. If the loss grows from the very first step, look here.")]
USE = ["Any model with a smooth loss, above all with many numbers"]
AVOID = ["A problem with an exact formula, or with three numbers: just work it out, or try them all"]
EXERCISES = [("Each cup now costs 2 to make. What is the best price?", "The profit is (p - 2)(100 - 20p), the slope of the loss is 40p - 140, and the best price is 3.5."),
             ("Why does the rate 0.025 arrive in one single step?", "The slope changes by 40 for each unit of the price, and 1 / 40 is 0.025. For real models nobody knows this number."),
             ("How could you find the better of the two valleys?", "Start from several places, and keep the lowest end.")]
SOURCES = ["Cauchy described the method in 1847."]
HERO = 2


def valley(points=(), title=None):
    return dict(type="chart", x=(0.5, 5.5), y=(-90, 30), lines=[(curve(lambda p: -profit(p), 0.5, 5.5), "cold")], points=list(points), xlabel="price", ylabel="loss", title=title)


def walk(rate, n=8):
    return [(p, -profit(p)) for p in descend(loss_slope, 1.0, rate).places[:n]]


def steps():
    careful = walk(.01, 12)
    two = lambda x: x**4 - 6 * x**2 + 2 * x
    return [
        step("Which price is the best", "The best price for lemonade",
             """A child sells lemonade in front of the house. Each cup costs one coin to make. What should the price be? If the price is one coin, many people come, but there is no profit at all. If the price is five coins, nobody
             buys. Somewhere in between is the best price. With two coins, sixty cups are sold, and each one brings one coin of profit. That makes sixty. With three coins it is eighty, and with four it is sixty again. For five prices, we can simply try them all.
             But a model has millions of numbers, and nobody can try everything. We need a way to find the best place by walking.""",
             bars([("price 1", 0, None), ("price 2", 60, None), ("price 3", 80, "ok"), ("price 4", 60, None), ("price 5", 0, None)], w=340), "the profit for five prices"),
        step("The profit upside down", "Turn the mountain into a valley",
             """We want the highest profit. But in this field, people always look for the lowest point of something. So they turn the picture upside down, and put a minus sign in front. A profit of eighty becomes minus eighty. The mountain becomes a valley, and the best price lies at the bottom.
             The number that should become as small as possible has a name: the loss. You will hear it in every project from now on. The loss says how bad things are, and learning means making the loss smaller. Now, how do we get to the bottom?""",
             valley([(1.5, -35, "hi", "slope -60"), (3, -80, "ok", "slope 0"), (4, -60, "bad", "slope 40")]), "the best price lies at the bottom"),
        step("One step after another", "One step after another",
             """We walk as if we were in thick fog. We begin at a price of one coin, and feel the slope under our feet. It is minus eighty, so the way down is ahead, and it is steep. We take one hundredth of the slope as our step. That is eight tenths, so we go from one coin to one coin
             eighty. There we feel the slope again. It is less steep, so the next step is shorter, to two twenty-eight. Then two fifty-seven, and two seventy-four. The nearer we come to the bottom, the shorter the steps become, all by themselves. After twenty-three steps we stand at three
             coins, and the ground is flat. This walk is called gradient descent.""", valley([(p, v, "hi" if k else "bad") for k, (p, v) in enumerate(careful)]), "each step is shorter than the one before"),
        step("How long should a step be", "How long should a step be?",
             """We took one hundredth of the slope. That number is called the learning rate, and it is the one thing we choose ourselves. If it is far too small, we creep. After a thousand steps we have still not arrived. If it is a little too large, we jump over the bottom to the other side, and back again, and it
             takes one hundred and thirty-six steps. If it is far too large, each jump lands higher up than the one before. The price goes to six, then below zero, then above eight, and we fly out of the valley. So when a model does not learn, look at the learning rate
             first. Creeping means that it is too small. Jumping about means that it is too large.""",
             bars([("far too small", 1000, "bad", "not there after 1000"), ("careful", 23, "ok"), ("just right", 1, "ok"), ("a little too large", 136, "hi"), ("far too large", 39, "bad", "ran away")], w=300, top=1000), "the steps until the bottom, for five learning rates"),
        step("Two valleys", "What if there are two valleys?",
             """The lemonade has only one valley, so we always find the best price. But a landscape can have several. Imagine two valleys with a hill between them, one deep and one not so deep. If you start on the left, you end in the deep one. If you start on the right, you end in the other one, and there the ground is flat as well. You feel
             no slope, so you stay, and you never learn that there was something better behind the hill. Such a place is called a local minimum. Large networks have so many directions to go in that they rarely get stuck badly. Still, the start matters, and it is good to try more than one.""",
             dict(type="chart", x=(-3, 3), y=(-15, 35), lines=[(curve(two, -3, 3), "cold")], points=[(-3, two(-3), "ok"), (-1.81, two(-1.81), "ok", "deep"), (3, two(3), "hi"), (1.64, two(1.64), "hi", "not so deep")]), "two starts, two ends"),
        step("One step after another", "What to remember",
             """To sum up. The loss says how bad things are, and we want it as small as possible. Feel the slope, and take a small step against it. Do that again and again, until the ground is flat. The learning rate decides how long the steps are: too small, and you creep; too large, and you jump away. This is
             how a straight line learns, and it is how the largest language model in the world learns. The loss is different, and there are billions of directions. But the walk is the same.""",
             flow("feel the slope", ("step downhill", "hi"), ("flat?", "ok"), back="no: once more"), "the walk that almost every model learns by"),
    ]
