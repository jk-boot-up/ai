"""The story of a burnt cake and a walk back through the kitchen."""

from course import bars, flow, step

TITLE = "Backpropagation"
SUBTITLE = "The cake is too dark. Who is to blame, and by how much? Walk back through the kitchen, and ask everybody once."
ABOUT = """
This is the most important idea of the whole course. A network has made a mistake. Which of its million weights should change, in which direction, and how much?

You could try each weight one by one, and it would take for ever. Backpropagation finds all the answers in a single walk backwards. Every network that you have ever heard of was trained like this.
"""
WORDS = [("forward pass", "the numbers go from the input to the answer"), ("loss", "how wrong the answer is, as one number"), ("backward pass", "the blame goes from the answer back to every weight"), ("chain rule", "along a chain, slopes are multiplied"), ("gradient", "all slopes together"), ("training", "forwards, backwards, a small step, and again")]
CODE = ["forward", "loss", "backward", "by_trying", "learn"]
CASES = [("Time for all slopes, w weights", "O(w): one walk back", "O(w)", "O(w)"), ("Time by trying each weight", "O(w²)", "O(w²)", "O(w²)"), ("Space", "O(w + hidden numbers)", "the same", "every hidden number must be kept until the way back"), ("Learning, r rounds", "O(r · w · n)", "O(r · w · n)", "it can get stuck, or never begin")]
MISTAKES = [("A sign or a table turned the wrong way round", "Compare with trying it out, on a tiny network. The two must agree."), ("Changing the weights while the blame is still on its way", "First all slopes, then all steps"), ("All weights equal at the beginning", "Then all hidden neurons get the same blame, and stay the same for ever")]
USE = ["Always, if something is learned and everything in it is smooth"]
AVOID = ["Writing it by hand for large networks: the next project does it automatically"]
EXERCISES = [("Dough 4 times heat 3 is 12. How much darker does one more dough make the cake?", "3, as much as the heat."), ("A weight has a slope of -0.2. Should it grow or shrink?", "Grow, because then the mistake becomes smaller."), ("Why must the hidden numbers be kept?", "On the way back, the slope of each bend depends on them.")]
SOURCES = ["Rumelhart, Hinton and Williams, *Learning Representations by Back-propagating Errors*, 1986; Linnainmaa, 1970."]
HERO = 1


def steps():
    return [
        step("A cake with three cooks", "The cake is too dark",
             """Three cooks bake a cake. The first one takes two cups of flour and makes four cups of dough out of it. The next puts it into the oven, with heat number three. In the end, the cake is twelve dark. But the guests wanted ten! So it is two too dark. Now everybody asks: whose fault was it? Was there too much flour, or was the oven too hot? And above all, who has to change what, and by how much? It is just the same in a network. Many weights work one after another, and in the end, the answer is
             wrong.""", flow(("flour: 2", "cold"), ("dough: 4", None), ("heat: 3", "cold"), ("dark: 12", "bad"), box_w=135), "wanted was ten, so it is two too dark"),
        step("A cake with three cooks", "Walk back through the kitchen",
             """We walk back through the kitchen, from the end to the beginning. First to the oven. If the heat is one higher, the cake becomes four darker, because there are four cups of dough. If there is one more dough, it becomes three darker, because of the heat. Now one step further back, to the flour. One more flour makes two more dough. And each dough makes the cake three darker. Two times three is six. We did not have to bake the cake again. We only multiplied along the
             way.""", flow(("flour: 6", "bad"), ("dough: 3", "hi"), ("dark: 1", "cold"), back="walk back, and multiply", box_w=150), "one more flour makes it six darker"),
        step("Blame for every weight", "Every weight gets its blame",
             """In a network, it is the same, only with more cooks. The numbers walk forwards to the answer. The answer is a bit too high. This mistake walks back. Each neuron in the middle gets blame, as much as its weight has carried forward. Then it passes the blame on to the weights before it. In the end, each weight knows its own share: plus zero point zero zero four, minus zero point zero two. Is that right? We checked it. We moved each weight a tiny bit, and looked at what happens. Both ways agree to the sixth digit.""",
             flow(("inputs", "cold"), ("hidden neurons", "hi"), ("answer", "ok"), back="the blame walks back", box_w=160), "numbers walk forwards, blame walks back"),
        step("One walk back is enough", "Why this is so great",
             """Why don't we simply try every weight? Because it takes for ever. For each weight, you have to send everything through the network twice, once with a little more, and once with a little less. With a million weights, that makes two million walks, for one single small step of learning. With the blame that walks back, it is one walk forwards, and one back. That is all, no matter how many weights there are! Without this trick, there would be no speech recognition, no image programs, and no language
             models.""", bars([("trying, 13 weights", 26, None, "26 walks"), ("trying, 10,000", 90, "hi", "20,000 walks"), ("trying, 1,000,000", 260, "bad", "2,000,000 walks"), ("walking back, always", 2, "ok", "2 walks")], w=210), "two walks, for any number of weights"),
        step("The light with two switches", "The network solves the puzzle",
             """Now we let the network learn by itself. Do you remember the light with the two switches? We begin with random weights. Forwards, look at the mistake, walk back with the blame, and move every weight a tiny step against its blame. Then again. At the start, the surprise is zero point seven five, which is worse than guessing. After a hundred rounds, it is half of that. After two thousand, it is almost zero. The answers are zero, one, one, zero. Nobody has set a weight by hand. It found the solution
             alone!""", bars([("at the start", .75, "bad", "0.75"), ("after 100 rounds", .38, "hi", "0.38"), ("after 2,000 rounds", .003, "ok", "0.003")], w=290, top=.8, title="how surprised it is by the truth"), "forwards, backwards, and a small step"),
        step("Two villages along a river", "More neurons, more bends",
             """And it can do more than switches. Do you remember the two villages along the bent river? With one single hidden neuron, the network is right for ninety percent of the new houses. More is not possible with a straight line. With three hidden neurons, the border can already bend, and it is right for ninety-eight percent. With sixteen, it is ninety-nine. We did not have to tell it that the river is bent. We did not have to invent any new columns. The hidden neurons have found the right view by
             themselves.""", bars([("1 hidden neuron", 90, None, "90%"), ("3 hidden neurons", 98, "ok", "98%"), ("16 hidden neurons", 99, "ok", "99%")], w=300, top=100), "it finds out by itself how to bend"),
        step("A cake with three cooks", "What to remember",
             """To sum up. To learn, a network must know which weight is to blame for a mistake, and by how much. For that, the mistake walks back from the answer to the beginning. Along the way, the slopes are multiplied, and each weight gets its share. One walk back is enough for all of them, even for a billion weights. Then every weight takes a small step against its blame. Forwards, backwards, a small step, and again. Remember this rhythm. Everything that comes from now on learns like
             that.""", flow(("forwards", "cold"), ("how wrong?", "bad"), ("a small step", "ok"), back="the blame walks back, again and again", box_w=160), "the heartbeat of all networks"),
    ]
