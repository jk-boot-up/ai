"""The story of a lemonade stand and numbers with a memory."""

from course import bars, flow, step

TITLE = "Automatic Gradients"
SUBTITLE = "Give every number a memory, and it can tell you by itself what would change if it were a little larger."
ABOUT = """
Walking back with the blame is a fine idea, but nobody wants to write it again for each new network. So we teach the numbers to do it themselves.

Each number remembers what it was made from. When the result is known, you say one word, and the slopes run back through everything. The whole engine has about a hundred lines, and the great libraries work in exactly the same way.
"""
WORDS = [("computation graph", "the memory: which number was made from which"), ("autograd", "short for automatic gradients"), ("slope, or gradient", "how much the result changes if this number grows a little"), ("local rule", "each kind of sum knows only its own small rule"), ("topological order", "nobody sends the blame on before all their own blame has arrived")]
CODE = ["Number", "neuron"]
CASES = [("Time forwards, n small sums", "O(n)", "O(n)", "O(n)"), ("Time backwards", "O(n)", "O(n)", "O(n)"), ("Space", "O(n)", "O(n): every number is remembered", "O(n)")]
MISTAKES = [("Overwriting the slope when a number is used twice", "Add the shares. Both ways count."), ("Forgetting to set the slopes back to zero", "Otherwise the last round is still inside"), ("Sending blame on too early", "First wait for everybody who used the number")]
USE = ["To understand what the libraries do", "Small formulas whose slopes you do not want to work out by hand"]
AVOID = ["Real training: each single number is an object here, and that is thousands of times slower than whole tables"]
EXERCISES = [("y = x · x · x. What does the engine say for x = 2?", "12, because 4 comes back along each of three ways."), ("What does the rule for division look like?", "It needs none of its own: a / b is a · b⁻¹."), ("Add a new bend: below zero becomes zero. What is its rule?", "Pass the slope on if the number is above zero, otherwise pass on nothing.")]
SOURCES = ["Wengert, 1964; Karpathy, *micrograd*, 2020, is the model for this small form."]
HERO = 1


def stand(slopes=False):
    return dict(type="tree", size=15, nodes=[("p", "profit 35.2" if not slopes else "profit: 1", "ok"), ("g", "32 guests" if not slopes else "guests: 1.1", "hi"), ("m", "1.1 on each" if not slopes else "on each: 32", "hi"), ("a", "price 2" if not slopes else "price: -11", "cold"), ("b", "lemons 3" if not slopes else "lemons: 4.4", "cold"), ("c", "price 2" if not slopes else "price: 32", "cold"), ("d", "lemons 3" if not slopes else "lemons: -9.6", "cold")], edges=[("p", "g"), ("p", "m"), ("g", "a"), ("g", "b"), ("m", "c"), ("m", "d")])


def steps():
    return [
        step("A lemonade stand", "A lemonade stand",
             """Two children sell lemonade. A cup costs two, and there are three lemons in each jug. If it is expensive, fewer people come. If it tastes of lemon, more people come. But lemons cost money, too. Today they have earned thirty-five. In the evening, they ask themselves: should we raise the price? Should we use more lemons? For each of the two things, they want to know one simple number. How much more would we earn if it were a little higher? That is exactly the question of a network about each of its
             weights.""", flow(("price and lemons", "cold"), ("guests, and gain on each", "hi"), ("profit: 35", "ok"), box_w=190), "what should we change?"),
        step("A number with a memory", "A number with a memory",
             """Now we do something unusual. We build numbers that have a memory. When two of them are multiplied, a new number is made, and it remembers: I was made by multiplying these two. The profit remembers that it is thirty-two guests times one point one for each. The guests remember that they were made from the price and the lemons. So behind the profit, there is a whole family tree. We did not have to draw it. It grew by itself while we were calculating, as if by the
             way.""", stand(), "every number knows where it comes from"),
        step("Ask all of them at once", "Ask all of them at once",
             """And now we say a single word to the profit: back! It asks its two parents, and each of them asks its own. Everybody only knows a tiny rule. Whoever was multiplied says: my slope is the value of the other one. Whoever was added simply passes it on. At the end stand the price and the lemons, and they know their answer. One more on the price brings twenty-one. One more lemon costs five. We try it out with a price of two point zero one, and the profit really rises by about zero point two
             one.""", stand(True), "the slopes run down the family tree"),
        step("A number that is used twice", "Used twice",
             """There is one thing where nearly everybody makes a mistake. The price is used twice: it keeps people away, and it also raises the gain on each cup. So two answers come back to it, minus eleven and plus thirty-two. They must be added, and that makes twenty-one. If the later one simply overwrote the first, the answer would be wrong. And nobody may answer too early. First, everybody waits until all the shares have arrived. Only then do they pass it
             on.""", bars([("keeps guests away", -11, "bad", "-11"), ("more for each cup", 32, "ok", "+32"), ("together", 21, "hi", "+21")], w=270), "both ways count, so add them"),
        step("Walk uphill", "Walk uphill",
             """With these slopes, the children can improve their stand. A small step in the direction in which the profit rises, then ask again, and take another step. After ten steps, they earn forty-six. After fifty, almost fifty. In the end, the price is four point one, with six lemons in the jug, and more do not fit in. The profit is fifty-three, one half more than at the start. If a network learns, it does the same thing, only downhill, because its mistake should become
             smaller.""", bars([("at the start", 35.2, None, "35.2"), ("after 10 steps", 46.4, "hi", "46.4"), ("after 50 steps", 49.8, "hi", "49.8"), ("after 300 steps", 52.9, "ok", "52.9")], w=300, title="profit"), "ask, take a small step, and ask again"),
        step("A network learns with it", "A network, for free",
             """Now the reward for all our work. We build a small network out of these numbers, for the light with two switches. It has thirteen weights. We only write down how the answer is calculated forwards. We do not write a single line about walking back. The numbers do that by themselves! After four hundred rounds, the mistake has fallen from almost four to nearly zero. Behind each round, there are one hundred and sixty-six small numbers, and all of them know what they have to
             do.""", bars([("at the start", 3.782, "bad", "3.78"), ("after 50 rounds", .118, "hi", "0.12"), ("after 400 rounds", .007, "ok", "0.01")], w=300, title="mistake"), "only the way forwards was written down"),
        step("Ask all of them at once", "What to remember",
             """To sum up. Every number remembers what it was made from. When the result is there, the slopes run back through this memory. Each kind of sum has its own tiny rule, and together they handle any formula, no matter how large it is. If a number is used twice, its shares are added. From now on, you only have to say how something is calculated forwards. The way back comes for free. All large libraries are built around this idea, only with whole tables in place of single
             numbers.""", flow(("calculate forwards", "cold"), ("numbers remember", "hi"), ("slopes come for free", "ok"), box_w=180), "say how, and the slopes come for free"),
    ]
