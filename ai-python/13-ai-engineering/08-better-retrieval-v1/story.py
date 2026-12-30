"""The story of two shop assistants and their boss."""

from course import bars, flow, step

TITLE = "Better Retrieval"
SUBTITLE = "One shop assistant knows every article number, and the other one understands what you need. And in the back, there is a boss who looks very closely."
ABOUT = """
A search for words and a search by meaning have opposite weaknesses. Together, they are better than each of them alone. And if somebody takes a second look at the first few results, even a wish such as without a hood is fulfilled.

Here, you build all three by hand, in a small shop for hikers, and measure each step.
"""
WORDS = [("hybrid search", "searching for words and by meaning at the same time"), ("reciprocal rank fusion", "joining lists by their ranks, not by their points"), ("reranking", "taking a second, closer look at the best results"), ("candidate", "an article that made it into the shortlist"), ("recall and precision", "first miss nothing, and then sort out carefully")]
CODE = ["shelf", "questions", "ByWords", "ByMeaning", "ranking", "together", "second_look", "first_right"]
CASES = [("Time to search n articles", "O(n)", "O(n)", "O(n · log n), with sorting"), ("Time for the second look at k candidates", "O(k)", "O(k)", "O(k), but each one is expensive"), ("Space", "O(n)", "O(n)", "O(n)")]
NOTE = "The second look here follows rules that are written by hand, and it knows all the extras of the articles. The next version uses a network for this."
MISTAKES = [("Adding up the points of two searches", "One gives points up to one, and the other one up to twenty. Take the ranks."), ("Having the whole shop looked at closely", "The second look is slow. Only give it a shortlist."), ("A shortlist that is too short", "What is not on it cannot be rescued by the best second look")]
USE = ["Almost every serious search: shops, help desks, company documents"]
AVOID = ["If there are only a few dozen texts: then have a close look at all of them at once"]
EXERCISES = [("An article is at the top of one list, and missing from the other one. Another one is in the middle of both. Who wins?", "Usually the first one, because being at the very top counts a lot."), ("Why does the second look not find everything with one candidate?", "It can only change the order. With one candidate, there is nothing to change."), ("Which search do you need for the order number 40718?", "The search for words. A number has no meaning.")]
SOURCES = ["Cormack and others, *Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods*, 2009; Nogueira and Cho, *Passage Re-ranking with BERT*, 2019."]
HERO = 3


def steps():
    return [
        step("Three customers", "Three customers",
             """In a shop for hikers, there are seventy-two articles, and three customers come in. The first one puts a slip of paper on the counter, with an article number on it. They want this one, and nothing else. The second one says: I need something for the cellar and for a cave. They do not know what it is called, but you guess that they mean a lamp. And the third one wants something for the cellar, with a strap, but without a battery. Three people, and three quite different questions. Can one single search serve all of
             them?""", dict(type="grid", rows=[["the number"], ["for cellar and cave"], ["with strap, no battery"]], row_labels=["knows it exactly", "knows the purpose", "has a wish"], cell_w=190, marks={"0,0": "cold", "1,0": "hi", "2,0": "new"}), "three people, three kinds of questions"),
        step("Two shop assistants", "Two shop assistants",
             """We have two shop assistants. The first one searches for words. Give them a number, and they bring you the right article, every single time. But if you say cellar and cave, they shrug their shoulders. These words are not on any label. The second one searches by meaning. With cellar and cave, they bring a lamp, always. But with the number, they are right in only five percent of the cases. A number means nothing to them. One of them is perfect where the other one fails. You surely know two people like
             that.""", dict(type="grid", rows=[["100%", "0%"], ["5%", "100%"]], row_labels=["by words", "by meaning"], col_labels=["the number", "the purpose"], cell_w=120, marks={"0,0": "ok", "0,1": "bad", "1,0": "bad", "1,1": "ok"}), "each is perfect where the other one fails"),
        step("They work together", "They work together",
             """So let them work together. Both search, and each one gives us a list. But how do we join the two lists? They give points, but they count differently, like marks from two countries. So we ignore the points, and only look at the rank. Whoever is at the very top of a list gets a lot, and further down, there is less and less. Then we add it up. With this, both the first and the second customer always get the right article. Only the third one is unlucky. With a strap and without a battery, only twenty percent are
             right.""", bars([("the number", 100, "ok", "100%"), ("the purpose", 100, "ok", "100%"), ("with a wish", 20, "bad", "20%")], w=280, top=100, title="the first article is right"), "only the rank counts, not the points"),
        step("A second look", "The boss takes a second look",
             """What went wrong with the third customer? They got a torch with a battery and a strap. But they had said, without a battery! Both assistants only notice that the battery was mentioned. So we call the boss. The boss takes the question in one hand, and an article in the other, and reads both side by side. A strap, yes. A battery, no, the customer did not want one. The article is put back. Then comes a lamp with a hook and a strap, and that fits. With the boss, all the customers with a wish are served correctly, one hundred
             percent.""", flow(("torch, battery, strap", "bad"), ("the boss reads both", "hi"), ("lamp, hook, strap", "ok"), box_w=160), "question and article, side by side"),
        step("How many for the second look", "A shortlist for the boss",
             """Then why does the boss not do everything? Because they are slow. With seventy-two articles, it would be possible, but not with a million. So the two assistants quickly make a shortlist, and the boss only looks at that. How long should the list be? If only one article is on it, there is nothing to choose from, and twenty percent of the wishes are fulfilled. With five, it is already eighty-five. With twenty, all of them. Looking at the whole shop does not make it any better. But be careful. What is not on the shortlist, the boss will never
             see.""", bars([("1 candidate", 20, "bad", "20%"), ("5 candidates", 85, "hi", "85%"), ("20 candidates", 100, "ok", "100%"), ("the whole shop", 100, "cold", "100%")], w=270, top=100, title="wishes fulfilled"), "quickly choose a few, then look closely"),
        step("They work together", "What to remember",
             """To sum up. A search for words knows names and numbers, and a search by meaning understands the purpose. Let both of them search, and join their lists by rank. Then, somebody who is slow but careful takes a second look at the best ones. So first, make sure that nothing is missed, and after that, sort out carefully. Nearly all good searches are built like that. Our boss still follows rules that we have written by hand. In the next version, a network takes this place, and learns by itself what fits
             together.""", flow(("words + meaning", "cold"), ("join by rank", "hi"), ("a shortlist", "hi"), ("a second look", "ok"), box_w=130), "first quick, and then careful"),
    ]
