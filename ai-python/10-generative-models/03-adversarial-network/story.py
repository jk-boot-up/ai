"""The story of a forger and an expert."""

from functools import cache

import torch
from course import bars, flow, step
from forger import Judge, digits, duel, expert, forger, paint

TITLE = "Adversarial Network"
SUBTITLE = "A forger who has never seen a real digit, and an expert who only says yes or no. Both get better and better."
ABOUT = """
Who can best judge whether a picture looks real? Another network! So let two of them play against each other: one forges, and the other tries to catch the forgeries.

This duel has given us astonishingly sharp pictures, also of faces that do not exist. But it is a wild ride, and this project shows both sides.
"""
WORDS = [("generator", "the forger: turns random numbers into pictures"), ("discriminator", "the expert: real or false?"), ("adversarial training", "the two learn against each other"), ("mode collapse", "the forger always paints the same few things"), ("deepfake", "a deceptively real picture or video of somebody")]
CODE = ["forger", "expert", "duel", "paint", "Judge"]
CASES = [("Time for one forgery, w weights", "O(w)", "O(w)", "O(w): a single go"), ("Space", "O(w)", "O(w)", "O(w)"), ("Training", "balanced: good forgeries", "it goes up and down", "one is too strong: only a few kinds, or none")]
BIGGER = "Sharp faces with a million points were trained for weeks on several large graphics chips. The duel itself is the same."
MISTAKES = [("Looking only at the errors of the two", "They go up and down, and say little. Look at the pictures, and count."), ("Letting one of them become too strong", "Then the other one no longer learns anything from it"), ("Being satisfied with a few good pictures", "Check whether all kinds occur")]
USE = ["If one picture has to be ready very quickly, or for making pictures larger and sharper"]
AVOID = ["For deceiving people", "If the training has to be reliable: the next project is better at that"]
EXERCISES = [("The expert is right in 50% of all cases. Is it a bad one?", "Not necessarily. Perhaps the forgeries are so good that nobody can do more than guess."), ("How does the forger find out what a digit looks like?", "Only through the expert: it says in which direction the picture would look more real."), ("Why does the forger get random numbers?", "Otherwise, it would always paint the same picture.")]
SOURCES = ["Goodfellow and others, *Generative Adversarial Nets*, 2014. The digits come with scikit-learn."]
HERO = 3


def heat(x, title=None, cell=17):
    """An 8 by 8 picture as grey squares."""
    d = dict(type="heat", rows=[[round(min(max(float(v), 0), 1), 2) for v in row] for row in x.reshape(8, 8)], cell=cell, text=False, top=1.0)
    return d | ({"title": title} if title else {})


@cache
def shown():
    torch.set_num_threads(1)
    x, y, _, _ = digits()
    f, e = forger(), expert()
    first = paint(f, 3)
    duel(f, e, x, 3000)
    z = paint(f, 200, 5)
    return first, z[Judge(x, y).sees(z)[0]][:4]


def steps():
    first, best = shown()
    return [
        step("The first forgery", "The first forgery",
             """A forger wants to paint digits. But they have a problem: they have never seen one. All they have is a handful of random numbers, and a brush. The first pictures are only grey flicker. Then they go to an expert. The expert knows real digits, and looks at each picture closely. Real or false, that is all they say. But there is a hint in it. The forger also learns in which direction the picture would have looked a little more real. Can you learn to paint like this, without ever seeing an
             original?""", dict(type="group", items=[heat(z) for z in first]), "grey flicker is how it begins"),
        step("The duel", "The duel",
             """Both of them are beginners at first. The expert gets real and false pictures in turn, and learns to tell them apart. Then it is the forger's turn, and they learn to fool exactly this expert. After that, the expert looks more closely, and the forger has to become better again. So they push each other higher and higher. Nobody has to say what makes a good picture. The expert finds it out by themselves, and always asks for exactly what is still missing. It is like two chess players who grow with each
             other.""", flow(("the forger paints", "hi"), ("the expert judges", "cold"), back="both learn from it", box_w=175), "each one makes the other one better"),
        step("The duel", "It is a wild ride",
             """How is it going? After five hundred rounds, thirty-four percent of the forgeries are already clear digits. So it goes on like that, doesn't it? No! After fifteen hundred rounds, it is only sixteen percent. Then it rises again, to thirty-one. It goes up and down, and nobody can say when it is finished. The expert, meanwhile, is right in about sixty percent of the cases, and fifty would be pure guessing. With other methods, you see an error that gets smaller. Here, there are two opponents, and the goal keeps moving all the
             time.""", dict(type="chart", x=(0, 3100), y=(0, 45), xlabel="rounds", ylabel="clear, in percent", xticks=[(500, "500"), (1500, "1,500"), (3000, "3,000")], yticks=[(0, "0"), (30, "30")], lines=[([(0, 0), (500, 34), (1000, 18), (1500, 16), (2000, 17), (2500, 28), (3000, 31)], "hi")]), "it goes up and down"),
        step("The best forgeries", "The best forgeries",
             """These are some of its best works. The judge takes the first one for a four, and the next ones for sixes. And they are sharper than those from the clouds, with dark lines and bright paper. The expert would have noticed soft edges at once! Are they copies? They cannot be, for the forger has never seen a single original. Everything they know, they have learned from the expert's yes and no. With the same method, only much larger, people have made faces that look completely real. But these people do not
             exist.""", dict(type="group", items=[heat(z) for z in best]), "painted without ever seeing an original"),
        step("If one of them is too strong", "If one of them is too strong",
             """What happens if the two are not equally strong? We let the forger learn ten times as fast. Then something funny happens. They discover that one or two digits work well with this expert, and from then on, they paint only those. Only two of ten kinds are left, and hardly any of them are clear. Why should they try anything else, if it works? If the expert is the faster one, it goes quite well here, with thirty-eight percent. But with larger pictures, a perfect expert can also be a disaster. If everything is wrong, you learn nothing from
             it.""", bars([("both equally fast", 10, "ok", "10 kinds"), ("a fast expert", 9, "ok", "9 kinds"), ("a fast forger", 2, "bad", "2 kinds")], w=270, top=10, title="different digits"), "whoever wins too easily gets lazy"),
        step("The best forgeries", "A word of caution",
             """We have to talk about something serious here. A machine that makes false things look real can also be used to deceive. There are videos of people who say things that they have never said. Honest use looks different. You say that a picture was made by a machine. You do not put real people into scenes without their consent. And as a viewer, you ask where a picture comes from, before you believe it. The duel goes on in the real world, too, because there are also experts that find such
             forgeries.""", flow(("where does it come from?", "hi"), ("who says so?", "hi"), ("only then believe it", "ok"), box_w=175), "ask first, and then believe"),
        step("The duel", "What to remember",
             """To sum up. Two networks play against each other. One paints forgeries from random numbers, and the other tries to catch them. Each one makes the other better, and the pictures become sharp. But the training is wild. It goes up and down, and if one of them becomes too strong, the forger may paint always the same few things. So count how many different things there are, and not only how good they look. Isn't there a calmer way to sharp pictures? There is. It begins with a washing machine, and with a lot of
             fog.""", flow(("forge", "hi"), ("catch", "cold"), ("become better", "ok"), box_w=145), "a duel in which both of them win"),
    ]
