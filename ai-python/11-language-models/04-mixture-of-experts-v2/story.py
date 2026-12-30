"""The story of thirty-two secret codes."""

from course import bars, flow, step

TITLE = "Mixture of Experts with PyTorch"
SUBTITLE = "Inside the transformer, the thinking part is divided among eight. For each letter, only two of them get up."
ABOUT = """
In a transformer, the thinking part has most of the weights. So this is where it pays to divide the work.

Here, letters are to be translated with thirty-two secret codes. Eight small thinkers do this just as well as one large one, but with only a third of the work.
"""
WORDS = [("sparse transformer", "a transformer in which only a part of the weights work"), ("expert", "one of several small thinking parts"), ("active parameters", "the weights that work for one word"), ("auxiliary loss", "an extra cost, here for being unfair"), ("cipher", "a secret code: every letter stands for another one")]
CODE = ["notes", "Experts", "Model", "learn", "right", "used"]
CASES = [("Time for n words, k experts of size w asked", "O(n · k · w)", "O(n · k · w)", "O(n · k · w)"), ("Space, e experts", "O(e · w)", "O(e · w)", "O(e · w)"), ("Quality for the same work", "clearly better than one small", "like one large", "worse, if the doorman is unfair")]
BIGGER = "Open models of this kind have up to a thousand billion weights, and need several graphics chips with 80 GB each. Small ones with a few billion weights run on a good laptop."
MISTAKES = [("Believing that each expert has a clear subject", "In language models, they are usually divided in a way that people cannot name"), ("Sending words one by one", "Collect all the words for an expert first, and let it do them in one go"), ("Comparing only the total number of weights", "For the speed, only those that work count")]
USE = ["Large models for many users"]
AVOID = ["Little memory, or small models"]
EXERCISES = [("A model has 671 billion weights, and 37 billion work. What share is that?", "5.5%."), ("Why does it need the whole memory in spite of that?", "For the next word, other experts may be needed."), ("How many of the experts work for a row of 13 letters?", "Up to all eight: two for each letter, but often different ones.")]
SOURCES = ["Fedus, Zoph and Shazeer, *Switch Transformers*, 2022; Jiang and others, *Mixtral of Experts*, 2024."]
HERO = 1


def steps():
    return [
        step("Many secret codes", "Thirty-two secret codes",
             """Remember the secret writing from your childhood: every letter stands for another one. Here, there are thirty-two such codes. At the beginning of each row, there is a sign that says which code is used. After that, every letter has to be translated. So the network has to look back at the sign first. That is the job of the looking part. And then it has to know what this letter means in this code. That is the job of the thinking part. In total, it has to remember six hundred and forty little facts. Where does it put them
             all?""", flow(("which code?", "cold"), ("which letter?", "hi"), ("what does it mean?", "ok"), box_w=160), "many small facts to remember"),
        step("One thinker or many", "One thinker or many",
             """First, a single small thinker with about four hundred and fifty weights. It is right in eighty-nine percent of the cases. It is simply full. Then we give it seven times as many weights. Now it is ninety-eight percent. But all of these weights have to work for every letter. And now eight small ones, of which only two are asked. They are right in ninety-eight percent, too. So they are just as good as the large one. But for each letter, only eleven hundred weights had to work, in place of more than three
             thousand.""", dict(type="grid", rows=[["454", "89%"], ["3,184", "98%"], ["1,100", "98%"]], row_labels=["one small", "one large", "eight, two asked"], col_labels=["weights at work", "right"], cell_w=130, marks={"0,1": "bad", "1,0": "bad", "1,1": "ok", "2,0": "ok", "2,1": "ok"}), "as good as the large one, with a third of the work"),
        step("Who is asked", "Who is asked?",
             """We look at who is working. The work is spread quite evenly. The busiest expert does sixteen percent, and the laziest ten. And who is responsible for which code? In the house with the eight topics, there were clear specialists. Here, it is more mixed. The first code goes mostly to expert C, but only with twenty-five percent, and the rest to many others. So they have divided the work in their own way, not by codes, but by some mixture that we do not understand. In large models, it is the same. You will hardly ever find an expert for poems
             there.""", bars([("expert C", 25, "ok", "25%"), ("expert A", 15, "hi", "15%"), ("expert E", 13, "hi", "13%"), ("the others", 47, "dim", "47%")], w=290, top=100, title="who works on the first code"), "divided, but not as we would have done it"),
        step("Without a fair doorman", "Is fairness necessary?",
             """And what if nobody watches the doorman? Then the busiest expert does nineteen percent of the work, and the laziest only six. So he is less fair, but nothing bad happens here. The result is even just as good. We have to be honest about that. With a small task like this, the problem hardly shows. In large models, it is different. There, the experts are on different chips. If one is overrun and the others are waiting, everybody has to wait. So fairness is above all a question of speed
             there.""", dict(type="grid", rows=[["6%", "19%"], ["10%", "16%"]], row_labels=["not watched", "fair"], col_labels=["the laziest", "the busiest"], cell_w=125, marks={"0,0": "bad", "0,1": "bad", "1,0": "ok", "1,1": "ok"}), "not a big problem here, but in large models"),
        step("In a large model", "In a large model",
             """How large does it get? A well-known open model has six hundred and seventy-one billion weights. That is gigantic. But for each word, only thirty-seven billion of them work, a good five percent. The rest are waiting for their turn. So it knows as much as a giant, but it answers as quickly as a much smaller one. It would never fit into your computer, though. All the experts have to be ready, and that takes several hundred gigabytes. It is like a hospital. You only see two doctors, but the building has to be large enough for all of
             them.""", bars([("weights in all", 671, "bad", "671 billion"), ("at work for a word", 37, "ok", "37 billion")], w=250, title="a well-known open model"), "it knows a lot, but only a few are working"),
        step("One thinker or many", "What to remember",
             """To sum up. In a transformer, the thinking part can be divided among several experts, and for each word, only a few of them get up. With the same quality, only a third of the weights had to work here. In large models, it is even less. How they divide the work is their own secret, and rarely what we would expect. It does not save any memory, because everybody has to be ready. So we can have much knowledge at a low price. What is still expensive is a long text, because everybody looks at everybody there. That is what comes
             next.""", flow(("a word", "cold"), ("the doorman", "hi"), ("two get up", "ok"), box_w=140), "much knowledge, and little work"),
    ]
