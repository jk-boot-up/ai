"""The story of a picture that becomes something else, although nobody notices."""

from course import bars, flow, step

TITLE = "Fooled Models"
SUBTITLE = "There is a famous picture of a panda. Somebody changed it by so little that no human being noticed. After that, the model saw an ape in it, and was very sure."
ABOUT = """
Models can be fooled with tiny changes that people hardly notice, or not at all. This does not happen by chance, but with exactly the same calculation by which the model has learned.

Here, you do it with small handwritten digits, entirely by hand. And then you teach the model to defend itself.
"""
WORDS = [("adversarial example", "an input that has been changed on purpose so that the model is wrong"), ("gradient", "in which direction, and how strongly, something has to change"), ("fast gradient sign method", "one small step for every dot, each in the worst direction"), ("transferability", "a trick made for one model often works on another one"), ("adversarial training", "practising with fooled examples")]
CODE = ["digits", "Net", "Net.sure", "Net.towards_wrong", "Net.learn", "fool", "noise"]
CASES = [("Time to fool one picture, w weights", "O(w)", "O(w)", "O(w)"), ("Time to learn with tricks", "about three times as long", "the same", "the same"), ("Space", "O(w)", "O(w)", "O(w)")]
NOTE = "The digits have only 8 by 8 dots, so a change of 10% can be seen here if you look closely. In a large photo with many dots, a much smaller one is enough."
MISTAKES = [("Testing only with random noise", "It is harmless. An attacker does not roll dice."), ("Believing that keeping the model secret is enough", "Tricks made for another model often work as well"), ("Practising with one trick, and feeling safe", "A stronger or a different trick gets through all the same")]
USE = ["To test how reliable your own model is, before somebody else does it"]
AVOID = ["Never use this on systems that do not belong to you"]
EXERCISES = [("Why does random noise do so little harm?", "Half of the dots help, and half of them do harm. It nearly cancels out."), ("How many dots are changed, and by how much?", "All 64, each by at most a tenth."), ("What does it cost to practise with the tricks?", "More time, and here one percent of the normal digits.")]
SOURCES = ["Szegedy and others, *Intriguing Properties of Neural Networks*, 2013; Goodfellow and others, *Explaining and Harnessing Adversarial Examples*, 2014; Madry and others, *Towards Deep Learning Models Resistant to Adversarial Attacks*, 2017."]
HERO = 1


def steps():
    return [
        step("A good model", "A good model",
             """There is a famous picture of a panda. A model recognised it straight away. Then somebody changed each dot by a tiny amount, so little that you and I would swear it was the same picture. After that, the model saw an ape in it, and was almost completely sure. How is that possible? We try it ourselves, with something smaller. Our model has learned to read handwritten digits, from about thirteen hundred examples. With new ones, it is right in ninety-seven percent of all cases. That is a good model. Nobody would think of being suspicious of
             it.""", flow(("a panda", "ok"), ("a tiny change", "hi"), ("an ape, it says", "bad"), box_w=140), "for us, it is still the same panda"),
        step("A digit becomes another one", "A one becomes a three",
             """How do you fool it? With its own weapons. In learning, the model works out how its weights have to change so that the mistake gets smaller. We turn that around. We leave the weights alone, and ask how each dot of the picture would have to change so that the mistake gets larger. Then we move every dot a little in this direction, by at most a tenth. Before, the model says: this is a one, and I am ninety-nine percent sure. After that, it says: this is a three, and I am ninety-eight percent sure. For you, it is still a
             one.""", dict(type="group", items=[dict(type="grid", rows=[["", "#", ""], ["", "#", ""], ["", "#", ""], ["", "#", ""]], cell_w=34, marks={f"{r},1": "ok" for r in range(4)}), dict(type="grid", rows=[[".", "#", "."], ["", "#", "."], [".", "#", ""], [".", "#", "."]], cell_w=34, marks={f"{r},1": "bad" for r in range(4)})]), "a one, and still a one, but not for the model"),
        step("Not just any change", "Not just any change",
             """Perhaps the model is simply sensitive? Then any dirt on the lens would confuse it. We check that. We change each dot by just as much, but up or down by chance. Ninety-five percent are still right. The model hardly notices. If the same change is made on purpose, it is only fifty-four percent. And with twice as much, practically everything is wrong, while chance still leaves ninety-two percent. Imagine a door with a lock. You can shake it for a long time, and it will not open. But with the right little key, one turn is
             enough.""", dict(type="grid", rows=[["96%", "84%"], ["95%", "54%"], ["92%", "1%"]], row_labels=["very little", "a tenth", "a fifth"], col_labels=["by chance", "on purpose"], cell_w=115, marks={"0,0": "ok", "0,1": "hi", "1,0": "ok", "1,1": "bad", "2,0": "ok", "2,1": "bad"}), "shaking the door, or using the key"),
        step("It works on strangers, too", "It works on strangers, too",
             """Then I just keep my model secret, you might say. Nobody can work out the right change without it. We try that, too. We train a second model, larger, and with a different start. It has nothing to do with the first one. Then we show it the pictures that were made to fool the first one. It drops from ninety-seven to sixty-six percent. The key fits the lock of the neighbour! Both have learned from similar digits, and so they have similar weaknesses. An attacker can build their own model at home, practise on it, and then come to
             you.""", bars([("normal digits", 97, "ok", "97%"), ("made for another model", 66, "bad", "66%")], w=250, top=100, title="the second model is right"), "the key also fits next door"),
        step("Practise with the tricks", "Practise with the tricks",
             """What helps? The same as with a vaccination. While it is learning, we show the model each digit twice: once as it is, and once fooled, but with the right answer. Now it gets used to it. With the tricks, it is right in seventy-nine percent of all cases, in place of fifty-four. For this, it is one percent worse with normal digits, and learning takes longer. But we are not safe. If somebody changes the dots by twice as much, only thirty percent are right. The defence helps against what it has practised. So far, nobody knows a protection against
             everything.""", bars([("before, fooled", 54, "bad", "54%"), ("after practising", 79, "ok", "79%"), ("twice as much change", 30, "bad", "30%")], w=260, top=100, title="right"), "like a vaccination: it helps, but not against everything"),
        step("A digit becomes another one", "What to remember",
             """To sum up. A model can be right nearly always, and still be fooled with a tiny change. Chance does not manage that, but whoever knows the direction does. The tricks often work on other models as well, so secrecy is no protection. Practising with fooled examples helps, but only up to a point. So do not let a model decide on its own when somebody has an interest in fooling it, for example at a border, or in traffic. In the next version, we do the same with a library, with a larger network, and with stronger
             attacks.""", flow(("a tiny change", "bad"), ("in the worst direction", "hi"), ("practise with it", "ok"), box_w=155), "nearly always right is not the same as safe"),
    ]
