"""The story of stronger attacks, and of a defence that only looks like one."""

from course import bars, flow, step

TITLE = "Fooled Models"
SUBTITLE = "A new defence stops every attack, and everybody is relieved. Then somebody simply comes in through another door."
ABOUT = """
Our first attack took a single large step. Now a library works out the direction, and we take many small steps, choose a goal, or put a sticker on the picture that nearly always says the same thing.

Then you test two defences. One of them seems to be perfect, and is worth nothing. The other one only helps a little, but it really does. How to tell the two apart is the most important thing in this project.
"""
WORDS = [("projected gradient descent", "many small steps, never further than a fixed distance from the original"), ("targeted attack", "the model should say something that we have chosen"), ("adversarial patch", "a sticker that works on nearly any picture"), ("gradient masking", "the direction is hidden, but the weakness is still there"), ("transfer", "pictures made for one network also fool another one")]
CODE = ["one_step", "many_steps", "sticker", "coarse", "learn", "right"]
CASES = [("Time for an attack with s steps", "O(1) calculation back and forth", "O(s)", "O(s)"), ("Time for practising with fooled pictures", "O(s) times normal learning", "O(s) times", "O(s) times"), ("Protection", "against the attack that was practised", "less against stronger ones", "none against completely different ones")]
MISTAKES = [("Testing a defence only with the attack that it was built for", "Also attack it by other routes, for example with pictures from a similar network"), ("Being relieved when an attack simply does nothing", "If not a single picture changes, the direction is only hidden"), ("Relying on nobody knowing the model", "Pictures made for another network will do")]
USE = ["To find out how much a model can take, before somebody else tries it"]
AVOID = ["Attacks on systems that do not belong to you, if nobody has allowed it"]
EXERCISES = [("One step brings it down to 60 percent, and ten small ones to 55. Why are small ones stronger?", "After every step, it looks again for the worst direction."), ("Why does the attack do nothing against rounding?", "A tiny change makes no difference to the rounded picture. So there is no direction to be seen."), ("How did we find out that the rounding does not protect?", "With pictures that were made for a similar network. Then only 38 percent were right.")]
SOURCES = ["Madry and others, *Towards Deep Learning Models Resistant to Adversarial Attacks*, 2018; Athalye, Carlini and Wagner, *Obfuscated Gradients Give a False Sense of Security*, 2018; Brown and others, *Adversarial Patch*, 2017."]
HERO = 3


def steps():
    return [
        step("Many small steps", "Many small steps",
             """In our first version, we pushed all the dots of a digit a little in the worst direction, in one large step. Now the network is larger, and can recognise lines and curves. Ninety-seven percent of the digits are right. One large step brings it down to sixty. But it is like walking in fog. If you look at the compass once, and then run off, you will soon be going the wrong way. It is better to take small steps, and look again after each of them. With ten small steps, and without going any further in total, only fifty-five percent are
             right.""", bars([("normal", 97, "ok", "97%"), ("one large step", 60, "hi", "60%"), ("ten small steps", 55, "bad", "55%")], w=260, top=100, title="right"), "look at the compass after every step"),
        step("A goal of its own", "A goal of its own",
             """So far, we only wanted the network to be wrong, no matter how. But somebody who is up to no good wants something particular. Say, every digit on a cheque should become an eight. We only have to turn the attack round. Do not run away from the right answer, but towards the one that we want. If each dot may change by ten percent, a quarter of the digits become an eight. With twenty percent, it is ninety-five of a hundred, and with thirty, all of them. We can still read what is really written there. The network cannot, and it is quite sure of
             itself.""", bars([("changed by 10%", 25, "hi", "25%"), ("changed by 20%", 95, "bad", "95%"), ("changed by 30%", 100, "bad", "100%")], w=250, top=100, title="other digits that become an eight"), "every digit becomes an eight"),
        step("A sticker", "A sticker",
             """The next trick does not hide at all. It is a small sticker, sixteen dots out of sixty-four, and it always goes into the same corner. We work it out once, and then stick it onto any digit. And in sixty-four of a hundred cases, the network says: that is a three. The digit next to it is still completely untouched! The sticker just shouts louder than everything else. People have printed such stickers, and put them next to a banana. The computer then said: a toaster. So nobody has to change a picture in secret. It is enough to put something next to
             it.""", dict(type="grid", rows=[["sticker", ""], ["", "the digit"]], cell_w=120, cell_h=55, marks={"0,0": "bad", "1,1": "cold"}), "a sticker that shouts louder than the digit"),
        step("A defence that only looks like one", "It only looks like a defence",
             """Somebody has an idea. We round every dot first, to black, white or grey. Then tiny changes disappear! We try it out. The attack runs, and ninety-six percent are right, as if nothing had happened. Hurrah? Be careful. We look at the fooled pictures, and they have not changed at all. The attack was looking for a direction, and because of the rounding, it did not find one. So it just stood still. The weakness is still there, it is only hidden. We take pictures that were made for a similar network, and now only thirty-eight percent are right. The front door was locked, and the window was
             open.""", bars([("attacked directly", 96, "hi", "96%"), ("through the window", 38, "bad", "38%")], w=260, top=100, title="right, with rounding"), "the door is locked, and the window is open"),
        step("A real defence", "A real defence",
             """The second defence is honest and hard work. While it is learning, the network only gets to see fooled pictures, made by the strong attack, and always with the right answer. That takes several times as long. Afterwards, it is still right with normal digits. And with the changes that it has practised, it gets eighty-one percent, instead of fifty-five. With changes twice as large, it is only twenty-three. That is not much, but before, it was one. So this defence does not promise that nothing can happen. It makes the attack more expensive, and that is what a good lock does,
             too.""", bars([("before", 55, "bad", "55%"), ("after practising", 81, "ok", "81%"), ("before, twice as much", 1, "bad", "1%"), ("after, twice as much", 23, "hi", "23%")], w=230, top=100, title="right"), "a good lock, but not a promise"),
        step("A defence that only looks like one", "What to remember",
             """To sum up. Many small steps are stronger than a large one. An attacker can choose a goal, or simply stick something next to it. If a defence stops an attack completely, be suspicious, and try another way in. Practising with fooled pictures really helps, but only up to a point. So nobody should rely on a model alone when somebody has an interest in fooling it. In all of this, we were asking whether a model can be deceived from outside. But can it also give something away, about the people it has learned
             from?""", flow(("small steps", "bad"), ("try every door", "hi"), ("practise", "ok"), box_w=135), "be suspicious when everything goes too well"),
    ]
