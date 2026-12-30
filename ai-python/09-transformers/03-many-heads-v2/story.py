"""The story of readers who share the work by themselves."""

from course import bars, flow, step

TITLE = "Many Heads with PyTorch"
SUBTITLE = "Three questions at once. Nobody assigns the work, and still each reader finds a task of its own."
ABOUT = """
By hand, we told each reader what to look for. Here, nobody does. The network only sees questions and answers.

Then we look inside, and even send single readers home. In this way, we find out who does what, and who is needed. Researchers examine large language models in the same way.
"""
WORDS = [("specialisation", "each head takes on a task of its own"), ("ablation", "switching something off, to see what it was good for"), ("redundancy", "two heads do the same, so one can be spared"), ("pruning", "taking out heads that nobody needs")]
CODE = ["cards", "Readers", "learn", "right"]
CASES = [("Time for n cards, d numbers", "O(n² · d)", "O(n² · d)", "O(n² · d)"), ("Space, h heads", "O(n² · h)", "O(n² · h)", "O(n² · h)"), ("Right answers", "enough heads: all", "too few: some questions suffer", "one head for everything: about half")]
MISTAKES = [("Believing that every head has a clear task", "In large models, many do something that nobody can put into words"), ("Judging a head only by where it looks", "Switch it off, and see what is missing"), ("More and more heads", "Once there are enough, more do not help")]
USE = ["Whenever a network has to look for several things at once"]
AVOID = ["If there is only one simple question. Then one head is enough."]
EXERCISES = [("Without head A, only the question about the colour suffers. What was its task?", "To look for cards of the same colour."), ("Two heads look at the beginning. What happens if only one of them is missing?", "Little: the other one can do most of it, 96% or 87% stay right."), ("Why does guessing give about 12% here?", "There are 8 possible answers: 1 / 8 = 12.5%.")]
SOURCES = ["Voita and others, *Analyzing Multi-Head Self-Attention: Specialized Heads Do the Heavy Lifting, the Rest Can Be Pruned*, 2019; Michel, Levy and Neubig, *Are Sixteen Heads Really Better than One?*, 2019."]
HERO = 1


def steps():
    return [
        step("Three questions for each card", "Three questions for each card",
             """We lay sixteen cards in a row. Each has a colour and a shape. And for every card, there are three questions. Which shape is on the card just before? Which shape did the first card of the same colour have? And which colour did the whole row begin with? For the first question, you look next door. For the second, you search the whole row for a colour. For the third, you look at the very beginning. So they are three quite different ways of looking, and the network has to answer all of them at the same
             time.""", flow(("the card before", "cold"), ("the same colour", "hi"), ("the beginning", "ok"), box_w=155), "three ways of looking at the same time"),
        step("How many readers", "How many readers are needed?",
             """With only one reader, the network gets fifty-nine percent right. It has to squeeze three questions into one look. With two readers, it is seventy-eight percent. Two of the questions now work, but the one about the colour still fails. With four readers, everything is right. With eight, too, but it cannot get any better than that. And all these networks have exactly the same number of weights! They are not larger. The work is only divided in another way. Good organisation is sometimes worth more than
             size.""", bars([("1 reader", 59, "bad", "59%"), ("2 readers", 78, "hi", "78%"), ("4 readers", 100, "ok", "100%"), ("8 readers", 100, "ok", "100%")], w=300, top=100, title="right answers, with equally many weights"), "the same size, but better organised"),
        step("Who does what", "Who does what?",
             """Now we become curious, and look at the four readers one by one. The first one looks at cards of the same colour, with ninety-nine percent. The third one looks at the card just before, with ninety-seven. And the other two both look at the beginning of the row. So they have shared the work among themselves! Nobody has asked them to. We only said what the right answers are. As it was easier to specialise than to do everything a little, that is how it turned out. It is rather like in a good
             team.""", dict(type="grid", rows=[["99%", "", ""], ["", "", "100%"], ["", "97%", ""], ["", "", "100%"]], row_labels=["reader A", "reader B", "reader C", "reader D"], col_labels=["same colour", "card before", "beginning"], cell_w=108, marks={"0,0": "ok", "1,2": "hi", "2,1": "ok", "3,2": "hi"}), "they have shared the work by themselves"),
        step("Send one home", "Send one of them home",
             """But is it really true that they do this work? There is a simple test: send one home, and see what goes wrong. Without the reader for colours, the question about the colour falls from one hundred to sixteen percent. Everything else stays perfect. Without the reader for the card before, only this question falls, to twelve percent, and that is pure guessing. So our suspicion is proved. You do not only watch where somebody looks. You also check what is missing when they are not
             there.""", dict(type="grid", rows=[["100%", "100%", "100%"], ["100%", "16%", "100%"], ["12%", "100%", "100%"]], row_labels=["all four", "without A", "without C"], col_labels=["card before", "same colour", "beginning"], cell_w=108, marks={"1,1": "bad", "2,0": "bad"}), "what is missing shows what somebody did"),
        step("Send one home", "A job done twice",
             """And the two readers who both look at the beginning? If one of them goes home, the question is still answered correctly in ninety-six or eighty-seven percent of the cases. The other one steps in. So one of them would almost be enough. The same is true for large language models. Researchers have switched off single readers there, and often hardly anybody noticed. Some could even be taken out for good, and the model became faster. But a few are important, and without them, a lot goes
             wrong.""", bars([("all four", 100, "ok", "100%"), ("without B", 96, "hi", "96%"), ("without D", 87, "hi", "87%")], w=300, top=100, title="right about the beginning"), "if one is missing, the other steps in"),
        step("Who does what", "What to remember",
             """To sum up. Several readers can answer several questions at once, without a single extra weight. Nobody has to assign the work. In training, they specialise by themselves. If you want to know what one of them does, look at where it looks. Then switch it off, and see what is missing. Some are irreplaceable, and others do a job that is already being done. One thing helped us here without our mentioning it: each card knew its place in the row. How do words know where they
             stand?""", flow(("look where it looks", "cold"), ("switch it off", "hi"), ("what is missing?", "ok"), box_w=165), "watch it, and then switch it off"),
    ]
