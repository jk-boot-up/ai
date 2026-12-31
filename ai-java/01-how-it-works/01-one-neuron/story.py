"""The story of a café that wants to know who will come back."""

from course import bars, flow, step

TITLE = "One Neuron in Java"
SUBTITLE = "A café wants to know which guests will come back. The smallest part of every AI finds it out in a few lines of Java."
ABOUT = """
Every AI of today is made of one small part, copied billions of times. It weighs a few numbers, adds them up, and says how likely a yes is.

Here is this part as a plain Java class, without any library. It learns from twelve guests of a café, by taking one small step against each mistake.
"""
WORDS = [("neuron", "weighs its inputs, adds them up, and turns the sum into a chance"), ("weight", "how much an input counts, and in which direction"), ("bias", "what the neuron says when all inputs are zero"),
         ("training", "changing the weights a little after each mistake, many times"), ("surprise, or loss", "how wrong the chances were, as one number that should become small")]
CODE = ["Neuron.predict", "Neuron.correct"]
CASES = [("Time to learn, n guests, k inputs, r rounds", "O(n · k), if one round is enough", "O(n · k · r)", "never perfect, if two equal guests did different things"), ("Time for one answer", "O(k)", "O(k)", "O(k)"),
         ("Space", "O(k)", "O(k)", "O(k)"), ("Quality on these twelve", "12 right", "11 right, after ten rounds", "6 right, before learning: a coin")]
NOTE = "The simple rival is a coin, or a rule that somebody guesses. The neuron has to beat both, and on new guests, not only on those that it has seen."
MISTAKES = [("Giving it numbers of very different sizes", "Bring them to a similar size first. Here, visits are divided by ten"), ("Believing the hundred percent", "With twelve examples, nobody can be so sure. More data and fewer rounds make it more modest"),
            ("Steps that are too large", "The weights jump back and forth. Try a smaller rate")]
USE = ["Yes or no questions about a few numbers, when you also want to know why"]
AVOID = ["Anything where two inputs only count together: that needs a small network", "Pictures and texts"]
EXERCISES = [("What does the neuron say to a guest with no visits and no complaint?", "Only the bias is left: minus 8.5. That is a chance of almost zero."), ("Why does the weight of the complaint not move in the first step?", "Ana did not complain. Her input is zero, and whatever is multiplied by zero has no share in the mistake."),
             ("Train with only ten rounds. What happens to Mia's hundred percent?", "It becomes smaller. The weights had less time to grow, so the neuron is less sure.")]
SOURCES = ["The guests are invented. The method is logistic regression, trained one example at a time."]
HERO = 1


def neuron(marks, out, labels):
    return dict(type="tree", nodes=[("n", "add up: how likely?", out), ("a", labels[0], marks[0]), ("b", labels[1], marks[1]), ("c", labels[2], marks[2])], edges=[("n", "a"), ("n", "b"), ("n", "c")])


def steps():
    return [
        step("Twelve guests", "Who will come back?",
             """You own a small café. Some guests come again and again, and others you never see a second time. You would like to know early who is about to stay away, so that you can do something nice for them. In your notebook are twelve guests. For each one, you wrote down two things: how often they came last month, and whether they complained. And later you added what happened. Cleo complained, and still came back. Jule came just as often as Kai, complained, and was gone. There seems to be a rule in there. Let us have it found by a machine.""",
             dict(type="grid", rows=[["9 visits", "no", "came back"], ["7 visits", "yes", "came back"], ["6 visits", "yes", "stayed away"], ["2 visits", "no", "stayed away"]], row_labels=["Ana", "Cleo", "Jule", "Lea"], col_labels=["last month", "complained", "then"], marks={"0,2": "ok", "1,2": "ok", "2,2": "bad", "3,2": "bad"}), "four of the twelve"),
        step("Before learning", "A neuron that knows nothing",
             """The machine is a single neuron. It takes the two numbers, multiplies each by a weight, and adds them up. Then it adds one more number, the bias, which is its general mood. The sum is squeezed into a chance between zero and one hundred percent. In Java, this is one short loop. At the start, all weights are zero. So the neuron says fifty percent to everybody, to Ana with her nine visits, and to Ben with his single one. It is right for six of the twelve. A coin would do just as well.""",
             neuron((None, None, None), "hi", ("visits: 0", "complaint: 0", "bias: 0")), "all weights are zero: fifty percent for everybody"),
        step("One small step", "Learning from one mistake",
             """Now it learns. We show it Ana. The neuron says fifty percent, but she did come back. So fifty percent were missing. We push every weight a little in the right direction, and the push is larger, the larger the input was. Her visits get more weight. The bias goes up as well. And the complaint? Ana did not complain, so this weight had no part in the mistake, and it stays where it is. Ask again, and the neuron now says sixty-one percent for Ana. That is all that learning is. A small step against the mistake.""",
             bars([("before", 50, "hi", "50%"), ("after", 61, "ok", "61%")], w=300, title="chance that Ana comes back"), "one small step, and it is a little less wrong"),
        step("Many small steps", "Again and again",
             """One guest is not enough. So the program walks through all twelve, again and again, and takes a small step each time. After one round, the neuron is right for ten of them. After ten rounds, eleven. After a hundred rounds, it knows all twelve. There is a finer measure than counting: how surprised is the neuron by the truth? A coin would have a surprise of about zero point seven. After a hundred rounds, it has fallen to zero point one seven. Big models are watched in just the same way, only with many more guests.""",
             bars([("1 round", 59, "bad", "0.59"), ("10 rounds", 36, "hi", "0.36"), ("100 rounds", 17, "ok", "0.17"), ("1000 rounds", 6, "ok", "0.06")], w=300, title="surprise"), "the surprise becomes smaller and smaller"),
        step("What it has learned", "Reading its mind",
             """A neuron this small has no secrets. You can read what it has learned. Every visit speaks for coming back, and a complaint speaks against it. How much? A complaint weighs about as much as four visits. So a guest who complained needs four visits more than others before the neuron believes in them. Nobody told it that. It is in the notebook, and the small steps have brought it out. In a big model with billions of weights, nobody can simply read this any more.""",
             neuron(("ok", "bad", "bad"), "hi", ("a visit: +3.3", "a complaint: -13.4", "bias: -8.5")), "one complaint outweighs four visits"),
        step("New guests", "Guests it has never met",
             """The real test are guests that it has never seen. Mia came seven times and was happy: one hundred percent. Noah came five times, but he complained: one percent. You should talk to him, today! Olga came three times: eighty-two percent. But be careful. Can anybody be one hundred percent sure after only twelve guests? Of course not. The neuron went through the same twelve a thousand times, and became more and more certain of itself. This is worth remembering. A model that sounds very sure is not always right.""",
             bars([("Mia", 100, "ok", "100%"), ("Noah", 1, "bad", "1%"), ("Olga", 82, "ok", "82%")], w=300, title="comes back"), "useful, but far too sure of itself"),
        step("What it has learned", "What to remember",
             """To sum up. A neuron weighs its inputs, adds them up, and gives you a chance. It starts with zeros, and knows nothing. It learns by taking one small step against each mistake, many times over. In Java, that is a loop and a little multiplication, and no library is needed. Its weights show what counts, and in which direction. And its certainty grows with practice, even if there is too little to learn from. But what if two things only matter together? Then one neuron is lost, and it needs company.""",
             flow(("weigh", "cold"), ("add up", "hi"), ("a chance", "ok"), back="a small step against the mistake"), "weigh, add up, correct, and again"),
    ]
