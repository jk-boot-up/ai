"""The story of a finished network and two narrow tables."""

from course import bars, flow, step

TITLE = "Low-Rank Adaptation"
SUBTITLE = "If you need a coat for the winter, you do not grow new skin. You put something on. A finished model can do that, too."
ABOUT = """
A finished model is to learn something new. You could change all of its weights. But that is expensive, and with only a few examples, it even goes wrong easily.

Low-rank adaptation leaves the model exactly as it is. It only adds two narrow tables next to each large one. Here, you build that by hand, with all the slopes.
"""
WORDS = [("low-rank adaptation", "LoRA: a small add-on instead of new weights"), ("rank", "how narrow the two tables are"), ("frozen weights", "weights that are no longer changed"), ("merging", "melting the add-on into the large table"), ("catastrophic forgetting", "learning the new, and losing the old")]
CODE = ["Net", "Net.attach", "Net.melt", "Net.slopes", "learn", "changed_teacher", "error"]
CASES = [("Weights that learn, table of a by b, width r", "O(r · (a + b))", "O(r · (a + b))", "O(a · b), if r is as wide as the table"), ("Extra time in use", "none, after melting", "O(r · (a + b))", "O(r · (a + b))"), ("Error with few examples", "small, if the change is simple", "smaller than with all weights", "large, if the new task has nothing to do with the old one")]
MISTAKES = [("Starting both narrow tables with chance", "Then the finished model is disturbed from the first moment. One of them starts with zeros."), ("Starting both with zeros", "Then neither gets a slope, and nothing ever happens"), ("Making the add-on as wide as possible", "Then it learns every accident again")]
USE = ["A finished model, a related task, and few examples"]
AVOID = ["If the new task has nothing to do with the old one"]
EXERCISES = [("A table is 1,000 by 1,000, and the add-on has width 8. How many numbers does each have?", "1,000,000 and 16,000."), ("Why does the add-on change nothing at the beginning?", "One of the two tables is all zeros, and something times zero is zero."), ("How do you get the old model back?", "Take the add-on off again.")]
SOURCES = ["Hu and others, *LoRA: Low-Rank Adaptation of Large Language Models*, 2021."]
HERO = 2


def steps():
    return [
        step("A finished network", "A finished network",
             """Winter is coming, and you are cold. What do you do? You do not grow new skin. You put on a coat. With finished models, for a long time, people tried to do the harder thing. If a model was to learn something new, all of its weights were changed. Our small network has three thousand of them. In its old job, it is almost perfect. In a new, related job, its error is one hundred and fifty times as large. And we have only one hundred and fifty examples for it. Can it learn that, without being rebuilt
             completely?""", bars([("old task", 2, "ok", "0.002"), ("new task", 299, "bad", "0.299")], w=290, title="error"), "good at the old, bad at the new"),
        step("Two narrow tables", "Two narrow tables",
             """The idea is this. The large table stays just as it is. Next to it, we put a small add-on. The large table has forty rows and sixty columns, so two thousand four hundred numbers. The add-on consists of two narrow tables. One leads from forty down to only two, and the other one from two back up to sixty. Together, that is two hundred numbers. The new knowledge has to squeeze through this narrow place. And one of the two begins with nothing but zeros. So at first, the coat weighs nothing, and the model behaves exactly as
             before.""", dict(type="group", items=[dict(type="grid", rows=[["2,400 numbers"]], cell_w=130, cell_h=100, marks={"0,0": "dim"}, title="stays as it is"), dict(type="grid", rows=[["80"]], cell_w=36, cell_h=100, marks={"0,0": "ok"}, title="down"), dict(type="grid", rows=[["120"]], cell_w=130, cell_h=34, marks={"0,0": "ok"}, title="and up")]), "squeezed through a narrow place"),
        step("Learn with 150 examples", "Who learns best?",
             """Now three of them compete, with the same one hundred and fifty examples. A new network that starts from nothing has an error of zero point one one. The finished one, if all weights may change, comes to about zero point zero five. That is better, because it already knew something. And with only the add-on, it is zero point zero zero six. That is almost eight times better, with a tenth of the weights! How can less be more? Whoever may change everything also learns every accident in the few examples. The narrow coat has no room for
             that.""", bars([("from nothing", 109, "bad", "0.109"), ("change all", 47, "hi", "0.047"), ("only the add-on", 6, "ok", "0.006")], w=290, title="error in the new task"), "less room, and fewer mistakes"),
        step("How narrow", "How narrow?",
             """How narrow should it be? With a width of one, the error is still large. One single direction is not enough for the change. With two, it is smallest. That is no accident, because our new task really differs from the old one in only two directions. With four, it hardly gets any worse. With sixteen, there are almost as many weights as in the network itself, and the error is five times as large. So you do not know the right width beforehand. But one thing helps: related tasks usually differ in only a few
             directions.""", bars([("1 wide", 84, "bad", "0.084"), ("2 wide", 6, "ok", "0.006"), ("4 wide", 8, "ok", "0.008"), ("16 wide", 31, "hi", "0.031")], w=290, title="error in the new task"), "too narrow, just right, and too wide"),
        step("Take it off, or melt it in", "Off with the coat",
             """And what about the old task? If all the weights have been changed, the old model is gone. But with the add-on, you just take the coat off again. The error in the old task is exactly as before, because nobody has touched the large tables. Or you do the opposite. If you want to wear the coat for ever, you melt it in. The add-on is added to the large table once, and then it disappears. The answers stay the same, and there is no more extra work. So you can choose: change it any time, or as fast as
             before.""", flow(("take it off: the old model", "ok"), ("wear it", "hi"), ("melt it in: no extra work", "ok"), box_w=185), "off again, or for ever"),
        step("Two narrow tables", "How does it learn?",
             """How do the narrow tables know what they have to do? As always, with slopes. For the large table, we work out in which direction it would have to change. But then we do not change it. We hand the wish on to the two narrow ones. It is like a landlord who says, you may not move the walls, but you may put up a shelf. One little detail matters here. If both tables began with zeros, no wish would get through, and nothing would ever happen. So one begins with zeros, and the other one with
             chance.""", flow(("a wish for the wall", "cold"), ("the wall stays", "bad"), ("so a shelf gets it", "ok"), box_w=160), "the walls stay, the shelf changes"),
        step("Learn with 150 examples", "What to remember",
             """To sum up. A finished model does not have to be rebuilt in order to learn something new. The large tables stay frozen, and beside them, two narrow ones learn. That needs only a small part of the weights, and with few examples, it is often even better. You can take the add-on off again, or melt it in. The most practical thing is still to come, though. A coat weighs almost nothing, so you can have several of them. In the next project, one single model serves three customers, and puts on a different cap for each of
             them.""", flow(("the model stays", "cold"), ("a small add-on", "hi"), ("something new", "ok"), box_w=155), "put something on, and stay the same"),
    ]
