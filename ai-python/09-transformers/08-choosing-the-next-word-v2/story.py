"""The story of one model that writes coldly and warmly."""

from course import bars, flow, step

TITLE = "Choosing the Next Word with PyTorch"
SUBTITLE = "One and the same model, but one, a hundred and sixty-five, or two hundred different stories. It only depends on the choice."
ABOUT = """
By hand, we chose ingredients for a soup. Now a real little model writes stories, and we can count what the choice does to them.

There are two things that one would like to have: many different stories, and stories without mistakes. The warmth pulls in one direction, and cutting off in the other.
"""
WORDS = [("temperature", "the warmth: how much of a chance unlikely words get"), ("diversity", "how many different texts there are"), ("quality", "how many of them are without a mistake"), ("nucleus", "the likely words that together make up the share"), ("seed", "a fixed start for the dice, so that the same text comes out again")]
CODE = ["cut", "write", "mistakes", "learn"]
CASES = [("Time for one choice, m words", "O(m)", "O(m log m), because of the sorting", "O(m log m)"), ("Space for b texts", "O(b · m)", "O(b · m)", "O(b · m)"), ("Without a mistake", "cold: all", "medium: most", "very warm: none")]
MISTAKES = [("Judging a model by one single warmth", "It may only have been set badly"), ("High warmth, and wondering about nonsense", "Even a good model writes nonsense if you force it to"), ("Not fixing the start of the dice in tests", "Then every run gives something else")]
USE = ["About half warmth together with a share of 90% is a good start"]
AVOID = ["High warmth for facts, programs or numbers"]
EXERCISES = [("Why are all 100 stories the same with a warmth of 0?", "There is no chance any more. It always takes the same path."), ("After \"in the\", only one word makes up 90%. Why?", "The place has already been mentioned, and it must be the same."), ("At each of 30 words, the chance of nonsense is 5%. How many stories are without nonsense?", "0.95 to the power of 30: about 21%.")]
SOURCES = ["Holtzman and others, *The Curious Case of Neural Text Degeneration*, 2020."]
HERO = 1


def steps():
    return [
        step("Always the likeliest word", "One story, a hundred times",
             """We take the little model from before, which writes about children and animals. This time, it does not learn anything new. We only change how it chooses its words. First, always the likeliest one. One day Tom went to the forest. In the forest he met a cat. The cat purred loudly. He ate a cake, and the cat went home with Tom. A nice story, without any mistake! We ask for another one, and get the same. And again. A hundred requests, and always the same story. It is safe, but you will not buy a second
             book.""", bars([("stories", 100, None, "100"), ("different ones", 1, "bad", "1")], w=290, title="always the likeliest word"), "a hundred stories, and all the same"),
        step("Warmer and warmer", "Warmer and warmer",
             """Now we make it warmer. With half the warmth, there are suddenly one hundred and sixty-five different stories among two hundred, and all of them are without a mistake! With normal warmth, there are a few more, but only eighty-one percent are right. At one and a half, it collapses: ten percent. So you do not pay for variety at first, and then you pay a lot. The best place is often a little on the cool side. There, the model still dares to do something, but does not say anything it hardly believes
             itself.""", dict(type="chart", x=(0, 2.6), y=(0, 105), xlabel="warmth", ylabel="percent", xticks=[(0, "0"), (.5, "half"), (1, "1"), (1.5, "1.5"), (2.5, "2.5")], yticks=[(0, "0"), (100, "100")], lines=[([(0, .5), (.5, 82.5), (1, 90), (1.5, 99.5), (2.5, 100)], "hi", "different"), ([(0, 100), (.5, 100), (1, 81), (1.5, 10.5), (2.5, 0)], "ok", "right")]), "a little cool is often best"),
        step("Much too warm", "Much too warm",
             """What does it sound like if you turn the wheel all the way up? One day he any sang Ida cake read went tired in the Lea was dog not a along with the loudly could song. It is as if somebody were talking in a fever! And yet it is the same model that wrote perfect stories before. It has not forgotten anything. We have only forced it to take words that it finds quite unsuitable. So if a language model talks nonsense, it does not have to be a bad one. Perhaps it is only set
             badly.""", flow(("the same model", "cold"), ("half warm: perfect", "ok"), ("very warm: a fever", "bad"), box_w=165), "it has not forgotten anything"),
        step("Cut off the nonsense", "Cut off the nonsense",
             """Can we save the warm stories? With a warmth of one and a half, only ten percent were right. Now we only allow the five best words at each place. At once, it is fifty-six percent! And if we allow only the words that together make up ninety percent, it is just as many. There are still one hundred and ninety-four different stories. The few bad words had caused most of the damage. Each one was unlikely, but in thirty words, there is nearly always one of them. And one wrong word is enough to spoil a
             story.""", bars([("everything allowed", 10.5, "bad", "10.5%"), ("the 5 best", 56, "ok", "56.0%"), ("the likely 90%", 56, "ok", "56.0%")], w=290, top=100, title="without a mistake, at the same warmth"), "a few bad words do most of the damage"),
        step("Sure and unsure", "Sure and unsure",
             """Why is the share cleverer than a fixed number? We look at two places in the text. After one day, a name must follow. Six children are possible, and all of them are needed to make up ninety percent. So the model may choose freely. Then comes a different place. One day Mia went to the park. In the. Here, only one word makes up ninety percent: park. The choice has shrunk to a single word, and a mistake is hardly possible. So the same rule is generous in one place, and strict in the
             other.""", dict(type="grid", rows=[["mia", "tom", "lea", "ben", "ida", "max"], ["park", "", "", "", "", ""]], row_labels=["one day ...", "in the ..."], cell_w=62, marks={**{f"0,{i}": "hi" for i in range(6)}, "1,0": "ok"}), "generous here, and strict there"),
        step("Warmer and warmer", "What to remember",
             """To sum up. The same model can be boring, lively or crazy. It only depends on how its next word is chosen. With no warmth, there is always the same text. With a little warmth, there are many, and hardly any mistakes. With too much, it becomes nonsense. Cutting off the unlikely words saves a lot, best with a share, which adapts by itself. So before you blame a model, look at how it is set. There is one more thing that you will have noticed in chat programs: the first word takes longer than all the
             others. Why is that?""", flow(("cold for facts", "cold"), ("warm for stories", "hi"), ("always without the nonsense", "ok"), box_w=175), "the setting makes the difference"),
    ]
