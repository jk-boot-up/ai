"""The story of a training and a power cut."""

from course import bars, flow, step

TITLE = "Training Loop with PyTorch"
SUBTITLE = "Five lines for each handful, and a power cut in the middle. The training goes on as if nothing had happened."
ABOUT = """
With PyTorch, the loop is five lines long. Around it are the things that you need in daily life: somebody who deals the cards, a place to store everything, and a table of the mistakes.

Large trainings run for weeks, and something always breaks. So you learn to stop, to store, and to go on exactly where you were.
"""
WORDS = [("DataLoader", "mixes the examples and deals them in handfuls"), ("module", "a network, or a part of one, that knows its weights"), ("checkpoint", "everything that is needed to go on later"), ("state dict", "all weights with their names"), ("confusion matrix", "how often each digit was read as which"), ("`train()` and `eval()`", "the switch between learning and exam")]
CODE = ["Reader", "Trainer", "examine", "loaders"]
CASES = [("Time for one round, n examples, w weights", "O(n · w)", "O(n · w)", "O(n · w)"), ("Size of a stored training", "O(w)", "O(w): the optimiser needs twice as much as the weights", "O(w)"), ("Work lost in a power cut", "nothing", "half the time since the last store", "all, if nothing was stored")]
MISTAKES = [("`zero_grad()` is forgotten", "Old slopes pile up. It still learns a little, and that makes it hard to find."), ("Only the weights are stored", "Store the optimiser as well, or it begins again without its memory"), ("Loading a file from strangers", "Use `weights_only=True`. Otherwise a file can run any program on your machine.")]
USE = ["For every training in this course from now on"]
AVOID = ["Storing after every single step: that takes longer than learning"]
EXERCISES = [("Which five lines belong together?", "Clear, forwards with the loss, back, step, and the note about the loss."), ("Why is a stored training three times larger than its weights?", "The optimiser remembers two more numbers for each weight."), ("The surprise while learning is higher than on the watched digits in the first round. Why?", "It is the average over the whole round, and at its beginning the network knew nothing.")]
SOURCES = ["The digits come with scikit-learn: *Optical Recognition of Handwritten Digits*, Alpaydin and Kaynak, 1998, UCI repository, licence CC BY 4.0."]
HERO = 1


def steps():
    return [
        step("The parts", "A well-equipped school",
             """We have trained a network by hand, and it could read digits. Now we get a well-equipped school. There is a helper who mixes the digits and deals them in handfuls of thirty-two. There is a network that knows all its weights by itself, almost nine thousand of them. And there is somebody who takes the steps. You only have to bring them together. That leaves you time for the important questions: is it learning, where does it make mistakes, and what happens if something breaks in the middle of the
             night?""", flow(("dealer", "cold"), ("network", "hi"), ("steps", "ok"), box_w=130), "you only bring the parts together"),
        step("Round after round", "Five lines",
             """The heart of it is five lines, and you should know them by heart. Clear the old slopes. Go forwards, and measure the surprise. Walk back. Take a step. And make a note of how it went. That is done for each handful. After the first round, it already reads eighty-four percent of the watched digits. After the next, ninety-two, and after ten rounds, ninety-six. You will meet these five lines in almost every program for learning, no matter whether it is about pictures, language or
             music.""", flow(("clear", None), ("forwards", "cold"), ("back", "hi"), ("step", "ok"), ("note", None), back="the next handful", box_w=105), "five lines for each handful"),
        step("A power cut", "A power cut",
             """After ten rounds, the light goes out. A power cut! With us, that would be no disaster, because everything takes only seconds. But a large training runs for weeks, and there something always breaks. So everything is stored from time to time. We build a new network, and it reads fourteen percent, as if it had never been to school. Then we load what we have stored, and it is back at ninety-six percent. It goes on with round eleven, as if nothing had
             happened.""", bars([("before the power cut", 96, "ok", "96%"), ("a new network", 14, "bad", "14%"), ("after loading", 96, "ok", "96%")], w=280, top=100), "nothing is lost"),
        step("A power cut", "What must be stored?",
             """What do you have to store? The weights, of course. But that is not enough. The optimiser has a memory, too: how fast it was rolling, and how steep it usually was for each weight. If this is missing, it stumbles at first when it goes on. Then the number of the round, and the notes so far. In our tests, we checked it exactly. One training runs through, and the other is stored in the middle, and loaded again. In the end, all weights are the same, down to the last
             digit.""", flow(("weights", "ok"), ("memory of the steps", "hi"), ("round and notes", "cold"), box_w=175), "the weights alone are not enough"),
        step("The exam", "Where does it go wrong?",
             """In the exam, it reads ninety-six percent correctly. But a single number does not tell you much. So we make a table: in each row is the true digit, and in each column what was read. On the diagonal is everything that was right. Everything beside it is a mistake. The most common one: a five is read as a nine, three times. Now you know where to look. Perhaps the fives were written badly, or there were too few of them. Such a table is often worth more than a better
             network.""", flow(("all mistakes", "bad"), ("which with which?", "hi"), ("5 read as 9", "ok"), box_w=165), "look at which digits are mixed up"),
        step("The forgotten line", "The forgotten line",
             """Finally, a mistake that everybody makes once. Leave out the first of the five lines, the one that clears the old slopes. There is no error message. The program runs, and everything looks normal. But the slopes of all handfuls pile up, and the steps go in the wrong direction. After three rounds, it reads only twenty-two percent, while the careful one is at ninety-two. This is typical for learning machines: they do not crash, they just quietly get bad. So always compare with something that you
             know.""", bars([("all five lines", 92, "ok", "92%"), ("one line forgotten", 22, "bad", "22%")], w=290, top=100, title="after three rounds"), "no error message, just a bad result"),
        step("Round after round", "What to remember",
             """To sum up. With a library, a training has five lines for each handful: clear, forwards, back, step, and make a note. A helper deals the cards. Store everything from time to time, not only the weights, but also the memory of the optimiser. Then you can go on after every power cut. Do not only look at one number, but at which things are mixed up. And if the result is strangely bad without any error message, look first at whether the old slopes were
             cleared.""", flow(("clear", None), ("forwards", "cold"), ("back", "hi"), ("step", "ok"), ("note", None), back="again and again", box_w=105), "five lines, and a safe place for everything"),
    ]
