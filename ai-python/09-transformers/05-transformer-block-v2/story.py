"""The story of a secret recipe book."""

from course import bars, flow, step

TITLE = "Transformer Block with PyTorch"
SUBTITLE = "What happens if you take a part out? A secret recipe book shows what looking, thinking and the shortcut are for."
ABOUT = """
Everybody can list the parts of a brick. But what are they good for? The best way to find out is to leave one out, and see what no longer works.

The task needs two abilities: fetching ingredients from other places, and knowing what comes out when they are mixed.
"""
WORDS = [("ablation", "leaving out a part, to see what it is good for"), ("depth", "how many bricks stand on top of each other"), ("width", "how many numbers each word has"), ("GELU", "a soft switch, used in nearly all transformers"), ("parameters", "another word for weights")]
CODE = ["recipes", "Block", "Tower", "learn", "right"]
CASES = [("Time for n words, d numbers, f floors", "O(f · (n² · d + n · d²))", "the same", "the same"), ("Weights", "O(f · d²)", "O(f · d²)", "O(f · d²)"), ("High towers", "with shortcuts: easy to train", "slow without a warm start", "without shortcuts: hardly at all")]
MISTAKES = [("Leaving out a part, and training only once", "Luck plays a part. In serious work, repeat it several times."), ("Believing that attention does everything", "Two thirds of the weights are in the thinking part"), ("Making it wider without need", "Twice the width means four times the weights")]
USE = ["Whenever you change a building plan: take one part out at a time"]
AVOID = ["Changing several parts at once. Then nobody knows what helped."]
EXERCISES = [("There are 5 ingredients, and always 3 are mixed. How many recipes are there?", "5 · 5 · 5 = 125."), ("Guessing is right in about 10% of the cases. Why does it reach 28% without looking?", "It knows one of the three ingredients, and some results are more frequent with it."), ("A brick with 48 numbers has about 28,000 weights. And one with 96?", "About four times as many: some 111,000.")]
SOURCES = ["Vaswani and others, *Attention Is All You Need*, 2017; Geva and others, *Transformer Feed-Forward Layers Are Key-Value Memories*, 2021."]
HERO = 1


def steps():
    return [
        step("Look and think", "A secret recipe book",
             """Imagine a kitchen with five ingredients that stand in a long row. At each place, the network has to mix the one here with the two before it, and say what comes out. That is written in a secret recipe book with one hundred and twenty-five recipes. Nobody shows the book to the network. It only sees results, and has to work out the recipes from them. It needs two things for that. It has to look: which two stood before me? And it has to know: what do these three make
             together?""", flow(("fetch the others", "hi"), ("know the recipe", "ok"), box_w=160), "look, and then know"),
        step("Take something out", "Take the looking out",
             """A complete brick gets everything right, one hundred percent. Now we take out the looking. Each word only knows itself, and has no idea which ones stood before it. It falls to twenty-eight percent. That is a little better than blind guessing, because one of three ingredients is still known. But more is not possible, however long it learns. It is like a cook who has a lot of experience, but is standing in the dark. They cannot use their knowledge, because they do not know what is in the
             pot.""", bars([("complete", 100, "ok", "100%"), ("without looking", 28, "bad", "28%")], w=290, top=100, title="right answers"), "it knows a lot, but it sees nothing"),
        step("Take something out", "Take the thinking out",
             """Next, we put the looking back in, and take out the thinking. Now it reaches eighty percent. That is surprisingly good! The looking can already do a bit of calculating on its own. But for the last fifth, it is not enough. There is no place where it could remember so many recipes. Researchers have found the same thing in large language models. A great deal of what they know about the world, for example which city is the capital of which country, sits in the thinking parts. Looking finds things, and thinking knows
             them.""", bars([("complete", 100, "ok", "100%"), ("without thinking", 80, "hi", "80%"), ("without looking", 28, "bad", "28%")], w=290, top=100, title="right answers"), "knowledge sits in the thinking part"),
        step("Stack them high", "Stack them high",
             """What is gained by a higher tower? We give narrower bricks only a short training. Two of them reach fifty-three percent, and eight of them ninety-one. With more floors, more can be worked out in the same time. Now we take the shortcuts away. With two floors, it hardly makes a difference. But with eight, it falls to eighteen percent! The higher tower is suddenly much worse than the low one. So the shortcut is no detail. It is what makes high towers possible in the first
             place.""", dict(type="grid", rows=[["53%", "50%"], ["91%", "18%"]], row_labels=["2 bricks", "8 bricks"], col_labels=["complete", "without shortcuts"], cell_w=140, marks={"1,0": "ok", "1,1": "bad"}), "high towers need shortcuts"),
        step("How large is a brick", "How large is a brick?",
             """Our brick has twenty-eight thousand weights. A small language model uses the very same plan, only wider, and has twelve of them on top of each other. That makes eighty-five million weights. A large one, with thirty-two very wide bricks, has more than six billion. But there is nothing new in it! The same four parts, only larger and more often. If you double the width, the weights become four times as many. That is why these models get so expensive so quickly. The plan itself fits on one
             page.""", dict(type="grid", rows=[["1", "28 thousand"], ["12", "85 million"], ["32", "6.4 billion"]], row_labels=["this one", "a small model", "a large model"], col_labels=["bricks", "weights"], cell_w=130, marks={"0,1": "ok", "1,1": "hi", "2,1": "bad"}), "the same plan, only larger"),
        step("Take something out", "What to remember",
             """To sum up. If you want to know what a part is good for, take it out. Without looking, a word does not know what is around it. Without thinking, there is no room for what has been learned. Without the shortcuts, a high tower learns almost nothing. Only together do they make a good brick. And large models have the same plan as our small one, only wider and higher. Now we have what we need. With these bricks, we first build a model that fills in missing
             words.""", flow(("looking finds", "hi"), ("thinking knows", "ok"), ("shortcuts carry", "cold"), box_w=145), "each part has its own task"),
    ]
