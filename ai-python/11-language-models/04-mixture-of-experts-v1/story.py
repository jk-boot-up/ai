"""The story of a house with eight experts and one doorman."""

from course import bars, flow, step

TITLE = "Mixture of Experts"
SUBTITLE = "In a hospital, nobody sees all the doctors at once. At the door, somebody decides who is the right one."
ABOUT = """
A larger model knows more, but each answer costs more, because all the weights have to work. Do they really all have to?

A mixture of experts has many specialists, and a doorman who sends each question only to the right ones. Many of today's largest models are built like this. Here, you see it by hand.
"""
WORDS = [("mixture of experts", "many small networks, and only a few are asked"), ("router", "the doorman: decides who is asked"), ("sparse", "most of it rests"), ("load balancing", "making sure that everybody has something to do"), ("top-k routing", "asking the k most suitable ones")]
CODE = ["questions", "House", "House.answer", "House.learn", "House.error"]
CASES = [("Time for one answer, e experts of size w, k asked", "O(e + k · w)", "O(e + k · w)", "O(e + k · w)"), ("Space", "O(e · w)", "O(e · w)", "O(e · w): all of them have to be there"), ("Quality", "everybody has their own topic", "some topics are shared", "a few do everything, and the rest are idle")]
MISTAKES = [("A doorman without supervision", "He always sends people to those who are already good, and the others never learn anything"), ("Asking only one", "Then the doorman does not find out whether another one would have been better"), ("Thinking that it saves memory", "It saves work, but all the experts have to be kept ready")]
USE = ["For very large models that are to answer quickly"]
AVOID = ["Small models, and computers with little memory"]
EXERCISES = [("There are 8 experts with 7 weights each, and 2 are asked. How many expert weights work for one question?", "14 of 56."), ("Why is one single expert so bad here?", "It has only one straight rule, but in each topic, another rule holds."), ("The shares of the two who are asked are 90% and 10%, and they say 5 and 15. What is the answer?", "0.9 · 5 + 0.1 · 15 = 6.")]
SOURCES = ["Jacobs, Jordan, Nowlan and Hinton, *Adaptive Mixtures of Local Experts*, 1991; Shazeer and others, *Outrageously Large Neural Networks*, 2017."]
HERO = 1


def steps():
    return [
        step("Eight topics", "Who should answer?",
             """If your tooth hurts, you go to a dentist. You do not ask all the doctors in the hospital at the same time and then take the average. That would be expensive, and the answer would be strange. But that is just what an ordinary network does. For every question, all of its weights have to work, whether it is about poems or about chemistry. We take a small world with eight topics, and in each one, another rule holds. Whoever always guesses the average is off by three and a half. Can it be done better, without asking
             everybody?""", flow(("a question", "cold"), ("all doctors at once?", "bad"), ("only the right one!", "ok"), box_w=165), "you do not ask the whole hospital"),
        step("One for everything", "One for everything",
             """First, a single expert has to do everything alone. It tries hard, but it is off by more than three, and that is hardly better than guessing. Why? It has one simple rule. In one topic, a large number means a lot, and in another one, the opposite is true. So it finds a compromise that is wrong everywhere. You may know people who have an opinion on everything. We could give this expert many more weights, of course. But then all of them would have to work for every single question. We would rather have several specialists, each with a simple
             rule.""", bars([("always guess", 3.45, "bad", "3.45"), ("one for everything", 3.07, "bad", "3.07")], w=290, title="how far off"), "a compromise that is wrong everywhere"),
        step("Eight experts, and a doorman", "Eight experts and a doorman",
             """So we build a house with eight experts, and a doorman stands at the entrance. He looks at each question briefly, and sends it to the two who fit best. Their answers are mixed: the one who fits better counts more. All of them begin as beginners, including the doorman. If an answer was good, the expert learns from it, and the doorman remembers whom he should ask next time. In the end, the house is off by only zero point four. That is eight times better than one alone. And each time, only two of eight had to
             work.""", bars([("one for everything", 3.07, "bad", "3.07"), ("eight, two asked", .38, "ok", "0.38")], w=290, title="how far off"), "eight times better, and only two are working"),
        step("Who is asked for what", "Who is asked for what?",
             """Did we assign the topics? No, not at all. We look into the doorman's book. For the first topic, he goes to expert E with seventy-eight percent. For the second, to D with ninety. For the third, to F with ninety-four. So most of them have found a field of their own. Some topics are shared by two. Nobody told them to do that. At first, somebody was a tiny bit better at something by chance. So they were asked more often, learned more, and got even better. That is how specialists come about, among people as
             well.""", dict(type="grid", rows=[["22%", "", "78%", ""], ["3%", "90%", "", ""], ["", "", "", "94%"], ["80%", "11%", "", ""]], row_labels=["a topic", "another", "a third", "a fourth"], col_labels=["expert B", "D", "E", "F"], cell_w=82, marks={"0,2": "ok", "1,1": "ok", "2,3": "ok", "3,0": "ok"}), "each has found a field of its own"),
        step("A lazy doorman", "A lazy doorman",
             """But this can also go wrong. If somebody is good at the beginning, the doorman always goes to them. They learn more and more, and the others sit in their rooms, and never learn anything. Without supervision, on average only about six of eight experts have any work. So we tell the doorman off if he sends everybody to the same ones. After that, all eight are busy, and the house makes fewer mistakes: zero point four, in place of a good half. A good boss makes sure that newcomers get a chance, too. In the end, everybody gains from
             it.""", dict(type="group", items=[bars([("lazy", 5.8, "bad", "5.8"), ("fair", 8, "ok", "8.0")], w=150, top=8, title="experts with work"), bars([("lazy", .54, "bad", "0.54"), ("fair", .39, "ok", "0.39")], w=150, title="how far off")]), "newcomers have to get a chance, too"),
        step("The price", "What does it cost?",
             """What have we gained, and what does it cost? For one question, only two experts and the doorman have to work. The others rest. If you add a hundred more experts, the house knows more, but an answer costs almost the same. That is the great advantage. There is a catch, though. All the experts have to be in the house, because you never know who will be asked next. So the memory has to be large, even if most of it is resting. It saves work, but not space. For a small computer, that is bad
             news.""", dict(type="grid", rows=[["little", "all of it"]], col_labels=["work", "memory"], cell_w=140, marks={"0,0": "ok", "0,1": "bad"}), "it saves work, but not space"),
        step("Eight experts, and a doorman", "What to remember",
             """To sum up. Not everybody has to work on every question. A doorman looks at it, and sends it to the few who fit. In the training, both learn at the same time: the experts their fields, and the doorman whom to ask. Make sure that he is fair, or a few do everything, and the rest are idle. So a model can know very much, and still answer quickly. But all the experts have to be kept in memory. In the next project, we build this house into a transformer, where a new expert may be asked for every
             word.""", flow(("a question", "cold"), ("the doorman", "hi"), ("two of eight", "ok"), box_w=145), "only the right ones have to work"),
    ]
