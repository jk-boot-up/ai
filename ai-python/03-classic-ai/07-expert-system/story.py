"""The story of a car that will not start, and a mechanic in a box."""

from course import bars, flow, step

TITLE = "Expert System"
SUBTITLE = "A car will not start. A program asks a few questions, finds the cause, and says why."
ABOUT = """
In the 1980s, AI meant expert systems: programs that know what an expert knows. Somebody sat down with a mechanic or a doctor, and wrote their knowledge down as rules.

Such a program asks questions, finds the cause, says how sure it is, and gives its reasons. The last point is something that today's huge models find hard. Its weakness is just as clear: it knows only what somebody has written down.
"""
WORDS = [("knowledge base", "all the rules, kept apart from the program that uses them"), ("inference engine", "the program that applies the rules, whatever they are about"), ("certainty factor", "how sure a rule is, from 0 to 1"), ("explanation", "the list of rules that led to the answer")]
CODE = ["Rule", "Mechanic", "together"]
CASES = [("Time, r rules with s signs", "O(r · s)", "O(r · s)", "O(r · s)"), ("Questions asked", "only the ones that matter", "a few", "one for each sign, and never the same one twice"), ("Space", "O(signs)", "O(signs)", "O(signs + rules)"), ("Quality", "the case is in the rules: as good as the expert", "a rare case: a weak hint", "nobody wrote it down: I do not know")]
NOTE = "`together` treats the reasons as if they were independent. They rarely are: a click and dark lamps have the same cause. So take the 96% as \"very sure\", and not as a measured probability."
MISTAKES = [("Knowledge mixed into the program", "Keep the rules in a list. Then the mechanic can change them without a programmer."), ("Adding up how sure two rules are", "80% and 50% are not 130%. Each reason takes a share of the doubt that is left."), ("Hiding that nothing was found", "\"I do not know\" is a good answer. A wild guess is not.")]
USE = ["A small field with clear rules, where reasons matter: machines, taxes, safety"]
AVOID = ["Pictures, speech, or knowledge that nobody can put into words"]
EXERCISES = [("Add a rule for a flat tyre. Why does it not belong here?", "The tyre has nothing to do with starting. A small system stays good because it keeps to its field."), ("Three rules of 50% speak for the same cause. How sure is that?", "87.5%: the doubt is halved three times, to one eighth."), ("The program asks about the lamps first. Who decides that?", "The order of the rules. A good system would ask first for the sign that tells it the most.")]
SOURCES = ["Shortliffe and Buchanan, *A Model of Inexact Reasoning in Medicine*, 1975.", "The rules are made up for this project; do not repair a real car with them."]
HERO = 0


def steps():
    return [
        step("What the mechanic knows", "A mechanic in a box",
             """It is seven in the morning, you are late, and the car does not start. You call a mechanic. He asks two or three questions, and says: it is the battery. How did he know? He has seen it a hundred times. In his head there are rules, like: if the lamps are dark, the battery is flat. In the nineteen eighties, people had an idea. Sit down with the mechanic, ask him for all his rules, and write them into a computer. Then everybody has a mechanic at home. Such a program is
             called an expert system.""", flow(("signs", "cold", "lamps, clicks, smells"), ("rules", "hi", "from the mechanic"), ("cause", "ok", "and what to do")), "his knowledge, written down as rules"),
        step("A cold morning", "A few good questions",
             """Let us try it. The program asks: are the lamps dark? Yes. Do you hear only a click when you turn the key? Yes. Is it very cold outside? Yes. And now it answers: the battery is flat. It is ninety-six percent sure. Charge it, or start with the help of another car. Then comes the best part. It says why. Because the lamps are dark, because it only clicks, and because it is cold. You can check each reason yourself. A doctor or a judge would insist on that.""",
             flow("lamps dark: yes", "only a click: yes", "very cold: yes", ("battery is flat", "ok"), box_w=150), "three answers, one cause, and the reasons"),
        step("Several reasons make it surer", "How sure is it?",
             """The mechanic says: when the lamps are dark, it is the battery in eight of ten cases. When it only clicks, in five of ten. What if both are true? You cannot add them up, because that would be more than certain. Think of it like this. After the dark lamps, a doubt of twenty percent is left. The click takes away half of that doubt. Ten percent are left. The cold takes away a bit more, and four percent are left. So each new reason makes us surer, but we never reach
             more than one hundred.""", bars([("dark lamps", 80, None, "80%"), ("and a click", 90, "hi", "90%"), ("and the cold", 96, "ok", "96%")], w=330, top=100), "each reason takes away a part of the doubt"),
        step("Another car", "Another car, other questions",
             """The next driver has another problem. The lamps are fine, there is no click, and the engine turns, but does not start. Does the gauge show an empty tank? No. Does it smell of fuel? Yes! Then the spark plugs are wet. Wait ten minutes, and try again. The program did not change at all. It is the same small machine, which goes through the rules. The knowledge lies beside it, in a list. That was the great idea: keep what you know apart from how you think.""",
             dict(type="tree", nodes=[("a", "engine turns?", "hi"), ("b", "tank empty?", "hi"), ("x", "look at the battery"), ("c", "no fuel"), ("d", "smells of fuel?", "hi"), ("e", "wet spark plugs", "ok"), ("f", "not known")],
                  edges=[("a", "x", "no"), ("a", "b", "yes"), ("b", "c", "yes"), ("b", "d", "no"), ("d", "e", "yes"), ("d", "f", "no")], text=15), "the same program, another way through the rules"),
        step("Something that nobody wrote down", "What nobody wrote down",
             """Now a third car. The engine turns, the tank is full, and there is no smell. What does the program say? I do not know. That is honest, but it is also the end of its wisdom. In truth, a marten has bitten through a cable. A real mechanic would open the bonnet and see it. The program knows only what somebody wrote down. We can add a rule about martens, and next time it will know. But for every surprise in the world, somebody has to write a rule.""",
             flow("engine turns", "tank is full", "no smell", ("I do not know", "bad"), box_w=140), "no rule fits"),
        step("One more rule", "Why they went out of fashion",
             """Expert systems were a great success, and then a great disappointment. With fifty rules, they worked well. With five thousand, nobody understood them any more. A new rule fixed one case, and broke another. And the worst thing was: experts cannot put everything into words. How do you recognise your grandmother? You just do. Nobody could write a rule for that. So people turned the question round. What if we do not write the rules, but let the computer find them
             in examples? That is machine learning, and it is where this course goes next.""", bars([("50 rules", 50, "ok", "a good helper"), ("5,000 rules", 300, "bad", "nobody understands it")], w=300), "knowledge that is written by hand does not grow well"),
        step("A cold morning", "What to remember",
             """To sum up. An expert system holds the knowledge of a person as rules. It asks questions, finds the cause, says how sure it is, and gives its reasons. The knowledge is kept apart from the program, so it can grow without new code. Several reasons make an answer surer, but never more than certain. And its limit is simple: it knows only what somebody has written down. Where good rules exist and reasons matter, it is still a good choice today.""",
             flow(("signs", "cold"), ("rules", "hi"), ("cause and reasons", "ok")), "rules in, reasons out"),
    ]
