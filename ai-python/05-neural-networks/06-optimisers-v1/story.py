"""The story of four hikers in the fog."""

from course import bars, step
from demo import START, hikers
from downhill import Plain, valley_slope, walk

TITLE = "Optimisers"
SUBTITLE = "Four hikers go down the same valley in the fog. One zigzags, one rolls like a ball, and one is called Adam."
ABOUT = """
Backpropagation says which way is down. But how large should the step be? And is it wise to follow every turn of the ground?

This project builds the four most important ways by hand, in a few lines each: plain steps, a rolling ball, own step sizes for every weight, and Adam, which combines the last two and trains most networks today.
"""
WORDS = [("learning rate", "how large the steps are"), ("momentum", "the ball rolls on, and the slope only changes its speed"), ("RMSprop", "every weight gets its own step size"), ("Adam", "a rolling ball with own step sizes"), ("stochastic gradient", "a slope that was only measured on a few examples, and so is a bit wrong"), ("learning rate schedule", "a plan for how the steps get smaller")]
CODE = ["Plain", "Ball", "OwnSteps", "Adam"]
CASES = [("Time for one step, w weights", "O(w)", "O(w)", "O(w)"), ("Extra space", "plain: none", "ball, own steps: w numbers", "Adam: 2 · w numbers"), ("Steps in a valley that is k times steeper across", "round valley: one", "ball: about √k", "plain: about k; too large a step flies out")]
MISTAKES = [("A step size that is a little too large", "The numbers explode. Make it ten times smaller, and try again."), ("The same step size for all methods", "Adam usually needs a much smaller one than plain steps"), ("Large steps until the end", "Near the bottom, you jump back and forth. Make them smaller and smaller.")]
USE = ["Adam as the first choice", "The ball for networks with pictures, if you have time to find a good step size"]
AVOID = ["Plain steps in narrow valleys"]
EXERCISES = [("The slope is 50 across. How far does a plain step with 0.035 go?", "50 · 0.035 = 1.75. That is over to the other side of the valley."), ("Why does Adam move by exactly 0.3 in both directions at the first step?", "It divides the slope by its own size, so only the direction is left."), ("What happens to the ball at the bottom?", "It rolls a bit too far, and comes back.")]
SOURCES = ["Polyak, 1964, for the ball; Tieleman and Hinton, 2012, for own steps; Kingma and Ba, *Adam*, 2015."]
HERO = 2


def paths(names, n=60):
    marks = {"plain steps": "bad", "a rolling ball": "hi", "own step sizes": "cold", "Adam": "ok"}
    lines = []
    for name in names:
        p = walk(hikers()[name], valley_slope, START, n)
        lines.append(([(float(a), float(b)) for a, b in p], marks[name]))
    return dict(type="chart", x=(-10, 3), y=(-1.6, 1.6), w=460, h=210, xticks=[], yticks=[], xlabel="along the valley", ylabel="across", lines=lines, points=[(*START, "new", "start"), (0, 0, "ok", "bottom")])


def steps():
    out = walk(Plain(.041), valley_slope, START, 12)
    return [
        step("A long and narrow valley", "A valley in the fog",
             """Four hikers stand high up in a long, narrow valley. It is foggy, and they cannot see anything. They only feel with their feet how steep the ground is, and in which direction it goes down. The valley is nasty. Across it is terribly steep, but along the valley, where the hut is, it goes down only a little. A network that learns is in exactly this position. It knows the slope at the place where it stands, and nothing else. How do you get to the bottom
             quickly?""", paths([]), "steep across, and almost flat along"),
        step("The size of a plain step", "How large is a step?",
             """The first hiker always goes where it is steepest. The steeper it is, the larger his step. But how large exactly? If his steps are tiny, he is still far up after two hundred of them. If they are just right, he gets to the bottom. And if they are only a little larger, a disaster happens. He steps across the valley, and lands higher up on the other side. There it is even steeper, so the next step is even larger. After a few steps, he has flown out of the valley. If you ever see a loss that explodes, this is
             why.""", dict(type="chart", x=(-10, 3), y=(-4, 4), w=460, h=210, xticks=[], yticks=[], xlabel="along the valley", ylabel="across", lines=[([(float(a), float(b)) for a, b in out], "bad")], points=[(*START, "new", "start"), (0, 0, "ok", "bottom")]), "each step lands higher than the last one"),
        step("Four hikers", "A rolling ball",
             """The first hiker zigzags. He always runs across the valley, because it is steepest there, and hardly gets on towards the hut. After one hundred and seventeen steps, he is there. The second one has an idea: he behaves like a rolling ball. The slope does not decide where he goes, it only changes his speed. Across the valley, it goes left, then right, and that cancels out. But along the valley, it is always the same direction, so he gets faster and faster. He needs only seventy-nine
             steps.""", paths(["plain steps", "a rolling ball"]), "zigzag, or rolling on"),
        step("The first step", "Own step sizes",
             """The third hiker sees it in another way. Why should he take equally large steps in both directions? Across, it is fifty, and along, it is only nine. So he remembers for each direction how steep it usually is there, and divides by that. Where it is steep, he takes careful steps, and where it is flat, bold ones. Adam does the same. His first step goes zero point three along the valley, and just as far across. The plain hiker would have jumped almost two across. A network has millions of directions, and each gets its own step
             size.""", bars([("plain, along", .31, None, "0.31"), ("plain, across", 1.75, "bad", "1.75"), ("Adam, along", .30, "ok", "0.30"), ("Adam, across", .30, "ok", "0.30")], w=290, title="the first step"), "careful where it is steep, bold where it is flat"),
        step("Four hikers", "Adam does both",
             """The fourth hiker is called Adam, and he has combined both ideas. He rolls like a ball, and he has his own step size for each direction. He is down after seventy-five steps, the quickest of all four. The hiker with only his own step sizes gets close very fast, but then he keeps dancing around the hut, because his steps never become smaller. Adam also forgives you if the step size is not chosen perfectly. That is why most networks today are trained with
             him.""", bars([("plain steps", 117, None, "117"), ("a rolling ball", 79, "hi", "79"), ("Adam", 75, "ok", "75")], w=310, title="steps to the bottom"), "Adam rolls, and measures his steps"),
        step("In the fog", "The slope is not exact",
             """In reality, it is even worse. The hikers do not know the exact slope. They only ask a few people for the way, because asking everybody would take too long. So each answer is a little wrong. With large steps, you never arrive like that, you keep stumbling around high above the ground. With small steps, it gets better, but it takes a long time. The best way is a plan: begin with large steps, and make them smaller and smaller. Then you are quick at first, and careful at the
             end.""", bars([("large steps", 11.762, "bad", "11.76"), ("small steps", .27, "hi", "0.27"), ("smaller and smaller", .036, "ok", "0.04")], w=290, title="height at the end"), "large steps first, small ones at the end"),
        step("Four hikers", "What to remember",
             """To sum up. The slope tells you where it goes down, and the optimiser decides how to walk. If the steps are too small, it takes for ever, and if they are too large, everything explodes. A rolling ball does not zigzag so much. Own step sizes help when some directions are steep and others flat. Adam does both, and is a good first choice. And make the steps smaller and smaller towards the end. If a network does not learn, the step size is the first thing that you should
             try.""", paths(["plain steps", "a rolling ball", "Adam"]), "three ways to the same hut"),
    ]
