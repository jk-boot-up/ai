"""The story of a reader who has only ever seen short texts."""

from course import bars, flow, step

TITLE = "Long Texts with PyTorch"
SUBTITLE = "In practice, it was always right. But then the texts got longer. What helps: squeezing, or practising?"
ABOUT = """
A model has practised with texts of thirty-two words. There, it is perfect. What happens if it gets five hundred?

You see how it fails, how a simple trick with the places saves most of it, and what a little practice with long texts brings.
"""
WORDS = [("context length", "how long a text may be"), ("rotary positions", "places as turns of a clock hand"), ("position interpolation", "squeezing the places, so that they look familiar"), ("extrapolation", "going beyond what was practised"), ("fine-tuning", "practising a little more, with a finished model")]
CODE = ["register", "turn", "Reader", "learn", "right"]
CASES = [("Time, n words", "O(n²)", "O(n²)", "O(n²)"), ("Time with a window of w", "O(n · w)", "O(n · w)", "O(n · w)"), ("Right answers", "as long as in practice: all", "a few times longer: many", "far longer: hardly better than guessing")]
MISTAKES = [("Believing what stands on the package", "A model may accept a hundred thousand words, and still only read the first few well"), ("Testing only with short texts", "The mistakes come with the length"), ("Practising only with long texts", "That is expensive, and the short ones suffer. Mix them.")]
SIZE = "model"
BIGGER = "Large models with windows of a million pieces are trained on hundreds of graphics chips, over which even one single text is divided."
USE = ["If a finished model is to read longer texts than before"]
AVOID = ["If the texts can be split up without harm"]
EXERCISES = [("A model has practised with 32 words, and the text has 128. By how much do you squeeze?", "By four: place 100 becomes place 25."), ("There are 20 things. How often is pure guessing right?", "5% of the time."), ("Why does a window of 64 do so badly with 256 words?", "Most of the facts are too far away from the question.")]
SOURCES = ["Su and others, *RoFormer*, 2021; Chen and others, *Extending Context Window of Large Language Models via Positional Interpolation*, 2023."]
HERO = 2


def steps():
    return [
        step("Find it again", "Find it again",
             """Somebody reads you a list. Mia has the key, Tom has the ladder, Lea has the lamp, and in between there is a lot of small talk. At the end, you are asked: what did Tom have? This is exactly what our model has to do. In each text, there are six facts, each with a name and a thing right after it, and the rest is filling. It sounds easy. But the model has to find the name again, and then go one word further. This looking up is what language models do all day long, when they work with your
             documents.""", flow(("a name", "cold"), ("find it in the text", "hi"), ("take the word after it", "ok"), box_w=175), "find the name, and go one word further"),
        step("Longer and longer", "Longer and longer",
             """The model practises with texts of thirty-two words, until it is always right. Now we make the texts longer. The task stays exactly the same, there is just more small talk in between. With sixty-four words, it is still right in ninety-two percent. With one hundred and twenty-eight, sixty-nine. And with five hundred and twelve, only every fourth answer is right. Why? It has never seen such places before. It is like a runner who has only ever trained for the hundred metres, and is suddenly put into a marathon. The legs are the same, but the distance is
             new.""", bars([("32 words", 100, "ok", "100%"), ("64", 92, "ok", "92%"), ("128", 69, "hi", "69%"), ("256", 48, "bad", "48%"), ("512", 25, "bad", "25%")], w=290, top=100, title="right answers"), "it has never been so far out"),
        step("Squeeze the places", "Squeeze the places",
             """Now comes a trick that costs nothing. The model knows places only up to thirty-two. So we simply squeeze the long text. In a text that is four times as long, place one hundred becomes place twenty-five. Now everything lies in a region that it knows, only closer together. It is like a map with a different scale. And see what happens! With one hundred and twenty-eight words, it rises from sixty-nine to eighty-nine percent. With five hundred and twelve, from twenty-five to seventy. And we have not trained a single step for
             it.""", dict(type="grid", rows=[["69%", "89%"], ["25%", "70%"]], row_labels=["128 words", "512 words"], col_labels=["as it is", "squeezed"], cell_w=120, marks={"0,0": "bad", "1,0": "bad", "0,1": "ok", "1,1": "ok"}), "a map with a different scale"),
        step("Practise a little with long texts", "Practise a little more",
             """The other way is practice. We take the finished model, and let it practise for just sixty more steps, with short and with long texts. After that, it is right in ninety-three percent with one hundred and twenty-eight words, and in eighty-one with two hundred and fifty-six. Even with five hundred and twelve, which it has never practised, it more than doubles. And it has not forgotten the short ones. So you do not have to start from the beginning. In real life, both are combined: first squeeze the places, and then practise a
             little.""", dict(type="grid", rows=[["100%", "100%"], ["69%", "93%"], ["48%", "81%"], ["25%", "57%"]], row_labels=["32 words", "128", "256", "512"], col_labels=["before", "after"], cell_w=110, marks={"1,0": "bad", "2,0": "bad", "3,0": "bad", "0,1": "ok", "1,1": "ok", "2,1": "ok", "3,1": "hi"}), "sixty more steps are enough"),
        step("Only look at the neighbours", "Only look at the neighbours",
             """And what about saving work? We let everybody look only at the last sixty-four words. That would be four times less work for a text of two hundred and fifty-six. But the right answers fall from eighty-one percent to twenty-eight. No wonder: most of the facts stand further in front than that. For this task, small windows are simply wrong. For others, where only the neighbourhood counts, they are excellent. So the question is never, which method is the best. The question is, what does my task need? And you only find that out by
             measuring.""", bars([("sees everything", 81, "ok", "81%"), ("sees 64 words", 28, "bad", "28%")], w=290, top=100, title="right answers with 256 words"), "it depends on the task"),
        step("Longer and longer", "What to remember",
             """To sum up. A model is good at the lengths with which it has practised. Beyond that, it gets worse and worse, without telling you. If you squeeze the places, much of it comes back, and for free. A little practice with long texts brings even more. And if you only look at the neighbours, you lose what is far away. So before you trust a model with a whole book, hide a few needles in it. But all of these readers leaf back all the time. Could one also read without ever looking
             back?""", flow(("squeeze", "cold"), ("practise", "hi"), ("test with needles", "ok"), box_w=150), "do not believe the package, test it"),
    ]
