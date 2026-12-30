"""The story of a hasty helper and a thorough master."""

from course import bars, flow, step

TITLE = "Speculative Decoding"
SUBTITLE = "A quick helper writes ahead, and the master only checks. The text is exactly as good as if the master had written it alone."
ABOUT = """
A large model writes slowly, because it has to work through all its weights for each word. But many words are easy to guess. Does it need a master for those?

A small, quick helper guesses a few words ahead. The master checks all of them with one single look. If they are right, several words are finished at once. And with a clever rule, you can prove that nothing changes in the result.
"""
WORDS = [("speculative decoding", "guessing ahead, and checking afterwards"), ("draft model", "the quick helper"), ("target model", "the master, whose text we want"), ("acceptance rate", "how often a guess counts"), ("rejection sampling", "the rule by which a guess counts or not")]
CODE = ["Counted", "alone", "check", "together", "agreement"]
CASES = [("Calls of the master for n words, k ahead", "O(n / (k + 1))", "about n / 3", "O(n), with a bad helper"), ("Additional work of the helper", "O(n)", "O(n · k / accepted)", "O(n · k)"), ("Quality of the text", "the same", "the same", "the same")]
MISTAKES = [("Simply taking every guess that seems good enough", "Then the text becomes worse without anybody noticing. Keep to the rule."), ("Guessing too far ahead", "One wrong word makes everything after it worthless"), ("A helper that is almost as slow as the master", "Then nothing is gained")]
USE = ["If one person is waiting for an answer, and should get it quickly"]
AVOID = ["If the computer is already busy with many people: then the wrong guesses cost too much"]
EXERCISES = [("The helper gives a word 20%, and the master 10%. How often does the guess count?", "In half of the cases."), ("Four guesses, and all of them count. How many words are finished after this one look?", "Five: the master adds one more for free."), ("The helper is as good as the master. How often does a guess count?", "Always.")]
SOURCES = ["Leviathan, Kalman and Matias, *Fast Inference from Transformers via Speculative Decoding*, 2023; Chen and others, *Accelerating Large Language Model Decoding with Speculative Sampling*, 2023."]
HERO = 2


def steps():
    return [
        step("The master alone", "The master alone",
             """An old master writes letters. Every single word is carefully considered, and so it takes a long time. For forty words, he has to dip his pen forty times. But listen: once upon a. Everybody knows what comes next! Does it really take a master for that? It is the same with large language models. They work through all of their weights for each word, even if it is just a full stop. Our master is tiny. He has counted which word comes after which three others. But the problem is the same: one word, one
             call.""", dict(type="array", items=["the", "old", "man", "went", "to", "the", "sea"], marks={str(i): "bad" for i in range(7)}), "one call for every single word"),
        step("Who thinks what comes next", "The helper",
             """So he gets a helper. The helper is quick, but he is not so well educated. He only ever looks at the very last word. After, the old man, the master thinks: went, with forty-one percent, or had, with thirty-nine. The helper thinks: went, with fifteen, and had, with four. For was and gave, on the other hand, he gives too much. So they do not have the same opinion. But they have something in common, and this is what we can use. All shares taken together, they agree in thirty-nine
             percent.""", dict(type="grid", rows=[["41%", "15%"], ["39%", "4%"], ["2%", "9%"], ["1%", "4%"]], row_labels=["went", "had", "was", "gave"], col_labels=["master", "helper"], cell_w=110, marks={"0,0": "ok", "1,0": "ok", "0,1": "hi", "1,1": "bad", "2,1": "bad", "3,1": "bad"}), "not the same, but they have something in common"),
        step("Together", "Together",
             """This is how it goes. The helper quickly writes four words ahead. Then the master takes one look at all four. The trick is that a large model can check several words at the same time, and that takes hardly longer than one. The first word is right, the second one too, the third one is not. So he crosses it out, and puts in his own. That makes three words with one single call. For four hundred words, he now needs only one hundred and fifty calls, in place of four hundred. And the text is still
             his.""", dict(type="grid", rows=[["to", "the", "boat", "and"], ["to", "the", "sea", ""]], row_labels=["the helper", "the master"], cell_w=85, marks={"0,0": "hi", "0,1": "hi", "0,2": "hi", "0,3": "hi", "1,0": "ok", "1,1": "ok", "1,2": "new"}), "four guesses, and one look"),
        step("Is it still the same", "Is it really still his text?",
             """Really? Does the helper not leave his mark on it? That is what the rule is for. If the master finds a word at least as likely as the helper does, it counts. If the helper has overestimated it, it only counts sometimes, just often enough. And if it does not count, one is drawn from the words that the helper had neglected. We have tried that sixty thousand times. Went: forty-one point five percent with the master, and forty-one point six for both together. All the others match as well. So nobody could ever find out that a helper was at
             work.""", dict(type="grid", rows=[["41.5%", "41.6%"], ["38.8%", "38.7%"], ["2.1%", "2.1%"], ["1.1%", "0.9%"]], row_labels=["went", "had", "was", "gave"], col_labels=["master alone", "together"], cell_w=125, marks={f"{i},1": "ok" for i in range(4)}), "nobody could ever notice"),
        step("How far ahead", "How far ahead?",
             """How far should the helper run ahead? If he costs a tenth of the master, we can work it out. With one word ahead, sixty-eight percent of the work is left. With four words, it is only forty-nine. But with sixteen, it is seventy again! Why? If the third word is already wrong, the other thirteen were in vain. It is like somebody who runs ahead at a crossroads without asking. If it was the wrong way, they have to come all the way back. So a few words are best, and how many depends on how good the helper
             is.""", bars([("1 ahead", 68, "hi", "68%"), ("2", 57, "hi", "57%"), ("4", 49, "ok", "49%"), ("8", 53, "ok", "53%"), ("16", 70, "bad", "70%")], w=280, top=100, title="work that is left"), "a few words ahead, but not too many"),
        step("A bad helper", "What to remember",
             """To sum up. A quick helper guesses some words ahead, and the master checks them all with one look. Whatever he agrees with stays. A strict rule ensures that the text is exactly as if he had written it alone. How much it saves depends on how alike the two of them think. Even a very bad helper, who only knows which words are frequent, halves the calls here. But that is a tiny world with short words. What does it look like with two real transformers that write whole
             stories?""", flow(("the helper guesses", "cold"), ("the master checks", "hi"), ("several words at once", "ok"), box_w=160), "guess quickly, and check once"),
    ]
