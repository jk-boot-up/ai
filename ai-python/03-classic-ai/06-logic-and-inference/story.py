"""The story of a detective, a cake and some crumbs."""

from course import flow, step

TITLE = "Logic and Inference"
SUBTITLE = "Who ate the cake? A detective draws conclusions from facts and rules, forwards and backwards."
ABOUT = """
For a long time, people believed that AI would be built from logic: write down what is true, write down how one thing follows from another, and let the computer draw the conclusions.

It works, and it has one great strength: every answer comes with a proof. This project does it in both directions. Forwards, from the facts to everything that follows. And backwards, from a question to the facts that prove it.
"""
WORDS = [("fact", "something that is known to be true"), ("rule, or implication", "if these things are true, then that one is true as well"), ("forward chaining", "from the facts to all that follows"), ("backward chaining", "from the question back to the facts"),
         ("sound", "nothing false ever comes out, as long as the facts and rules are true"), ("closed world", "what cannot be proved counts as false. Handy, but dangerous.")]
CODE = ["Rule", "forward", "backward", "follows"]
CASES = [("Forwards, r rules", "O(r): the rules stand in a good order", "O(r²)", "O(r²)"), ("Backwards", "O(1): the question is a fact", "only the rules that matter for the question", "exponential, if the same thing is proved again and again"), ("Trying every world, n things", "O(2ⁿ)", "O(2ⁿ)", "O(2ⁿ)"), ("Space", "O(facts)", "O(facts)", "O(facts + rules)")]
MISTAKES = [("Turning a rule round", "Rain makes the street wet, but a wet street does not prove rain"), ("Taking \"cannot be proved\" for \"false\"", "Perhaps a fact is only missing"), ("Rules in a circle", "Remember what you are already trying to prove, or the program never ends")]
USE = ["Rules that are really certain: laws, prices, safety checks", "When every answer needs a reason"]
AVOID = ["Things that are only probable, such as pictures or language"]
EXERCISES = [("Add the fact that Mia has chocolate on her sleeve. Who ate the cake now?", "Still only Tom can be proved. There is no rule yet that says that Mia ate it."), ("Which facts can be taken away without losing the proof?", "None of the four. Each one is needed."), ("When is backwards better than forwards?", "With thousands of facts and one question: it only touches what matters for that question.")]
SOURCES = ["The rule that is used here is over two thousand years old; its Latin name is modus ponens.", "The case of the cake is made up."]
HERO = 1


def case(marks=None):
    m = marks or {}
    return dict(type="tree", nodes=[("t", "Tom ate the cake", m.get("t")), ("c", "Tom touched it", m.get("m")), ("f", "it was the family", m.get("m")), ("s", "eaten on the sofa", m.get("m")), ("c1", "chocolate on sleeve", m.get("f")),
                                    ("o", "nobody from outside", m.get("m")), ("d", "dog in the garden", m.get("f")), ("s1", "crumbs on sofa", m.get("f")), ("w", "window closed", m.get("f"))],
                edges=[("t", "c"), ("t", "f"), ("t", "s"), ("c", "c1"), ("f", "o"), ("f", "d"), ("s", "s1"), ("o", "w")], text=15)


def steps():
    return [
        step("What the detective sees", "Who ate the cake?",
             """The cake is gone. A detective comes into the house, and looks around. She finds four things. The window is closed. The dog was in the garden all afternoon. There are crumbs on the sofa. And Tom has chocolate on his sleeve. These are facts. She has seen them, and nobody can deny them. But no fact says who ate the cake. She has to draw a conclusion. How does she do that, and can a computer do the same?""",
             flow(("window closed", "cold"), ("dog in the garden", "cold"), ("crumbs on the sofa", "cold"), ("chocolate on the sleeve", "cold"), box_w=140), "four facts, but no answer yet"),
        step("From the facts to new facts", "One thing leads to another",
             """Besides facts, the detective knows rules. A rule says: if this is true, then that is true as well. If the window was closed, nobody came from outside. That is a new fact, and it can be used for the next rule. If nobody came from outside, and the dog was in the garden, then it was somebody in the family. If there are crumbs on the sofa, the cake was eaten there. If Tom has chocolate on his sleeve, he touched it. And all of that together means: Tom ate the
             cake. We apply rules until nothing new comes out. This is called reasoning forwards.""", case({"f": "cold", "m": "hi", "t": "ok"}), "from the facts at the bottom to the answer at the top"),
        step("From the question back to the facts", "Begin with the question",
             """You can also go the other way. Begin with the question: did Tom eat the cake? Which rule would tell us that? One that needs three things: Tom touched it, it was the family, and it was eaten on the sofa. So now there are three smaller questions. For each one, we look for a rule again, until we arrive at facts that we have seen. It is like a child who keeps asking: and why? The good thing is that we only look at what matters for this question. And at the end,
             we have a complete proof that anybody can check.""", case({"t": "hi", "f": "ok"}), "from the question down to the facts"),
        step("What cannot be proved", "Not proved does not mean false",
             """Now somebody asks: and what about Mia? Did she touch the cake? The program looks for a proof, and finds none. Does that mean that Mia did not touch it? Careful! It only means that nothing we know proves it. Perhaps nobody has looked at her sleeve. Many computer systems make this mistake quietly. They say no when they should say: I do not know. For a train timetable, that is fine. If a train is not in the list, it does not run. In front of a judge, it is
             not fine at all.""", flow(("Mia touched it?", "hi"), "no proof", ("not known", "bad"), box_w=170), "no proof is not the same as no"),
        step("A wrong conclusion", "The most famous mistake",
             """Here is a mistake that people make every day. The rule says: if it rains, the street is wet. You look out of the window, and the street is wet. So it rains? No! Somebody may have washed a car. The rule only works in one direction. From rain, it follows that the street is wet. From a wet street, it does not follow that it rains. The computer checks this in a simple way. It imagines every possible world in which the rule holds, and finds one
             with a wet street and no rain.""", dict(type="grid", rows=[["yes", "yes", "possible"], ["no", "yes", "possible!"], ["no", "no", "possible"], ["yes", "no", "breaks the rule"]], col_labels=["it rains", "street is wet", ""], cell_w=130, marks={"1,2": "hi", "3,2": "bad"}), "a wet street without rain breaks no rule"),
        step("Take one fact away", "As strong as its weakest fact",
             """What if the detective had forgotten to ask about the dog? We take away that one fact, and run the rules again. Now it is no longer certain that it was the family. It might have been the dog. And so there is no proof against Tom any more. The whole chain breaks because one link is missing. That is the strength and the weakness of logic. If the facts and rules are right, the answer is certain. But the real world is full of gaps, and of things that are only probable. For
             that, we will need other tools.""", dict(type="tree", nodes=[("t", "Tom ate the cake?", "bad"), ("c", "Tom touched it", "ok"), ("f", "it was the family?", "bad"), ("s", "eaten on the sofa", "ok"), ("o", "nobody from outside", "ok"), ("d", "the dog?", "bad")],
             edges=[("t", "c"), ("t", "f"), ("t", "s"), ("f", "o"), ("f", "d")], text=15), "one fact is missing, and the proof falls"),
        step("From the facts to new facts", "What to remember",
             """To sum up. Facts are what you know, and rules say what follows from them. Forwards, you apply rules until nothing new comes out. Backwards, you begin with a question, and look for the facts that prove it. Every answer comes with a reason, and that is a great strength. But a rule works in one direction only. What cannot be proved is not false. And if one fact is missing, the whole proof may fall.""", case({"f": "cold", "m": "hi", "t": "ok"}), "facts, rules, conclusions"),
    ]
