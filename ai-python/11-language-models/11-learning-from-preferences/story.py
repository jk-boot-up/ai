"""The story of a judge who knows people's taste only from hearsay."""

from course import bars, flow, step

TITLE = "Learning from Preferences"
SUBTITLE = "Nobody can say exactly what a good answer is. But everybody can say which of two they like better. That is enough."
ABOUT = """
What makes an answer good? Friendly, correct, not too long: it is hard to write that down as a rule. But if you put two answers in front of somebody, they know at once which one they prefer.

From thousands of such comparisons, a judge learns the taste of people. And the model then practises until the judge is happy. That is how chat programs became pleasant. Here, it all happens on a small scale, including what can go wrong.
"""
WORDS = [("preference data", "pairs of answers, and which one people liked better"), ("reward model", "the judge: gives a mark to every answer"), ("RLHF", "learning by reward from human feedback"), ("KL penalty", "the leash: the model may not move too far away from how it spoke before"), ("reward hacking", "getting good marks without being good")]
CODE = ["chat", "joy", "ask_people", "score", "train_judge", "please", "look"]
CASES = [("Time for the judge, p pairs of length n, w weights", "O(p · n · w)", "the same", "the same"), ("Time for the model, a answers", "O(a · n · w)", "O(a · n · w)", "O(a · n · w)"), ("People's joy", "rises, and the answers stay right", "rises", "falls, while the marks still go up")]
SIZE = "model"
BIGGER = "For a chat model with several billion weights, the model, its old copy, the judge and a helper have to be in memory at once. That takes several graphics chips with 80 GB each."
MISTAKES = [("Practising without a leash", "The model finds gaps in the judge's taste, and uses them"), ("Trusting the mark", "Ask people again from time to time. The mark is only a guess at what they like."), ("Asking only a few people", "Then it becomes the taste of a few")]
USE = ["If you can recognise what is good, but cannot describe it"]
AVOID = ["If right and wrong can be checked by a simple rule: then reward that directly"]
EXERCISES = [("One answer has the mark 3, and the other one 1. Which one does the judge prefer, and how sure is it?", "The first one. The larger the difference, the surer."), ("Why do people only compare, and not give marks?", "Because one person's seven is another one's nine. Comparisons are more reliable."), ("What does the leash cost?", "A little joy, because the model may not do everything that would bring good marks.")]
SOURCES = ["Christiano and others, *Deep Reinforcement Learning from Human Preferences*, 2017; Ouyang and others, *Training Language Models to Follow Instructions with Human Feedback*, 2022."]
HERO = 3


def steps():
    return [
        step("It talks like everybody", "It talks like everybody",
             """How do you become a good host? Nobody gives you a book of rules. You watch the faces of your guests. A small model has a different problem. It has learned to answer little sums, by listening to all kinds of people. So it talks as people do. Sometimes it says hello, sometimes it says um, and sometimes the answer is simply wrong. Only six out of ten are right. It does not mean any harm. It imitates everything, the good and the bad. How can we show it what we like, without writing down a hundred
             rules?""", dict(type="grid", rows=[["hello, it is 9"], ["hello, it is 7"], ["um, well, it is 7"]], row_labels=["3 + 4", "3 + 4", "3 + 4"], cell_w=170, marks={"0,0": "bad", "1,0": "ok", "2,0": "hi"}), "it imitates the good and the bad"),
        step("Which one do you like better", "Which one do you like better?",
             """We do something very simple. The model answers each question twice, and we show both answers to people. They only say which one they like better. This one says, hello, it is nine, thanks. The other one says, hello, um, it is nine, thanks. Most people take the first. Nobody has to give marks, and nobody has to explain why. That is the trick. Marks are difficult, because one person is strict, and another one is kind. But comparing is something that everybody can do, even a child with two pieces of
             cake.""", dict(type="grid", rows=[["hello, it is 9, thanks", "hello, um, it is 9, thanks"]], col_labels=["liked", "not so much"], cell_w=195, marks={"0,0": "ok", "0,1": "bad"}), "comparing is easier than giving marks"),
        step("A judge learns their taste", "A judge learns their taste",
             """But people get tired, and the model wants to practise thousands of times. So we train a judge, a second small network. It sees the pairs, and learns to give the liked answer a higher mark than the other one. Then we test it with three hundred new pairs. In eighty-two percent, it agrees with the people. More is hardly possible, because people are not always sure themselves. Hello, it is seven, thanks: that gets a mark of three. The same with a wrong number gets only a half. So it has noticed that politeness is not
             everything.""", bars([("hello, it is 7, thanks", 3.2, "ok", "3.2"), ("hello, it is 2, thanks", .5, "hi", "0.5")], w=250, title="mark for three plus four"), "it never saw a rule, only comparisons"),
        step("The model wants good marks", "Practise for good marks",
             """Now the model practises. It answers, the judge gives a mark, and whatever got a good mark becomes a little more likely. It does this for sixty rounds, with over a hundred answers in each. Then we ask how happy people really are. Their joy has risen from one point two to two point six. The right answers have risen as well, from sixty to seventy-one percent. And what does it sound like now? Hello, it is seven, thanks. No more um. Nobody has ever told it, say hello. It has found out for
             itself.""", dict(type="group", items=[bars([("before", 1.2, "bad", "1.20"), ("after", 2.64, "ok", "2.64")], w=140, title="people's joy"), bars([("before", 60, "bad", "60%"), ("after", 71, "ok", "71%")], w=140, top=100, title="right answers")]), "nobody told it to say hello"),
        step("A judge can be fooled", "A judge can be fooled",
             """But be careful! The judge is not people. It only imitates their taste. We take a poor judge, who has seen only forty comparisons, and let the model practise with it, as freely as it likes. The marks go up and up, to almost five. Wonderful? No. People's joy falls, and only thirty-one percent of the answers are still right. The model has found out what this judge likes, and not what is good. You may know that from school. Some pupils do not learn the subject. They learn what this one teacher wants to
             hear.""", dict(type="group", items=[bars([("mark", 4.9, "ok", "4.9")], w=120, top=5, title="of the judge"), bars([("right", 31, "bad", "31%")], w=120, top=100, title="right answers")]), "good marks, and still bad"),
        step("A judge can be fooled", "The leash",
             """What helps against that? First, a better judge, with more comparisons. And then, a leash. The model may only move so far from the way it spoke before. If it suddenly talks very differently, that costs points. With a leash, and the same poor judge, fifty-two percent of the answers are still right, in place of thirty-one. That is not good either, but far less bad. A leash cannot make a poor judge into a good one. It only prevents the worst. That is why the large companies ask people again and
             again.""", bars([("without a leash", 31, "bad", "31%"), ("with a leash", 52, "hi", "52%")], w=280, top=100, title="right answers, with a poor judge"), "it prevents the worst"),
        step("The model wants good marks", "What to remember",
             """To sum up. What is good can often not be described, but it can be compared. From many comparisons, a judge learns the taste of people. Then the model practises until it gets good marks, and keeps to a leash while doing so. In this way, chatterboxes became polite assistants. But the mark is only a stand-in for the joy of people. Whoever trusts it blindly is fooled. This whole route is quite complicated, with a model, a judge and a lot of practice. Is there no shorter way? There is, and it comes
             next.""", flow(("people compare", "cold"), ("a judge learns", "hi"), ("the model practises", "ok"), box_w=155), "compare, judge, practise"),
    ]
