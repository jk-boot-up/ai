"""The story of a short cut."""

from course import bars, flow, step

TITLE = "Direct Preference Training with PyTorch"
SUBTITLE = "The same small model, and the same people, but no judge. Is the short cut just as good?"
ABOUT = """
In the project about preferences, a small model learned to answer sums politely, with the help of a judge. That took many rounds of answering and marking.

Now the same model learns directly from the pairs. It never has to write a single answer while it learns. You see how little is needed for it, and what the leash does.
"""
WORDS = [("DPO", "direct preference optimisation"), ("chosen and rejected", "the liked answer and the other one"), ("frozen reference", "the old model, which no longer changes"), ("off-policy", "learning from answers that were written earlier"), ("beta", "the strength of the leash")]
CODE = ["ask_people", "chances", "whole", "direct", "look"]
CASES = [("Time for each step, b pairs of length n, w weights", "O(b · n · w)", "O(b · n · w)", "O(b · n · w)"), ("Space", "O(w)", "O(2 · w): the old model stays, too", "O(2 · w)"), ("People's joy", "like with a judge, or better", "clearly higher", "hardly higher, with only a few pairs")]
SIZE = "model"
BIGGER = "With a small add-on in place of all weights, a model with 7 billion weights can be trained in this way on one graphics chip with 24 GB."
MISTAKES = [("Looking only at the loss", "It also falls if both answers become less likely, and only the bad one faster"), ("Old pairs from a completely different model", "Learning is best from answers that the model itself would give"), ("The wrong places are counted", "Only the words of the answer count, and not the question")]
USE = ["As the usual next step after the lessons with questions and answers"]
AVOID = ["If right and wrong can be checked: then a reward for right answers is better"]
EXERCISES = [("Why is the loss 0.69 at the very beginning?", "The new model is still the same as the old one, so nobody has a lead: ln(2)."), ("How many models have to be in memory?", "Two: the one that learns, and the old one."), ("300 pairs bring 76% right answers, and 2,002 bring 85%. Is it worth collecting more?", "Yes, but each further pair brings less.")]
SOURCES = ["Rafailov and others, *Direct Preference Optimization: Your Language Model is Secretly a Reward Model*, 2023."]
HERO = 1


def steps():
    return [
        step("Pairs of answers", "The same people, the same pairs",
             """You remember the small model that answers sums, sometimes politely, sometimes with an um, and often wrongly. People have compared its answers. Hello, it is four, thanks: they like that. Um, it is two: not so much. We have about two thousand such pairs. Last time, a judge learned from them, and then the model practised for the judge. That was like a driving lesson with a teacher beside you. This time, we give the pairs straight to the model. It only looks at old answers, and never has to give one while it is
             learning.""", dict(type="grid", rows=[["hello, it is 4, thanks", "um, it is 2"]], row_labels=["0 + 4"], col_labels=["liked", "not so much"], cell_w=165, marks={"0,0": "ok", "0,1": "bad"}), "straight to the model, with no judge"),
        step("Without a judge", "How good is the short cut?",
             """After one hundred and twenty short steps, we compare. Before, people's joy was at one point two. Now it is two point nine. With the judge, it had been two point six. And the right answers? They have gone up from sixty to eighty-five percent. With the judge, it was seventy-one. So the short cut is not only shorter here, it is even better. Why? The judge had made mistakes of its own, and the model had learned these as well. If you leave out a stop on the way, nothing can get lost
             there.""", dict(type="grid", rows=[["1.20", "60%"], ["2.64", "71%"], ["2.91", "85%"]], row_labels=["before", "with a judge", "directly"], col_labels=["people's joy", "right"], cell_w=130, marks={"0,0": "bad", "0,1": "bad", "1,0": "hi", "1,1": "hi", "2,0": "ok", "2,1": "ok"}), "shorter, and even better here"),
        step("What has become likelier", "What has become likelier?",
             """Let us look inside. How likely are certain answers to three plus four? The polite and correct one had about four percent before, and now it has sixty-three. The short one, it is seven, has fallen from twelve percent to almost nothing. That one was right, too, but people liked the polite one better. The answers with um have disappeared, and so have the wrong ones. So the chances have simply been shared out anew. The model has not learned anything new about sums. It has learned which of its many answers we want to
             hear.""", bars([("hello, it is 7, thanks", 62.8, "ok", "4% to 63%"), ("it is 7", .6, "hi", "12% to 1%"), ("um, it is 7", 0, "bad", "4% to 0%")], w=230, top=100, title="chance afterwards"), "the chances are shared out anew"),
        step("How many comparisons", "How many comparisons?",
             """How many pairs does it take? With only fifty, joy hardly rises, and fewer answers are right than before. There is too much chance in them. With three hundred, it is already very good: a joy of two point six, and seventy-six percent right. With all two thousand, a little more is added. So the first few hundred bring the most. For large models, people usually collect some ten thousand pairs. That is a lot of work, but far less than writing just as many good answers. After all, comparing takes only a few
             seconds.""", bars([("50 pairs", 1.38, "bad", "1.38"), ("300 pairs", 2.61, "ok", "2.61"), ("2,002 pairs", 2.91, "ok", "2.91")], w=290, title="people's joy"), "the first few hundred bring the most"),
        step("A loose and a tight leash", "A loose and a tight leash",
             """And the leash? If it is very loose, the model moves far away from its old self. Joy is good, but only sixty-nine percent of the answers are right. If it is very tight, it hardly moves at all. The answers are right, but joy only comes to two. In between lies the best place. It is a bit like walking a dog. If the leash is too long, it runs into the road. If it is too short, it never sees anything of the world. You have to try out where the right length
             is.""", dict(type="grid", rows=[["2.71", "69%"], ["2.91", "85%"], ["2.05", "83%"]], row_labels=["loose", "medium", "tight"], col_labels=["people's joy", "right"], cell_w=130, marks={"0,0": "ok", "0,1": "bad", "1,0": "ok", "1,1": "ok", "2,0": "bad", "2,1": "ok"}), "the best place lies in between"),
        step("Without a judge", "What to remember",
             """To sum up. For learning from comparisons, two models are enough: the one that learns, and a copy of the old one. The liked answers get a lead, and a leash keeps everything within limits. It is quick, simple, and with good pairs, at least as good as the long way with a judge. But one thing is missing. The model only learns to choose among answers that it already knows. It does not discover anything new. For questions with a clear result, there is a way for that, and it leads to models that
             think.""", flow(("pairs", "cold"), ("a lead for the liked one", "hi"), ("happy people", "ok"), box_w=165), "two models, many pairs, and a leash"),
    ]
