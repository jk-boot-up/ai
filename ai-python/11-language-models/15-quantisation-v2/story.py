"""The story of a writer on a diet."""

from course import bars, flow, step

TITLE = "Quantisation with PyTorch"
SUBTITLE = "A small writer has to get by with less and less memory. With four bits, nobody notices. With two, it only stammers. Unless it practises."
ABOUT = """
A language model writes word after word. A small mistake at the beginning can spoil the whole story. Does it still survive the rounding?

You make a small transformer coarser and coarser, and read what it writes. And you see how a little practice helps, even with only three rungs for each weight.
"""
WORDS = [("group quantisation", "every 32 weights get a ladder of their own"), ("post-training quantisation", "rounding a finished model"), ("quantisation-aware training", "practising while the weights are already rounded"), ("straight-through estimator", "rounding on the way there, and pretending on the way back that nothing happened"), ("perplexity", "a measure of surprise")]
CODE = ["ladder", "Coarse", "shrink", "room", "surprise", "good", "Rounded", "practise"]
CASES = [("Memory, w weights, b bits, groups of g", "O(w · b)", "O(w · (b + 16 / g))", "O(w · b + 16 · w), if every weight had its own ladder"), ("Time for one word", "O(w), with less to fetch", "O(w)", "O(w)"), ("Quality with 4 bits", "nobody notices", "a tiny bit worse", "poor, with single very large weights")]
SIZE = "model"
BIGGER = "A model with 70 billion weights needs 35 GB even with 4 bits. A computer with 48 GB or more can run it, slowly."
MISTAKES = [("Rounding all tables", "The word tables and the small norms are better left exact: they take up little room"), ("Measuring only the surprise", "It hardly rises with 3 bits, but the stories already get worse. Read them, too."), ("Practising without passing the slopes on", "Rounding has no slope. You have to pretend.")]
USE = ["Almost always, when a finished language model is to run on a small computer"]
AVOID = ["Fewer than four bits, unless the model has practised for it"]
EXERCISES = [("A group has 32 weights with 4 bits, and a step with 16 bits. How many bits is that for each weight?", "4 + 16 / 32 = 4.5."), ("Which model with 4 bits still fits into a computer with 8 GB?", "One with about 8 billion weights: 4 GB."), ("Why are small groups more exact?", "A single large weight then only spoils its few neighbours.")]
SOURCES = ["Dettmers and others, *LLM.int8()*, 2022; Frantar and others, *GPTQ*, 2022; Bengio, Léonard and Courville, *Estimating or Propagating Gradients Through Stochastic Neurons*, 2013."]
HERO = 3


def steps():
    return [
        step("With all the decimal places", "A writer in full weight",
             """Our small writer has practised well. With all the decimal places, it takes up almost four hundred thousand bytes, and ninety-six percent of its stories are without a mistake. Now it is to move into a smaller flat. With digits, we have seen that rounding does no harm. But writing is something different. Every word builds on all the words before it. If it makes a mistake at the beginning, and confuses she with he, the whole story is spoiled. So is a language model more delicate? We round its weights, and then we simply read what it
             writes.""", flow(("a small mistake", "hi"), ("a wrong word", "bad"), ("a spoiled story", "bad"), box_w=155), "every word builds on those before it"),
        step("Fewer and fewer rungs", "Fewer and fewer rungs",
             """With eight bits, it takes up less than a third of the room, and writes just as well. With four bits, it is about a seventh, and ninety-five percent of the stories are good. That can hardly be told apart. With three bits, it begins: only eighty-four percent. And with two bits, it is over. Not one single story is right any more. The surprise has shot up to seven times what it was. So there is no gentle slope here. It is a cliff. That is why so many models are offered with four bits. It is the last safe place before the
             edge.""", bars([("32 bits", 96, "ok", "96%"), ("8 bits", 96, "ok", "96%"), ("4 bits", 95, "ok", "95%"), ("3 bits", 84, "hi", "84%"), ("2 bits", 0, "bad", "0%")], w=290, top=100, title="good stories"), "four bits, and then comes the cliff"),
        step("Large and small groups", "Small groups",
             """How do we get a little more out of it? By giving not only each row a ladder of its own, but each small group of weights. If one of them is very large, then it only spoils its few neighbours, and not the whole row. With three bits and groups of sixty-four, the surprise is zero point two zero two. With groups of thirty-two, it is a little less, and with groups of eight, a little less again. But every ladder has to be stored as well. If the groups are too small, you spend more on the ladders than you save on the weights. Thirty-two is a good
             middle.""", dict(type="grid", rows=[["0.202", "few ladders"], ["0.194", "more"], ["0.193", "very many"]], row_labels=["groups of 64", "groups of 32", "groups of 8"], col_labels=["surprise", "to store"], cell_w=130, marks={"0,0": "hi", "1,0": "ok", "1,1": "ok", "2,0": "ok", "2,1": "bad"}), "one giant only disturbs its neighbours"),
        step("Practise on the ladder", "Practise on the ladder",
             """With two bits, our writer was finished. Can it still be saved? Yes, if it may practise. Think of somebody who has to write with thick gloves on. At first, it is just a scribble. But after a while, the hand gets used to it. So we let the model practise for a short time, with its weights already rounded. On the way there, everything is rounded, and on the way back, we pretend that nothing has been. After one hundred and fifty steps, eighty-eight percent of its stories are good again, in place of zero. With only three different values for each
             weight!""", bars([("2 bits", 0, "bad", "0%"), ("2 bits, after practice", 88, "ok", "88%")], w=250, top=100, title="good stories"), "it gets used to the thick gloves"),
        step("What fits into 8 GB", "What fits into your computer?",
             """What does that mean for your computer? Let us say it has eight gigabytes, and the system needs some of that itself. A model with one billion weights always fits. One with eight billion needs sixteen gigabytes with sixteen bits, so it does not fit. With four bits, it takes up only four, and it runs. That is a really useful model! One with seventy billion stays outside, even with four bits. So the diet decides whether you can have a good language model at home at all, without the internet, and without paying anything to
             anybody.""", dict(type="grid", rows=[["2 GB", "0.5 GB"], ["16 GB", "4 GB"], ["140 GB", "35 GB"]], row_labels=["1 billion", "8 billion", "70 billion"], col_labels=["16 bits", "4 bits"], cell_w=120, marks={"0,0": "ok", "0,1": "ok", "1,0": "bad", "1,1": "ok", "2,0": "bad", "2,1": "bad"}), "thanks to the diet, it fits"),
        step("Fewer and fewer rungs", "What to remember",
             """To sum up. A language model also survives rounding. With four bits, you notice almost nothing. Below that comes a cliff. Small groups with their own ladders help, and with a little practice, even two bits are possible. That is why large models today can live on small computers. They become smaller, and also a bit faster, because there is less to fetch. But one thing stays slow. The model has to think anew for every single word. Could somebody not help it with
             that?""", flow(("a large model", "bad"), ("four bits", "hi"), ("a small computer", "ok"), box_w=150), "smaller, and hardly any worse"),
    ]
