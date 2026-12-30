"""The story of a waiter who learns from his guests."""

from course import bars, flow, step

TITLE = "Direct Preference Training"
SUBTITLE = "Why hire a judge, if the guests have already said what they like? A waiter learns from them directly."
ABOUT = """
In order to learn from comparisons, we first trained a judge, and then let the model practise for the judge. That works, but it is a long way round.

Direct preference optimisation leaves the judge out. What people liked becomes likelier, and what they did not like becomes less likely. Here, a waiter learns in this way how to talk to guests, with a table of next words that you can calculate by hand.
"""
WORDS = [("direct preference optimisation", "DPO: learning from comparisons without a judge"), ("reference model", "the old habits, with which everything is compared"), ("log-probability", "how likely a whole sentence is, as a sum over its words"), ("beta", "the leash: how strongly it holds on to the old habits"), ("bigram table", "which word follows which")]
CODE = ["habits", "chance", "say", "kindness", "guests", "loss", "learn", "variety"]
CASES = [("Time for each round, p pairs of n words, v different words", "O(p · n · v)", "O(p · n · v)", "O(p · n · v)"), ("Space", "O(v²)", "O(v²)", "O(v²)"), ("Kindness", "rises quickly", "rises", "rises, but he always says the same thing")]
MISTAKES = [("Forgetting the old habits", "Without a comparison with them, the language itself breaks"), ("Pairs that differ in too many things", "Then nobody knows what it was that people liked"), ("Learning for too long", "With only a few pairs, he learns these by heart")]
USE = ["If the comparisons are already there"]
AVOID = ["If the model is to find new ways: it only learns from answers that already exist"]
EXERCISES = [("At the beginning, neither of the two has gained anything. How large is the loss?", "ln(2) = 0.69."), ("The liked sentence has gained 2, and the other one has lost 1. How large is the lead, with a leash of 1?", "3."), ("What does the round learn from a pair with a very large lead?", "Almost nothing. That pair is already clear.")]
SOURCES = ["Rafailov and others, *Direct Preference Optimization: Your Language Model is Secretly a Reward Model*, 2023."]
HERO = 2


def steps():
    return [
        step("A waiter with habits", "A waiter with habits",
             """A new waiter comes to a restaurant. He has picked up his way of talking here and there. Hello, what would you like, please? That is lovely. But then he says, you want what, now? He does not notice the difference. In his head, there is only a table: which word usually comes after which one? He draws the next word from it, again and again, until the sentence is finished. That is a tiny language model. Its average kindness is below zero, so it does more harm than good. And the boss has no time to teach him any
             manners.""", dict(type="grid", rows=[["hello, what would you like, please"], ["what do you want now"]], cell_w=280, marks={"0,0": "ok", "1,0": "bad"}), "he does not notice the difference"),
        step("Which was nicer", "Which was nicer?",
             """But the guests have an opinion. The waiter says two things, and the guest only says which one was nicer. After sixty guests, we have sixty pairs. In the last project, we would now have trained a judge, who gives marks. After that, the waiter would have practised in front of the judge. But think about it for a moment. Everything that the judge could know is in these sixty pairs. So why take the long way round? The waiter can learn from the pairs
             directly.""", flow(("60 pairs", "cold"), ("no judge", "bad"), ("the waiter learns", "ok"), box_w=150), "why take the long way round?"),
        step("Learn directly from it", "Learn directly from it",
             """This is how it works. For each pair, we ask: how much more likely has the nice sentence become, compared with his old habits? And how much has the other one? The nice one is to have a lead. If it does not have one yet, we change the table a little: the words of the nice sentence get more, and those of the rude one get less. If the lead is already large, we leave it alone. After sixty rounds, the friendly question has risen from one and a half to thirteen percent. And the rude one has practically
             disappeared.""", dict(type="group", items=[bars([("before", 1.5, "hi", "1.5%"), ("after", 13.3, "ok", "13.3%")], w=140, title="hello, what would you like"), bars([("before", 1.6, "bad", "1.6%"), ("after", 0, "ok", "0.0%")], w=140, top=13.3, title="what do you want now")]), "the nice one is to get a lead"),
        step("How he talks now", "How does he talk now?",
             """We listen to him again. Hello, what do you like? Hello, you like, please? The grammar still limps a little, because his table only ever looks one word back. But he says hello, he says please, and the rude words have almost gone. His kindness has risen from below zero to more than two. And here is the best thing. He has never heard most of these sentences from a guest. He has understood which words are nice, and uses them in new sentences. Without any rule, without any judge, only from sixty small
             comparisons.""", dict(type="grid", rows=[["-0.4", "2.2"]], col_labels=["before", "after"], cell_w=140, marks={"0,0": "bad", "0,1": "ok"}, title="average kindness"), "he uses nice words in new sentences"),
        step("The leash", "The leash",
             """There is one number that decides how far he may go. We call it the leash. If it is very loose, he moves far away from his old habits. He is very kind, but he has only sixty-one different sentences left. If it is very tight, he stays closer to what he was. Then he has a hundred and eleven different ones, but he is a little less kind. Somewhere in between, it is best. You know people like that. If you want to please everybody, you end up saying the same three nice things all the
             time.""", dict(type="grid", rows=[["2.7", "61"], ["2.8", "86"], ["2.0", "111"]], row_labels=["loose", "medium", "tight"], col_labels=["kindness", "different sentences"], cell_w=145, marks={"0,0": "ok", "0,1": "bad", "1,0": "ok", "1,1": "hi", "2,0": "hi", "2,1": "ok"}), "kind, and still varied"),
        step("Learn directly from it", "What to remember",
             """To sum up. If you have comparisons, you do not need a separate judge. For each pair, the liked sentence gets a lead over the other one, always compared with the old habits. The clearer the lead already is, the less changes. A leash decides how far the model may move away from what it was. This is so simple that today, very many language models are trained in this way. Our waiter only had a small table, though. In the next project, the small transformer with the sums does the same, and we see whether it can beat the
             judge.""", flow(("two sentences", "cold"), ("which was nicer?", "hi"), ("it gets a lead", "ok"), box_w=155), "straight from the guests to the waiter"),
    ]
