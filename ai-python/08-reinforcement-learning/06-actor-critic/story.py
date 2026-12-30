"""The story of a player and a coach."""

from course import bars, flow, step

TITLE = "Actor-Critic"
SUBTITLE = "A player acts, and a coach says at once whether it was better or worse than expected. Both learn from each other."
ABOUT = """
Waiting for the end of the game to find out whether a push was good takes long, and there is much luck in it. A coach on the edge of the field helps: they say at every moment what they expect.

This pair is the most successful method in this chapter. In its careful form, called PPO, it trains robots and also language models.
"""
WORDS = [("actor", "the player: the habit"), ("critic", "the coach: how much is still to come from here"), ("advantage", "how much better it was than expected"), ("GAE", "adds later surprises, a little weaker each time"), ("PPO", "uses games several times, but never moves the habit too far in one go"), ("clipping", "the limit for how far it may move")]
CODE = ["Team", "better_than_expected", "play", "learn"]
CASES = [("Time for one round, n pushes, k times", "O(n · k)", "O(n · k)", "O(n · k)"), ("Space", "O(n)", "O(n)", "O(n)"), ("Learning", "after a few rounds", "steady", "with too large steps, it collapses")]
MISTAKES = [("The time is over, and the coach thinks the pole has fallen", "Ask the coach about the last state, and only set it to zero after a real fall"), ("Surprises run over into the next game", "Cut them off at the end of each game"), ("Too many steps with the same games", "Then the habit has moved away from what it has seen. Set a limit.")]
USE = ["As the first choice for games, robots, and everything else that can be tried out often"]
AVOID = ["If you cannot simulate it, and each try costs money"]
EXERCISES = [("The coach expected 10. One point came, and now they expect 3. How big is the surprise?", "1 + 3 - 10 = -6."), ("Why does a mistake reach back to earlier pushes?", "They may have led to it. So later surprises are added, a little weaker each time."), ("When is the coach useless?", "In situations that they have hardly ever seen.")]
SOURCES = ["Barto, Sutton and Anderson, 1983; Schulman and others, *High-Dimensional Continuous Control Using Generalized Advantage Estimation*, 2016, and *Proximal Policy Optimization Algorithms*, 2017."]
HERO = 1


def steps():
    return [
        step("A player and a coach", "A coach at the edge of the field",
             """Imagine that you play football, and only at the final whistle does somebody tell you: you have lost. Which pass was the bad one? You will hardly find out. It would be much better to have a coach at the edge of the field, who calls out after each move: good, or, that was a mistake! That is what we build now. There are two networks. The player decides where to push. The coach only watches, and says how many points are still to come from here. At the beginning, both of them have no
             idea.""", flow(("the player pushes", "cold"), ("the coach comments", "hi"), ("both learn", "ok"), box_w=160), "one acts, and the other one judges"),
        step("Better or worse than expected", "Better than expected?",
             """How does the coach judge a push? Before it, they expected ten more points. After it, they still expect ten, and one has already come. So it was one better than expected: well done! A later push: before it, ten were expected, and suddenly only three are left. One plus three minus ten makes minus six. That was a mistake! We do not have to wait for the pole to fall. The coach notices it at once, as soon as the position has become
             bad.""", bars([("a good push", 1, "ok", "+1"), ("another good one", 1, "ok", "+1"), ("a mistake", -6, "bad", "-6")], w=280, title="compared with what was expected"), "the coach notices it at once"),
        step("Better or worse than expected", "Who led up to it?",
             """But was only the last push to blame? Perhaps the two before it had already led to the trouble. So the surprises are passed on to the earlier pushes, a little weaker each time. Then minus six for the last one becomes minus four point seven for the one before, and minus three and a half for the first. There is a wheel for that. If you turn it to zero, only the coach's judgement of each moment counts. If you turn it to one, everything up to the end counts. In between, it works
             best.""", dict(type="grid", rows=[["+1.00", "+1.00", "-6.00"], ["-3.46", "-4.70", "-6.00"]], row_labels=["only this moment", "with what follows"], cell_w=100, marks={"0,0": "ok", "0,1": "ok", "0,2": "bad", "1,0": "hi", "1,1": "hi", "1,2": "bad"}), "earlier pushes share the blame"),
        step("They train together", "They train together",
             """Now both of them train, with sixteen poles at the same time. Before that, the pole stood for thirty-five steps. After the very first round, it stands for two hundred! That was only one thousand pushes. The network with the memory needed eight thousand. The player learns from the coach what was good, and the coach learns from the games what is to be expected. If one gets better, it helps the other one, too. You will find this pair everywhere today, in walking robots and in the training of language
             models.""", bars([("network with a memory", 8000, None, "8,000"), ("player and coach", 1000, "ok", "1,000")], w=280, title="pushes until it stands"), "together, they learn very quickly"),
        step("Not too far in one go", "Not too far in one go",
             """Every handful of games was expensive, so we want to use it several times. But that is dangerous. After a few steps, the player already plays differently, and the old games no longer fit. Without a limit, they run away: the average falls to one hundred and forty-nine, and once even to twenty-two steps. So there is a rule. If the chance of a push has changed by more than a fifth, there is no more praise for it. With this care, it stays at one hundred and ninety-five. A good coach says: one thing at a
             time.""", dict(type="group", items=[bars([("careful", 195, "ok", "195"), ("no limit", 149, "hi", "149")], w=150, top=200, title="on average"), bars([("careful", 151, "ok", "151"), ("no limit", 22, "bad", "22")], w=150, top=200, title="at worst")]), "small changes, and it does not collapse"),
        step("What the coach says", "Even a coach can be wrong",
             """In the end, we ask the coach. If the pole stands upright in the middle, they expect fifty points. At the edge of the track, only thirty-two, because there is hardly any room left. That makes sense. But if the pole has almost fallen, they still say forty-six. That is nonsense, it can hardly be saved! Why are they wrong? Because the player has become so good that this almost never happens any more. The coach has hardly ever seen it. So do not ask anybody about something that they do not
             know.""", bars([("upright in the middle", 50, "ok", "50.0"), ("at the edge", 32.1, "ok", "32.1"), ("almost fallen", 46.2, "bad", "46.2")], w=280, title="what the coach expects"), "the coach hardly knows the last one"),
        step("A player and a coach", "What to remember",
             """To sum up. A player acts, and a coach says what they expect. The difference between what came and what was expected tells the player immediately whether a move was good. Earlier moves get a share of it, a little weaker each time. Both of them learn together, and very quickly. If you use the same games several times, set a limit, so that the habit does not run away. This careful team is the workhorse of today. But there is one thing that it does not do: think ahead before it
             acts.""", flow(("act", "cold"), ("compare", "hi"), ("a small change", "ok"), back="round after round", box_w=140), "act, compare, change a little"),
    ]
