"""The story of a boat that looks for the landing stage."""

from course import bars, flow, step

TITLE = "Policy Gradients with PyTorch"
SUBTITLE = "A boat drifts on a river. It must find the landing stage and stay there, and it must not become too sure too early."
ABOUT = """
With the library, a habit can be a whole network, and there may be as many actions as you like. The slopes come for free.

A new difficulty appears here: the pay comes late, and most of the time there is none at all. A habit that settles too early finds nothing. So we pay a small bonus for being undecided.
"""
WORDS = [("categorical distribution", "a dice with uneven sides, one for each action"), ("log probability", "what is made larger if an action was good"), ("entropy bonus", "a little pay for being undecided"), ("sparse reward", "most of the time, there is no pay at all"), ("vectorised world", "many boats at the same time")]
CODE = ["Boat", "network", "still_to_come", "step", "learn_boat", "learn_pole"]
CASES = [("Time for one round, n steps, w weights", "O(n · w)", "O(n · w)", "O(n · w)"), ("Space", "O(n)", "O(n)", "O(n)"), ("With pay that comes rarely", "found by luck", "many rounds", "never found")]
MISTAKES = [("Forgetting the minus sign", "The library goes downhill, but we want more. So we make the negative smaller."), ("A bonus that is too large", "Then the boat stays undecided for ever, and drifts"), ("Slopes through the choice itself", "Choose without a memory, and calculate the chances again when learning")]
USE = ["Several actions, chance, and many worlds at the same time"]
AVOID = ["If one round is very expensive. Then an old experience should be used more than once."]
EXERCISES = [("The boat gets 0, 0, 0, 1, 1, with patience 0.9. What still came at the fourth step?", "1 + 0.9 = 1.90."), ("How undecided is a boat with three equally likely actions?", "ln(3) = 1.10, which is the largest possible value."), ("Why does the boat steer left in place 6?", "The stage is in place 5, and the current pushes it to the right.")]
SOURCES = ["Williams, 1992; Mnih and others, *Asynchronous Methods for Deep Reinforcement Learning*, 2016, for the bonus."]
HERO = 0


def river(row, marks=None):
    return dict(type="array", items=row, marks={"5": "ok", **(marks or {})})


def steps():
    return [
        step("A boat on the river", "A boat on the river",
             """A boat drifts on a river that is eleven places wide. In the middle, there is a landing stage. The boat should find it and stay there. At every moment it can steer left, steer right, or do nothing. The current pushes it to the right now and then. It gets a point for each moment at the stage. Everywhere else, it gets nothing, not even a hint of whether it is getting warmer. A boat that knows nothing is there for only one point nine of twenty moments, by pure
             luck.""", river(["", "boat", "", "", "", "stage", "", "", "", "", ""], {"1": "hi"}), "only at the stage is there any pay"),
        step("The pay comes late", "The pay comes late",
             """How can it learn, when nothing is paid for most of the time? As with the pole, we count what comes afterwards. The boat steers to the right three times, and gets nothing. Then it is there, and gets two points. If we count backwards, the first step was already worth one point four, for it led there. The closer to the goal, the more it is worth. So the pay for the stage also reaches the steps on the way. You would do the same when somebody tells you: well done, you have found it. You think back on how you came
             here.""", dict(type="grid", rows=[["0", "0", "0", "1", "1"], ["1.39", "1.54", "1.71", "1.90", "1.00"]], row_labels=["paid", "still to come"], cell_w=76, marks={"0,3": "ok", "0,4": "ok", "1,0": "hi", "1,1": "hi", "1,2": "hi", "1,3": "ok", "1,4": "ok"}), "the pay shines back on the way there"),
        step("It learns", "Less and less undecided",
             """In each round, thirty-two boats set out at the same time. In the first one, they are at the stage for one and a half moments. After ten rounds, it is seven, and after thirty, fourteen of twenty. More is hardly possible, because they start anywhere and first have to get there. There is a second number that is interesting: how undecided is the boat? At first, it is one point one, so all three actions are equally likely. In the end, it is zero. It has made up its
             mind.""", dict(type="group", items=[bars([("at the start", 1.5, "bad", "1.5"), ("after 10", 7.2, "hi", "7.2"), ("after 30", 14.3, "ok", "14.3")], w=150, top=20, title="moments at the stage"), bars([("at the start", 1.09, "hi", "1.09"), ("after 10", .8, "hi", "0.80"), ("after 30", .02, "ok", "0.02")], w=150, title="undecided")]), "it finds the stage, and makes up its mind"),
        step("Its habit", "What it has learned",
             """Its habit is easy to read. To the left of the stage, it steers right, and to the right of it, left. And at the stage itself? It stays. If the current carries it away, it comes back at once. We never told it where the stage is. We did not even tell it that there is one. It simply noticed that good things happen in the middle. At the outer edge, there is a small rest of doubt, two or three percent. It is rarely there, and so it has not had much
             practice.""", dict(type="grid", rows=[["→", "→", "→", "→", "→", "stay", "←", "←", "←", "←", "←"]], cell_w=46, marks={"0,5": "ok"}), "to the stage from both sides, and then stay"),
        step("Stay curious", "Stay curious for long enough",
             """A habit has a danger: it reinforces itself. Whatever you do often, you do more and more often, even if there would have been something better. So we can pay a small bonus for being undecided. In our river, a small bonus changes nothing, because the stage is easy to find. With a bonus that is too large, however, the boat never makes up its mind. It drifts around, and gets only four and a half points. So it is like salt in the soup: a pinch can help, and a handful spoils
             everything.""", bars([("no bonus", 14.5, "ok", "14.5"), ("a small one", 14.5, "ok", "14.5"), ("far too much", 4.5, "bad", "4.5")], w=280, top=20, title="moments at the stage"), "a pinch may help, a handful spoils it"),
        step("The pole, once more", "One method, two worlds",
             """Finally, we put the same program onto the cart with the pole. We change nothing but the number of inputs and of actions. In the first round, the pole stands for twenty steps, in the tenth for one hundred and thirty-four, and from the twentieth on, for two hundred. The small habit with four weights needed about twice as long. That is the real beauty of learning by trying. You do not write a solution for the boat, and another one for the pole. You only say what is good, and the rest is found by the
             program.""", bars([("round 1", 20, "bad", "20"), ("round 10", 134, "hi", "134"), ("round 20", 200, "ok", "200")], w=300, title="steps that the pole stands"), "you only say what is good"),
        step("It learns", "What to remember",
             """To sum up. With the library, a habit is a network that says how likely each action is. If the pay comes late, let it shine back on the steps that led there. Whatever was better than average becomes more likely. A small bonus for being undecided protects it from settling too early, but too much of it does harm. The same program learns quite different worlds, if you tell it what is good. Be careful what you wish for, though. It will do exactly that, and nothing
             else.""", flow(("say what is good", "cold"), ("try", "hi"), ("more of what helped", "ok"), box_w=170), "be careful what you wish for"),
    ]
