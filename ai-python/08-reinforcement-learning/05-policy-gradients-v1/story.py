"""The story of a habit with only four weights."""

from course import bars, flow, step

TITLE = "Policy Gradients"
SUBTITLE = "Do not ask how good each action is. Learn the habit directly: more of what went well, and less of what went badly."
ABOUT = """
So far, we have learned how good everything is, and then chosen the best. You can also skip that, and learn the behaviour itself.

It works like training a dog: whatever went well is repeated more often. It is a rough method, but it is honest, and it is also behind the training of today's language models.
"""
WORDS = [("policy", "the habit: how likely is each action in each situation"), ("policy gradient", "in which direction the weights must go so that a good action becomes more likely"), ("return", "everything that still came after an action"), ("baseline", "what is compared with: better than what?"), ("REINFORCE", "the name of this simple method")]
CODE = ["Habit", "games", "still_to_come", "learn"]
CASES = [("Time for one round, n pushes, w weights", "O(n · w)", "O(n · w)", "O(n · w)"), ("Space", "O(n)", "O(n): whole games are kept", "O(n)"), ("Games needed", "hundreds", "thousands", "very many: each game says little")]
MISTAKES = [("Giving credit to a push for what came before it", "Count only what came afterwards"), ("Everything counts as good, because points are never below zero", "Compare with the average"), ("Using old games again", "They belong to an older habit. Play new ones, or be very careful.")]
USE = ["If chance belongs to it, or if there are very many actions"]
AVOID = ["If every try is expensive: it needs a lot of them"]
EXERCISES = [("A game had 3 steps, one point each, and patience 0.5. What still came at the first step?", "1 + 0.5 + 0.25 = 1.75."), ("The chance for right was 90%, and it pushed right. Does the habit change much?", "No, only by 10% of the inputs. What it does anyway needs little learning."), ("What happens if all games are equally long?", "Compared with the average, there is still early and late. Without that, nothing could be learned.")]
SOURCES = ["Williams, *Simple Statistical Gradient-following Algorithms for Connectionist Reinforcement Learning*, 1992."]
HERO = 1


def steps():
    return [
        step("A habit, not a table", "How do you train a dog?",
             """How do you teach a dog to sit? You do not explain to it how good each movement is. You wait until it does something right, and then it gets a biscuit. Next time, it does that a little more often. We do the same with our cart and its pole. In place of a table or a large network, it has only one habit, with four weights. It says: in this situation, I push to the right with such and such a chance. At the beginning, it is always fifty percent. It simply throws a coin, whichever way the pole
             leans.""", flow(("do something", "cold"), ("it went well", "ok"), ("do it more often", "hi"), box_w=155), "a biscuit for everything that went well"),
        step("More of what went well", "Make it more likely",
             """The pole leans to the right, and the cart has just pushed to the right. Suppose that was good. How do the weights have to change, so that it does exactly this more often? You can calculate the direction. For a push to the right, the weight for the angle grows by zero point two four. For one to the left, it would shrink by the same amount. So for every push there is a direction that says: more of it. If the game went well, we go that way. If it went badly, we go the opposite
             way.""", dict(type="grid", rows=[["+0.24", "more to the right"], ["-0.24", "more to the left"]], row_labels=["pushed right", "pushed left"], cell_w=165, marks={"0,0": "ok", "1,0": "hi"}), "the direction that says: more of it"),
        step("What came afterwards", "What came afterwards?",
             """But what does it mean that something went well? A push gets a point if the pole is still standing. That alone says little, for a bad push only takes its revenge later. So for each push, we count everything that came afterwards. In a game of five steps, that is almost five points for the first push, and only one for the last. The last pushes before the fall get the least. That is right, because the trouble was probably there. Whatever came earlier is not counted, for nobody can change the
             past.""", bars([("first push", 4.8, "ok", "4.80"), ("next", 3.88, "ok", "3.88"), ("next", 2.94, "hi", "2.94"), ("next", 1.98, "hi", "1.98"), ("last push", 1, "bad", "1.00")], w=280, title="points that came afterwards"), "the last pushes before the fall get the least"),
        step("Better than what", "Better than what?",
             """There is a catch. The points are always above zero, even for bad pushes. So everything would be praised, only some of it more than the rest. A dog that gets a biscuit for everything learns slowly. Therefore, we compare with the average. Whatever was better than usual is done more often, and whatever was worse, less often. After ten rounds, the pole stands for ninety-three steps in this way, and for fifty-one without comparing. It is the same data. We only asked a better question: better than
             what?""", bars([("everything is praised", 51, "bad", "51"), ("compared with the average", 93, "ok", "93")], w=260, top=200, title="steps after ten rounds"), "praise only what was better than usual"),
        step("It learns", "From a coin to a habit",
             """And so it learns, twenty games in each round. At first, the pole stands for twenty-three steps, then for forty-one, and after ten rounds for more than a hundred. After forty, it is one hundred and ninety-four of two hundred. If the pole leans to the right, it now pushes right with eighty-two percent. Look at the four weights. The angle, and how fast it is changing, are the most important. The place on the track hardly matters. So with four numbers, you can balance a
             pole!""", dict(type="chart", x=(0, 41), y=(0, 210), xlabel="round", ylabel="steps", xticks=[(1, "1"), (20, "20"), (40, "40")], yticks=[(0, "0"), (200, "200")], lines=[([(1, 22.6), (5, 40.6), (10, 120.8), (20, 168.5), (40, 194.1)], "ok")]), "four weights are enough"),
        step("A habit, not a table", "Why this is important",
             """Perhaps you wonder who needs this, when the network with the memory was so good. There are two reasons. If there are very many actions, for example every word of a language, you cannot compare all of them each time. A habit simply throws its dice. And sometimes chance itself is right. Whoever always chooses the same in rock, paper, scissors loses. When a language model is praised for good answers today, exactly this happens: whatever people liked becomes a little more
             likely.""", flow(("an answer", "cold"), ("people like it", "ok"), ("a bit more likely", "hi"), box_w=155), "language models are praised in the same way"),
        step("More of what went well", "What to remember",
             """To sum up. You do not have to know how good every action is. You can learn the habit itself. Play, look at what came afterwards, and make the good actions more likely. Always compare with the average, so that only what was better than usual is praised. That takes many games, because one single game says little, and there is much luck in it. It would be better if somebody told us after each single push whether it was good. That calls for a
             coach.""", flow(("play", "cold"), ("better than usual?", "hi"), ("do it more often", "ok"), back="and play again", box_w=155), "more of what was better than usual"),
    ]
