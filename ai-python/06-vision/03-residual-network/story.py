"""The story of a tall building and a lift."""

from course import bars, flow, step

TITLE = "Residual Network"
SUBTITLE = "A message has to go through forty-nine floors. On the stairs it gets lost. With a lift, it arrives."
ABOUT = """
Deeper networks should be better, for each layer can build on the one before. For years, the opposite was true: beyond some depth, they got worse, even on the examples they had learned from.

The solution is one plus sign. What comes into a block is added to what comes out. Almost every large network today, also for language, has this shortcut.
"""
WORDS = [("residual, or skip connection", "the shortcut: what came in is added at the end"), ("block", "a few layers that belong together"), ("identity", "passing everything on unchanged"), ("degradation", "deeper networks get worse even on known examples"), ("zero start", "at first, each block does nothing")]
CODE = ["Block", "Deep", "learn", "leave_out"]
CASES = [("Time, L layers", "O(L)", "O(L)", "O(L)"), ("Extra weights for the shortcut", "none", "none", "a small layer, if the sizes change"), ("Blame that reaches the first layer", "all of it, through the shortcut", "nearly all", "without it: less with each layer")]
MISTAKES = [("The two sides of the plus have different sizes", "Then the shortcut needs a small layer of its own"), ("A shortcut around a single layer without a bend", "Then it is the same as a slightly different layer"), ("Making it deeper, although there is little to learn", "Here, 17 layers are as good as 49")]
USE = ["In every network with more than about ten layers"]
AVOID = ["Small networks: they work without it"]
EXERCISES = [("A block has learned to do nothing. What comes out with a shortcut, and what without?", "With it, exactly what came in. Without it, nothing."), ("Why is it called residual?", "The block only learns the rest, the difference between what comes in and what should come out."), ("Why can one block be left out without much harm?", "The message takes the lift past it, and the others hardly notice.")]
SOURCES = ["He, Zhang, Ren and Sun, *Deep Residual Learning for Image Recognition*, 2016; Veit, Wilber and Belongie, 2016, for leaving out blocks.", "The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0."]
HERO = 1


def steps():
    return [
        step("Deeper and deeper", "A very tall building",
             """In a tall office building, a message has to go from the ground floor to the top. On each floor, somebody reads it, improves it a little, and carries it on. The more floors, the better the message should get. That was what people thought about networks, too. But when they really built deep ones, something strange happened. With seventeen layers, it was worse than with five. With forty-nine, it was only guessing. On each floor, a little got lost, and at the top, nobody knew any more what it had been
             about.""", bars([("5 layers", 94, "ok", "94%"), ("17 layers", 83, "hi", "83%"), ("49 layers", 11, "bad", "11%")], w=300, top=100, title="digits read correctly"), "deeper should be better, but it is worse"),
        step("An empty block", "We build a lift",
             """The solution is so simple that you will hardly believe it. We build a lift. A copy of the message goes past the floor in the lift, and at the top, both are added: the message, and whatever the floor has to say about it. Now nobody has to copy the whole message any more. Everybody only adds what they want to improve. And if somebody has nothing to say, they stay silent, and the message still arrives in full. Without the lift, silence would have meant that everything is
             lost.""", flow(("message", "cold"), ("a floor adds a note", "hi"), ("message plus note", "ok"), back="the lift takes a copy past it", box_w=170), "the message, plus what the floor has to say"),
        step("Deeper and deeper", "Now the height does no harm",
             """Let us measure it. The same buildings, but now with a lift. With five layers, it is ninety-seven percent. With seventeen, ninety-seven. And with forty-nine, ninety-eight! The very same height at which the other one was only guessing. This was the breakthrough. Suddenly, networks with more than a hundred layers became possible, and they won all the competitions for recognising pictures. Admittedly, for our little digits seventeen would have been enough. But for difficult tasks, you need the
             height.""", dict(type="grid", rows=[["94%", "97%"], ["83%", "97%"], ["11%", "98%"]], row_labels=["5 layers", "17 layers", "49 layers"], col_labels=["stairs only", "with a lift"], cell_w=120, marks={"2,0": "bad", "2,1": "ok", "1,1": "ok", "0,1": "ok"}), "with the lift, depth does no harm"),
        step("The same number of weights", "It costs nothing",
             """What does this lift cost? Nothing at all. Both networks have exactly the same number of weights, almost thirty thousand. The only difference is a single plus sign in the program. And why does it help so much? Think of the way back. The blame has to get from the top to the ground floor. On the stairs, it gets weaker with every floor. But in the lift, it goes straight down, without losing anything. So the lowest floors also learn what they did wrong, right from the start.""",
             bars([("stairs only", 29802, None, "29,802"), ("with a lift", 29802, "ok", "29,802")], w=300, title="weights"), "one plus sign, and not one more weight"),
        step("Leave one block out", "If one floor is closed",
             """And now a mean experiment. After the training, we close one floor. Whoever comes there is sent on directly to the next. In the building without a lift, that is a disaster. It falls from eighty-three to eleven percent, because everybody relied on everybody else. With the lift, it is ninety-six in place of ninety-seven percent. You hardly notice it! Each floor only contributes a small improvement. If one is missing, the message is a little less polished, but it still
             arrives.""", dict(type="group", items=[bars([("all open", 83, None, "83%"), ("one closed", 11, "bad", "11%")], w=150, top=100, title="stairs only"), bars([("all open", 97, None, "97%"), ("one closed", 96, "ok", "96%")], w=150, top=100, title="with a lift")]), "one floor less, and nobody notices"),
        step("An empty block", "Begin with silence",
             """There is one more trick when you begin. In our building, all floors are silent at first. Each of them passes on the message without a comment. So a network with forty-nine layers starts out like a very small one, and small ones are easy to train. Then one floor after another begins to say something, when it has something useful to say. The network grows up, so to speak, while it is learning. You will find this idea in many modern networks: start simple, and add complexity only when it
             helps.""", flow(("all floors silent", "cold"), ("some begin to speak", "hi"), ("all of them help", "ok"), box_w=175), "it starts small and grows while it learns"),
        step("Deeper and deeper", "What to remember",
             """To sum up. In very deep networks, the message gets lost on the way, and so does the blame on its way back. A shortcut solves both. What comes into a block is added to what comes out. The block only has to learn what should change. This costs no weights, only one plus sign. If a block has nothing to say, the message still arrives. Remember this idea well. You will find it again in each of the great language models, there and back, on every single
             floor.""", flow(("in", "cold"), ("what should change?", "hi"), ("in plus change", "ok"), back="the shortcut", box_w=165), "a plus sign that changed everything"),
    ]
