"""The story of an answer and its receipt."""

from course import bars, flow, step

TITLE = "Tracing and Cost"
SUBTITLE = "A visitor asks one question, and gets one answer. But what happened in between, how long did it take, and what did it cost? You need a receipt."
ABOUT = """
Behind one answer, there are often many steps: searching, writing, checking, and writing again. If you only see the bill at the end of the month, you do not know where the money went.

Here, you build a recorder that writes a receipt for each question. With it, you find a few questions that eat up more than half of the money, and put a stop to it.
"""
WORDS = [("trace", "everything that happened for one question"), ("span", "one step in it, with its beginning and end"), ("token", "a piece of a word: this is what models charge for"), ("budget", "a purse for each question"), ("retry", "another attempt, if the last one was not good enough")]
CODE = ["Step", "Step.own", "Step.cost", "Trace", "Trace.step", "model", "answer", "lines", "many"]
CASES = [("Time for writing down one step", "O(1)", "O(1)", "O(1)"), ("Space for a question with s steps", "O(s)", "O(s)", "O(s)"), ("Cost of k attempts, if everything so far is read again", "one attempt", "O(k)", "O(k²)")]
NOTE = "The model is only a stand-in, and the clock is moved by hand, so nothing is paid here. The prices are an example. Look up what your service charges."
MISTAKES = [("Only looking at the average", "A few very expensive questions disappear in it"), ("Repeating without an end", "Every loop needs a largest number of attempts, and a purse"), ("Writing down everything that people say", "A trace can contain private things. Leave them out, or black them out.")]
USE = ["From the first day on which strangers use your program"]
AVOID = ["For a program that calls a model only once, the bill is enough"]
EXERCISES = [("A step reads 1,000 words and writes 100. Reading costs one thousandth of a cent, and writing five. What does it cost?", "1.5 cents."), ("Why does every further attempt cost more than the one before?", "Everything that was tried so far has to be read again."), ("The average is 7.6 cents, and half of the questions cost less than 3. How is that possible?", "A few very expensive ones pull the average up.")]
SOURCES = ["Sigelman and others, *Dapper, a Large-Scale Distributed Systems Tracing Infrastructure*, 2010; the OpenTelemetry documentation about traces."]
HERO = 3


def steps():
    return [
        step("One question", "One question",
             """You are in a restaurant, and order one dish. After a while, it stands on your table. What happened in the kitchen, you do not see. It is the same with a help desk that uses a model. The visitor asks one question, and after less than three seconds, there is one answer. But behind the kitchen door, three things have happened. Somebody searched in the documents. Somebody wrote an answer. And somebody checked whether it was good. Each of these steps took some time, and two of them cost money. How much? As long as nobody writes it down, nobody
             knows.""", flow(("search", "cold"), ("write", "hi"), ("check", "hi"), ("one answer", "ok"), box_w=120), "what happens behind the kitchen door"),
        step("The receipt", "The receipt",
             """So we want a receipt. Whenever a step begins, we note the time. When it ends, we note it again, and also how many words were read and written. If one step takes place inside another one, it is noted below it, a little further to the right. The result can be read like the receipt from a supermarket. Searching cost nothing. Writing took two seconds, and cost almost three cents. Checking cost half a cent. All together, about three cents. And if something goes wrong in the middle, the step is still closed properly. Those receipts are the most interesting
             ones.""", dict(type="grid", rows=[["0.2 s", "0.00"], ["2.1 s", "2.75"], ["0.4 s", "0.53"], ["2.7 s", "3.27"]], row_labels=["search", "write", "check", "together"], col_labels=["time", "cents"], cell_w=100, marks={"1,0": "hi", "1,1": "hi", "3,0": "ok", "3,1": "ok"}), "like a receipt from the supermarket"),
        step("A whole day", "A whole day",
             """Three cents, that sounds harmless. Then comes a whole day with a thousand questions, and the bill is seventy-five euros. Let us check. A thousand times three cents would be thirty euros. So where do the other forty-five come from? Half of the questions really cost less than three cents. But the most expensive single one cost two hundred and sixteen cents. More than two euros, for one answer! If you only look at the average, you get seven and a half cents, and that is a number that fits hardly any question. The average hides the
             culprit.""", bars([("half cost less than", 3, "ok", "3 cents"), ("the average", 7.6, "hi", "7.6 cents"), ("the most expensive", 216, "bad", "216 cents")], w=240), "the average hides the culprit"),
        step("Where does the money go", "Where does the money go?",
             """Now our receipts pay off. We sort them by price. The fifty most expensive questions, that is one in twenty, make up fifty-eight percent of the whole bill! We take the worst one, and read its receipt. It says: write, check, write, check, thirty times. The checker was never satisfied. And each time, everything that had been tried before was read again, so each attempt was more expensive than the last one. The visitor noticed nothing of this, except that they had to wait for a long time. Without the receipt, we would perhaps have bought a cheaper model, and never found the
             reason.""", bars([("50 questions", 58, "bad", "58%"), ("the other 950", 42, "ok", "42%")], w=280, top=100, title="share of the bill"), "one in twenty eats up more than half"),
        step("A purse for each question", "A purse for each question",
             """The remedy is simple. Every question gets a purse. If it is empty, we stop, and say honestly: I cannot answer that, I will put you through to a person. With twenty cents for each question, the day costs forty-two euros in place of seventy-five. Forty-four questions are broken off. These are the ones that would hardly have been solved anyway. With ten cents, we save a little more, and break off seven more. It is like with children at a fair. If everybody gets some pocket money, the evening is still nice, and nobody comes home with empty
             pockets.""", bars([("no limit", 75.51, "bad", "75.51"), ("20 cents each", 42.20, "ok", "42.20"), ("10 cents each", 36.76, "ok", "36.76")], w=270, title="euros a day"), "some pocket money for every question"),
        step("Where does the money go", "What to remember",
             """To sum up. Behind one answer, there are many steps. Write a receipt for each question: which step, how long, how many words, how much money. Do not only look at the average, but sort by price, and read the most expensive receipts. You will often find a loop that never ends. Give each question a purse, and stop when it is empty. And be careful with private things, because a receipt remembers what people have said. In the next version, we use a common format for these receipts, so that finished tools can read
             them.""", flow(("a receipt for each", "cold"), ("read the dearest", "hi"), ("set a limit", "ok"), box_w=150), "the most expensive receipts tell the most"),
    ]
