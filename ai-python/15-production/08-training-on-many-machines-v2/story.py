"""The story of two programs that train one network, until one of them is gone."""

from course import bars, flow, step

TITLE = "Training on Many Machines"
SUBTITLE = "Two real programs learn together, as if they were one. Then one of them disappears without a word. What now?"
ABOUT = """
By hand, we only played at being several workers. Now two real programs are running side by side. They cannot look into each other's memory, and only a library connects them. It is the same library that is used with thousands of graphics chips.

You see that two halves give exactly the same result as one whole. And you make one of the programs disappear in the middle of the work, because with many machines, that happens every day.
"""
WORDS = [("process", "a running program with its own memory"), ("rank", "the number of a program in the crew"), ("all-reduce", "everybody brings something, and in the end, everybody knows the sum"), ("distributed data parallel", "everybody has the whole model, and a part of the examples"), ("checkpoint", "a saved state from which you can go on")]
CODE = ["alone", "join", "count_off", "train", "start", "result", "apart"]
CASES = [("Time for one round with n examples and k programs", "O(n / k)", "O(n / k), and the talking", "as slow as the slowest one"), ("Numbers that travel in each round, with w weights", "O(w)", "O(w)", "O(w) for each program"), ("Lost work after a fall", "nothing", "half of the rounds between two saves", "all the rounds since the last save")]
NOTE = "Two programs on one computer are not faster here, because the network is tiny. The point is that the way of working is the same as with many machines."
BIGGER = "With several graphics chips, only one word changes: the library then talks over another channel, called NCCL. For large models, the machines need very fast connections between them."
MISTAKES = [("Giving everybody the same examples", "Then they all learn the same thing, and nothing is gained. Deal them out like cards."), ("Saving only at the end", "If one of a hundred machines fails after three days, everything is gone"), ("Letting every program save", "They would all write into the same file at the same time. One of them is enough.")]
USE = ["If training on one machine takes too long, or if the examples no longer fit"]
AVOID = ["If one machine is fast enough. Everything becomes more complicated with several."]
EXERCISES = [("A brings 10, and B brings 20. What does each of them know afterwards?", "The sum, 30."), ("There are saves after every 20 rounds, and B disappears in round 50. How many rounds are lost?", "Ten. Both begin again after round 40."), ("Why do both programs have exactly the same weights in the end?", "They began with the same ones, and in each round, both took the same step.")]
SOURCES = ["Li and others, *PyTorch Distributed: Experiences on Accelerating Data Parallel Training*, 2020; Goyal and others, *Accurate, Large Minibatch SGD*, 2017."]
HERO = 1


def steps():
    return [
        step("Two programs meet", "Two programs meet",
             """Two programs start on the same computer. They are like two people in two rooms without a window. Neither knows what the other one is thinking. So they agree on a meeting point, say their number, and wait until everybody is there. Then they do the smallest exercise in the world. Program A brings the number ten, and program B brings twenty. They put them together, and afterwards, both of them know the sum: thirty. That sounds ridiculously simple. But with this one trick, the largest models in the world are trained. Everybody brings something, and everybody takes the sum back
             home.""", flow(("A: 10", "cold"), ("B: 20", "cold"), ("both know: 30", "ok"), box_w=135), "everybody brings something, and everybody knows the sum"),
        step("Train together", "Train together",
             """Now they train a small network together. Both have the whole network, and both begin with the same weights. The five hundred and twelve examples are dealt out like cards: one for you, one for me. Each of them works through its own half, and finds out how the weights should change. Before they take the step, the library puts both opinions together, just like the ten and the twenty. So both take exactly the same step. After sixty rounds, we compare all five thousand weights. There is not the slightest difference. They have never seen each other's examples, and still know the same
             things.""", flow(("half the examples each", "cold"), ("put the opinions together", "hi"), ("the same step", "ok"), back="sixty rounds", box_w=160), "different examples, and the same step"),
        step("The same as alone", "The same as alone",
             """Is something lost through sharing? To find out, we let one single program learn with all the examples. Its error in the end is zero point four one nine. And that of the two together? Zero point four one nine. The weights differ by less than a hundred-thousandth, and that is only from rounding. So you do not get a worse network if you share the work. You only get it sooner, if the network is large enough. With our tiny one, it is not worth it. They would spend more time talking than calculating. You know that from meetings about small
             things.""", bars([("alone", .419, "ok", "0.419"), ("two together", .419, "ok", "0.419"), ("before", 1.534, "bad", "1.534")], w=270, title="error"), "shared, and nothing is lost"),
        step("One of them disappears", "One of them disappears",
             """And now we do something mean. In round fifty, program B simply disappears. No goodbye, no message, as if somebody had pulled out the plug. What does A do? It waits for the opinion of B, which will never come. Without it, there is no sum, and no next step. So the whole training breaks off, although A is perfectly healthy. With two programs, that is rare. But if ten thousand chips work together for weeks, one of them fails nearly every day. The larger the crew, the more certain it is that somebody will be
             missing.""", flow(("A waits", "hi"), ("B is gone", "bad"), ("everything stops", "bad"), box_w=140), "one is missing, and all of them stand still"),
        step("Go on from the last save", "Go on from the last save",
             """Fortunately, we thought ahead. After every twenty rounds, program A wrote the weights into a file, like a save in a computer game. That is all that is left now. We start both of them again. They find the file, and see: the last save was after round forty. So they go on from there. Ten rounds were in vain, but not forty. In the end, the error is zero point four one nine again, just as if nothing had happened. How often should you save? Often enough that a loss does not hurt, and not so often that you do nothing but
             save.""", bars([("saved", 40, "ok", "round 40"), ("gone", 50, "bad", "round 50"), ("finished", 60, "ok", "round 60")], w=270, top=60), "a save, as in a computer game"),
        step("Train together", "What to remember",
             """To sum up. Several programs can train one network together. Each has the whole network, and its own part of the examples. After every round, a library puts together what they have learned, and all of them take the same step. The result is the same as with a single one. But the crew is only as reliable as its weakest member, so save regularly, and be able to go on from there. The same few lines work on two processes, and on thousands of chips. In the end, you have a very big model. And then the next question comes: how do a thousand people use it at the same
             time?""", flow(("deal out the examples", "cold"), ("add up", "hi"), ("save regularly", "ok"), box_w=155), "add up, take the same step, and save"),
    ]
