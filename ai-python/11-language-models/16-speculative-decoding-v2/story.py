"""The story of two transformers that share the work."""

from course import bars, flow, step

TITLE = "Speculative Decoding with PyTorch"
SUBTITLE = "A big writer and a helper eleven times smaller write sixty stories. The big one now has only a quarter of the work."
ABOUT = """
Two transformers have learned from the same stories. The small one is eleven times lighter, and makes many more mistakes when it writes alone.

As a helper, it is still worth its weight in gold. Together, they write stories that are just as good as those of the big one, with only a quarter of its calls. You also meet a helper who has no network at all.
"""
WORDS = [("draft model", "the small transformer that guesses"), ("greedy decoding", "always taking the likeliest word"), ("prompt lookup", "a helper that only copies from the text so far"), ("acceptance rate", "the share of guesses that count"), ("latency", "how long you wait for an answer")]
CODE = ["Writer", "Counter", "alone", "together", "copied"]
CASES = [("Calls of the master for n words, k ahead", "O(n / (k + 1))", "about n / 4", "O(n)"), ("Space", "O(big + small)", "O(big + small)", "O(big + small)"), ("Quality", "the same as alone", "the same as alone", "the same as alone")]
SIZE = "model"
BIGGER = "In practice, a helper with one billion weights is put beside a model with 70 billion, on the same graphics chips."
MISTAKES = [("Counting only the calls", "Measure the real time as well. If the helper is slow, fewer calls are of no use."), ("A helper with a different list of words", "Both have to cut the text into the same pieces"), ("Going on after the end", "If a guess is the end of the story, everything after it is worthless")]
USE = ["For quick answers from a large model on one's own computer"]
AVOID = ["If there is no room for a second model in memory"]
EXERCISES = [("1,936 words with 477 calls. How many words is that for each call?", "About 4.1."), ("Why can there be more than four words for one call, with four guesses?", "If all four are right, the master adds one more."), ("When does the helper that only copies shine?", "If the answer repeats much of the question, as when correcting a text.")]
SOURCES = ["Leviathan, Kalman and Matias, *Fast Inference from Transformers via Speculative Decoding*, 2023; Saxena, *Prompt Lookup Decoding*, 2023."]
HERO = 2


def steps():
    return [
        step("Two writers", "A big one and a small one",
             """In a workshop, there are two writers. Both have read the same three thousand stories. The master has one hundred and seven thousand weights, and the helper only ten thousand. That is eleven times fewer. If the helper wrote alone, he would mix things up again and again. The master almost never does that, but he takes much longer for each word. The question is, can we have the speed of the one, and the quality of the other? With tables of counted words, that worked. Now, two real transformers have to show whether it works for them as
             well.""", bars([("the master", 107200, "ok", "107,200"), ("the helper", 10032, "hi", "10,032")], w=270, title="weights"), "one is thorough, and the other one quick"),
        step("The master alone", "First, the master alone",
             """First, the master writes alone. Sixty stories, one thousand nine hundred and thirty words, and so also one thousand nine hundred and thirty calls. Each time, he goes through all of his weights. Ninety-three percent of the stories are without a mistake. That is our measure. Whatever we do now, the stories must not get any worse. But look at such a story. One day Max went to the park. In the park. After that, only he can follow. Half of these words are no surprise to anybody. It is for exactly these that the master is much too good, and much too
             slow.""", dict(type="grid", rows=[["1,930", "1,930", "93%"]], col_labels=["words", "calls", "good"], cell_w=110, marks={"0,0": "hi", "0,1": "bad", "0,2": "ok"}), "one call for each word"),
        step("Together", "Together",
             """Now with the helper. He writes four words ahead, the master looks at them once, and takes over what is right. Seventy-nine percent of all the guesses count. So the master is called only four hundred and seventy-seven times, for just as many words. That is over four words for each call! And the quality? Ninety-two percent of the stories are without a mistake. That is the same, apart from a little luck. So a quarter of the big calls is enough. And the helper hardly counts, because he is so
             light.""", dict(type="group", items=[bars([("alone", 1930, "bad", "1,930"), ("together", 477, "ok", "477")], w=140, title="calls of the master"), bars([("alone", 93, "ok", "93%"), ("together", 92, "ok", "92%")], w=140, top=100, title="good stories")]), "a quarter of the calls, and just as good"),
        step("Always the likeliest word", "Word for word the same",
             """Can we check it even more strictly? If the master always takes the likeliest word, there is no chance involved. Then there is only one possible story for each beginning. We write twenty stories in this way, once with the helper, and once without. If the helper changed anything at all, we would find it now. The result: twenty out of twenty are exactly the same, word for word. That is the beauty of this method. Most tricks for more speed cost a little quality. This one costs nothing at all. You only have to have some room for the helper in
             memory.""", flow(("alone", "cold"), ("20 of 20 the same", "ok"), ("together", "cold"), box_w=150), "not a single word is different"),
        step("A helper without a network", "A helper who only copies",
             """There is an even cheaper helper. He has no network at all. If the last word has already occurred, he guesses that it simply goes on as it did there. That costs nothing. In our stories, though, it is hardly any use. There is only a tiny bit more than one word for each call, because so little is repeated in them. But imagine that somebody asks: please correct this letter. Then most of the answer is the letter itself, and the copier is right nearly all the time. So it depends on the task which helper is the right
             one.""", dict(type="grid", rows=[["1.03", "4.1"]], col_labels=["who only copies", "a small network"], cell_w=150, marks={"0,0": "bad", "0,1": "ok"}, title="words for each call"), "good for letters, and useless for stories"),
        step("Together", "What to remember",
             """To sum up. A small transformer writes ahead, and a big one checks. Here, that saves three quarters of the big calls, and the stories stay just as good. With the likeliest words, they are even the same, word for word. It works so well because most words in a text are easy. The hard ones are left to the master. We have now made models smaller, faster and more polite. But how do we actually know whether one is better than another? For that, we need a fair exam, and it is harder than you
             think.""", flow(("easy words", "cold"), ("the helper", "hi"), ("hard ones: the master", "ok"), box_w=165), "most words are easy"),
    ]
