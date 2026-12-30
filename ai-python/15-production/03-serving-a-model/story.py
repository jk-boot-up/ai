"""The story of a model that moves behind a counter."""

from course import bars, flow, step

TITLE = "Serving a Model"
SUBTITLE = "Your model works, but only on your own computer. Now it gets an address, a doorman, and a deputy, so that anybody can ask it at any time."
ABOUT = """
A trained model is only a file. For other people to use it, somebody has to stand at a counter, take questions, check them, and hand back answers. That is called a service.

Here, you put a small model for rents behind a web address. It is loaded only once, wrong questions are turned away kindly, and a new model takes over without anybody having to wait. Everything runs on your own computer.
"""
WORDS = [("service", "a program that waits for questions and answers them"), ("web address, or endpoint", "where a question has to go"), ("validation", "checking a question before anything is calculated"), ("health check", "the question: are you ready, and who are you?"), ("hot swap", "exchanging the model while the shop stays open")]
CODE = ["train", "Flat", "Service", "Service.load", "build", "Running", "Running.ask"]
CASES = [("Time for one question", "O(1)", "O(1)", "O(1), and the way over the net"), ("Time to start", "O(size of the model), once", "O(size of the model)", "O(size of the model)"), ("Space", "one model", "one model", "two, for a moment, during the exchange")]
NOTE = "The service can only be reached from this computer. If you want to open it to the world, you also need encryption, passwords and a limit for each visitor."
MISTAKES = [("Loading the model for each question", "Then every visitor waits for the loading. Load it once, when the shop opens."), ("Calculating with whatever comes in", "A flat with sixty thousand square metres gives a rent as well, but a silly one. Check first."), ("Not saying which model has answered", "If somebody complains a week later, you need to know which one it was")]
USE = ["As soon as another program or another person is supposed to use your model"]
AVOID = ["If the answers are only needed once a day. Then a simple program that runs at night is enough."]
EXERCISES = [("Why does the new model first have to work out one flat before it is let in?", "So that a broken file is noticed before any customer gets an answer from it."), ("The answer contains the name of the model. What is that good for?", "You can always find out later which model said what."), ("What happens if the service is asked while the model is being exchanged?", "It answers with the old one or with the new one, but never with a mixture of both.")]
SOURCES = ["The documentation of FastAPI; Sculley and others, *Hidden Technical Debt in Machine Learning Systems*, 2015."]
HERO = 0


def steps():
    return [
        step("A model behind an address", "A model behind an address",
             """You have trained a model that knows what a flat should cost. It works perfectly, but only for you. Your friend would like to use it on the phone, and a web page as well. So the model moves behind a counter. It gets an address, and whoever wants to know something sends a small letter there: sixty square metres, second floor, quiet street. The answer comes back at once: six hundred and seventy euros, and the name of the model that worked it out. The phone does not need to know anything about models. It only needs to know the address, and what the letter has to look
             like.""", flow(("60 square metres", "cold"), ("the counter", "hi"), ("670 euros", "ok"), box_w=145), "send a letter, and get an answer"),
        step("Check what comes in", "A doorman checks the letters",
             """But people write all sorts of letters. One says that the flat is large, in place of a number. One forgets the street. And one says sixty thousand square metres. That was probably a slip of the finger. Our model would calculate with that, too, without batting an eyelid, and say that the rent is half a million. So there is a doorman. We have written down what a letter has to look like, and a library checks each one. If something is wrong, the visitor gets it back, with a note that says which field, and why. The model never even gets to see
             it.""", dict(type="grid", rows=[["not a number"], ["street is missing"], ["far too large"]], row_labels=["size: large", "no street", "60,000"], cell_w=165, marks={"0,0": "bad", "1,0": "bad", "2,0": "bad"}), "back to the sender, with a kind note"),
        step("Fifty at once", "Fifty at once",
             """What happens if fifty people come at the same moment? We try it. All fifty get their answer. And now look at the number next to it: the model was loaded one single time, in the morning, when the shop opened. That is the most common mistake of beginners. They load the model anew for each question. With our little one, nobody would notice. With a big one, every visitor would wait for minutes. It is like in a bakery. You do not light the oven when somebody wants a roll. You light it before the first customer comes, and then it stays
             hot.""", bars([("answered", 50, "ok", "50 of 50"), ("model loaded", 1, "hi", "once")], w=270, title="fifty visitors"), "light the oven before the first customer comes"),
        step("A new model, and nobody notices", "A new model takes over",
             """After a while, you have a better model. It also takes the floor and the street into account. How does it get behind the counter? You could close the shop, exchange it, and open up again. But then people are standing outside a locked door. So we put the new file next to it. The old model quietly goes on answering. Only when we give the sign, the new one is loaded, and then they change places in one go. The same flat is now seven hundred and twelve euros, because it is in a quiet street. Nobody had to wait, and nobody got half an
             answer.""", flow(("the old one answers", "dim"), ("the new one is ready", "hi"), ("they change places", "ok"), box_w=160), "in one go, and the shop stays open"),
        step("A broken model stays outside", "A broken model stays outside",
             """And if the new model is broken? That happens faster than you think: a wrong file, or a mistake in the training. We try it with one that says that people get money for living in a flat. Before it is allowed behind the counter, it has to work out one flat as a test. The result is negative, and that cannot be. So it is turned away, and the old one stays where it is. The visitors notice nothing at all. So always build an entrance exam for new models, and always keep the old one until the new one has
             passed.""", flow(("a broken model", "bad"), ("the entrance exam", "hi"), ("the old one stays", "ok"), box_w=155), "no entrance without an exam"),
        step("A model behind an address", "What to remember",
             """To sum up. A model becomes useful for others when it has an address. Load it once, before the first visitor comes. Check every question before you calculate, and say clearly what was wrong. Put the name of the model into each answer. Exchange it in one go, and only after a small exam. All of that is not specific to rents, it is exactly the same with a big language model. Only one thing is different there. An answer about the rent is ready in no time. A long text takes many seconds. What do we do if a hundred people want one at the same
             time?""", flow(("load once", "cold"), ("check", "hi"), ("answer", "ok"), ("exchange", "hi"), box_w=115), "a counter, a doorman, and a deputy"),
    ]
