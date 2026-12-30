"""The story of nine little language models."""

from course import bars, flow, step

TITLE = "Scaling Laws for Language Models"
SUBTITLE = "Nine small models read a real text. With their surprise, you can predict how a longer training will end."
ABOUT = """
In a toy world, the errors followed a rule. Does this also hold for real language models with a real text?

Nine small models read the manual of Python, letter by letter. Then we try to predict the best of them from the others, before we look.
"""
WORDS = [("scaling law", "a rule for how the surprise falls with size and reading"), ("irreducible loss", "the floor: what nobody can guess"), ("compute", "the work: weights times letters read"), ("Chinchilla rule", "about twenty pieces of text for each weight"), ("data wall", "at some point, there is no more good text")]
CODE = ["letters", "Model", "weights", "train", "rule"]
CASES = [("Time, w weights, n letters read", "O(w · n)", "O(w · n)", "O(w · n)"), ("Space", "O(w)", "O(w)", "O(w)"), ("Prediction", "within a few hundredths", "good for the next step", "useless, if the text runs out")]
BIGGER = "Research groups train dozens of models with up to several billion weights for such a rule. Here, nine small ones are enough, in half a minute."
MISTAKES = [("Forgetting the floor", "Text always contains surprises. Nobody can bring the surprise down to zero."), ("Reading the same text ten times and counting it ten times", "Repeated text is worth less and less"), ("Confusing the surprise with usefulness", "A little less surprise can mean a great leap, or nothing at all")]
USE = ["For planning a training, and for noticing early if something is wrong"]
AVOID = ["As a promise about what a model will be able to do"]
EXERCISES = [("A model has 1 million weights. How much text does the rule of thumb recommend?", "20 million pieces."), ("The rule says: 1.0 + 87 / letters^0.39. What remains if one reads for ever?", "1.0, the floor."), ("8,113 weights read 614,400 letters. How much work is that?", "About 5 billion.")]
SOURCES = ["Kaplan and others, *Scaling Laws for Neural Language Models*, 2020; Hoffmann and others, *Training Compute-Optimal Large Language Models*, 2022. The text is the language reference of Python."]
HERO = 1


def steps():
    return [
        step("The same text for everybody", "The same text for everybody",
             """Now it gets serious. There is no more toy world, but a real text, the manual of Python, with almost half a million letters. The models are very simple. They look at the last sixteen letters, and guess the next one. We want to know what helps them more: more weights, or more reading. For a fair comparison, everybody gets the same text and the same exam. The exam is a part of the book that none of them has ever seen. And we measure the surprise, because the smaller it is, the better they can
             guess.""", flow(("16 letters", "cold"), ("guess the next one", "hi"), ("how surprised?", "ok"), box_w=160), "the same text, and the same exam"),
        step("Sizes and reading", "Nine models",
             """We train nine models: three sizes, and each of them reads a little, a medium amount, or a lot. The smallest one that reads little has a surprise of two point nine. The largest one that reads a lot has one point five. And in between, everything is beautifully in order. In each row, more reading helps. In each column, more weights help. There is not a single exception. This order is what is so astonishing about language models. Usually, more is not simply better in the world. Here, it is so, and very
             regularly.""", dict(type="grid", rows=[["2.92", "2.45", "2.13"], ["2.67", "2.13", "1.77"], ["2.44", "1.84", "1.52"]], row_labels=["small", "medium", "large"], col_labels=["reads little", "more", "a lot"], cell_w=105, marks={"0,0": "bad", "2,2": "ok"}), "more helps, in both directions"),
        step("A rule for reading", "Look into the future",
             """Can we predict the best one? We pretend that we have only seen the first two trainings of the largest model. From these, we make a rule. There is one part that never goes away, because no text can be guessed completely. The rest shrinks by the same share with each doubling. For the long training, the rule says one point four nine. Then we look: it is one point five two. That is very close! Large companies do exactly this. They know roughly how good a model will be before they have paid for
             it.""", bars([("the rule says", 1.49, "hi", "1.49"), ("it really is", 1.52, "ok", "1.52")], w=290, title="surprise after a lot of reading"), "known before it was paid for"),
        step("The same amount of work", "The same amount of work",
             """Now the question about the money. Three models with about the same amount of work: small and well-read, medium, or large and hardly read. The large one is clearly the worst, although it even had a little more to spend. The small and the medium one are equally good. So a large model that has read little is a bad purchase. With such a small budget, it is not worth it. If the budget were ten times larger, the medium one would probably be too small. The best size always depends on what you can
             afford.""", bars([("small, reads a lot", 2.13, "ok", "2.13"), ("medium", 2.13, "ok", "2.13"), ("large, reads little", 2.44, "bad", "2.44")], w=270, title="surprise with the same work"), "large and hardly read is a bad purchase"),
        step("What people do with it", "A rule of thumb",
             """From very many such measurements, a rule of thumb has come about: for each weight, about twenty pieces of text. Our largest model would then need three million pieces. The book does not even have that many. For a model with one billion weights, it would be twenty billion. And for a large one, over a thousand billion. Slowly, that becomes a problem, because there is not an endless amount of good text in the world. So today, many people read more than the rule says, with smaller models. They cost less later, when millions of people use
             them.""", dict(type="grid", rows=[["162 thousand", "3 million"], ["1 billion", "20 billion"], ["70 billion", "1,400 billion"]], row_labels=["this one", "a small one", "a large one"], col_labels=["weights", "pieces of text"], cell_w=130, marks={"0,1": "ok", "1,1": "hi", "2,1": "bad"}), "about twenty pieces for each weight"),
        step("Sizes and reading", "What to remember",
             """To sum up. Real language models, too, get better in a very regular way, with more weights and with more reading. From small trainings, you can predict how a large one will end. Something always remains, because text is never completely predictable. With the same amount of work, a large model with little reading is the worst choice. And as a rule of thumb, each weight needs about twenty pieces. But there is one more way to make a model larger, without making each answer more expensive. You only have to ask the right
             ones.""", flow(("small models", "cold"), ("a rule", "hi"), ("a good plan", "ok"), box_w=145), "first measure, then spend the money"),
    ]
