"""The story of a lost key in a strange flat."""

from course import bars, flow, step

TITLE = "The Agent Loop"
SUBTITLE = "Your key is gone, and the flat is strange. No plan will help you. But if you look, think, and go on from there, you find it in nine steps."
ABOUT = """
What makes an agent out of a program? Not a big brain, but a loop: think, act, look at the result, and begin again. The result of each step decides about the next one.

Here, you build the loop without any language model. A small seeker looks for a key in a flat that it has never seen. You see why a fixed plan fails, and what a memory and a limit are good for.
"""
WORDS = [("agent", "a program that decides about its next step by itself"), ("environment", "the world in which it acts, here a flat"), ("observation", "what it sees after each step"), ("action", "what it can do: go through a door, or look into something"), ("agent loop", "think, act, look at the result, over and over again")]
CODE = ["World", "World.act", "Seeker", "Seeker.think", "Seeker.way", "Seeker.learn", "loop", "fixed_plan"]
CASES = [("Steps, with p places and r rooms", "the hints lead there directly", "a part of the places", "O(p · r), everything, and all the ways back"), ("Time to think about one step", "O(1)", "O(r)", "O(r)"), ("Space for the memory", "O(p + r)", "O(p + r)", "O(p + r)")]
MISTAKES = [("Making the whole plan at the beginning", "You do not know yet what you will find. Plan one step, and look."), ("Not noticing that something has failed", "The result has to be read, above all if it is bad news"), ("No limit", "Without one, a forgetful agent runs for ever, and with a paid model, that is expensive")]
USE = ["If the next step depends on what comes out of this one"]
AVOID = ["If the steps are known beforehand. A fixed order is quicker, cheaper, and easier to test."]
EXERCISES = [("Which note leads the seeker to the bedroom?", "The one in the fridge: I was tired, and went to lie down."), ("Why did the fixed plan not find the key?", "It wanted to go from the kitchen directly into the living room, but there is no door. After that, every step failed."), ("What are the two ways in which the loop can end?", "The goal has been reached, or nothing is left to do. The limit is the emergency brake.")]
SOURCES = ["Russell and Norvig, *Artificial Intelligence: A Modern Approach*; Yao and others, *ReAct: Synergizing Reasoning and Acting in Language Models*, 2022."]
HERO = 2


def steps():
    return [
        step("A strange flat", "A strange flat",
             """You are looking after a friend's flat, and you have lost the key. You are standing in the hall. There is a coat, and a shoe rack. One door leads to the kitchen, and one to the living room. You do not know what comes after that. And that is the point: you only see what is in front of you. There are four rooms with ten places, but nobody has told you. Most programs know from the beginning what they have to do. Our seeker does not. It has to find out while it is looking, just like you. Such a program is called an
             agent.""", dict(type="grid", rows=[["coat", "shoe rack"], ["?", "?"], ["?", "?"]], row_labels=["hall", "kitchen", "living room"], cell_w=115, marks={"0,0": "hi", "0,1": "hi", "1,0": "dim", "1,1": "dim", "2,0": "dim", "2,1": "dim"}), "you only see what is in front of you"),
        step("A fixed plan", "A fixed plan",
             """First, we try it with a plan. Somebody writes down every step at home: search the hall, then the kitchen, from there into the living room, and at last the bedroom. Thirteen steps, neatly in order. Then the plan is carried out, whatever happens. And the key is not found. Why? There is no door from the kitchen to the living room. So the seeker walks into the wall, and does not notice it. It goes on looking for a sofa in the kitchen. All the steps after that are useless. It is like following an old map, and simply driving on when the bridge is
             gone.""", flow(("kitchen", "hi"), ("no door!", "bad"), ("living room", "dim"), ("bedroom", "dim"), box_w=115), "a plan that does not look where it is going"),
        step("Think, act, look", "Think, act, look",
             """Now we do it differently. Take only one step, and then look at what came of it. In the pocket of the coat is a note: I had it when I was cooking. Aha! So off to the kitchen. In the drawer are only spoons. In the fridge, of all places, is another note: I was tired, and went to lie down. So to the bedroom! That means going back through the hall and the living room. Nothing in the bed. And on the bedside table is the key. Nine steps. Every result has decided about the next step. Think, act, look, and again from the start. That is the whole
             loop.""", flow(("think", "cold"), ("act", "hi"), ("look", "ok"), back="and again", box_w=125), "every result decides about the next step"),
        step("A door is locked", "A door is locked",
             """And if something goes wrong? This time, the bedroom is locked. The seeker rattles at the door, and reads the result: that does not work. It remembers that, and does not try again. It looks in the living room, on the sofa and on the shelf. Then it remembers that it has left something out, and goes all the way back through the hall to the kitchen. After thirteen steps, there is nothing left, and it says: I have looked everywhere. It has not found the key. But it was not at a loss, it did not run in circles, and it told the truth at the end. You cannot ask for more behind a locked
             door.""", flow(("locked", "bad"), ("try the rest", "hi"), ("I have looked everywhere", "ok"), box_w=165), "bad news is also a result"),
        step("Without a memory", "Without a memory",
             """One more experiment. We take away the seeker's memory. It still thinks and acts, but it forgets each time what it has just done. So it looks into the coat, and finds the note. Then it looks into the coat. And then into the coat. It would do that until tomorrow. That really happens with agents, and with a paid model, every round costs money. That is why there is a limit. After twenty steps, it is over, whether there is a key or not. A good loop therefore has three things: a memory of what has been done, a goal, and an emergency
             brake.""", bars([("with a memory", 9, "ok", "9 steps, found"), ("without", 20, "bad", "20 steps, stopped")], w=210, top=20), "into the coat, into the coat, into the coat"),
        step("Think, act, look", "What to remember",
             """To sum up. An agent is a program in a loop. It looks at what is there, thinks about it, takes one step, and looks at the result. A fixed plan is fine if you know everything beforehand. If you do not, plan only the next step. Read bad results as well, and remember them. Write down what has been done, so that nothing is repeated. And set a limit. Our seeker thinks with a few simple rules that we have written for it. It could never do anything but look for keys. In the next version, a language model takes over the thinking, and the loop stays the
             same.""", flow(("a goal", "ok"), ("a memory", "hi"), ("a limit", "hi"), box_w=125), "think, act, look, and know when to stop"),
    ]
