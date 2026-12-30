"""The story of an assistant that begins with nothing."""

from course import bars, flow, step

TITLE = "A Tiny Assistant from Nothing"
SUBTITLE = "In the beginning, it says a a a a a. A few minutes later, it answers questions that nobody has ever asked it before."
ABOUT = """
Here, you build a complete assistant, from the first letter to the first conversation. Nothing is downloaded, and nothing is ready-made: the pieces of words, the network, the reading, the good manners, and the chat.

Its world is a village with forty people. It is a million times smaller than the famous assistants. But it is made in exactly the same way, step by step, and when you have seen it once on a small scale, you also understand the large ones.
"""
WORDS = [("tokeniser", "cuts texts into pieces that occur often"), ("pretraining", "guessing the next piece, over and over again, all through the library"), ("instruction tuning", "lessons with questions and good answers"), ("mask", "only the answers count, and not the questions"), ("generalising", "being able to do something that never came up in the lessons")]
CODE = ["Tokeniser", "Assistant", "library", "read", "lessons", "tune", "chat", "exam"]
CASES = [("Time for one step of reading, with n pieces and w weights", "O(n · w)", "O(n · w)", "O(n² · w), for very long texts"), ("Time for an answer of m pieces", "O(m · w)", "O(m · w)", "O(m · w)"), ("Space", "O(w)", "O(w)", "O(w)")]
SIZE = "model"
BIGGER = "The famous assistants have a million times more weights, and have read a good part of the internet. For that, thousands of graphics chips work for months. The order of the steps is the same as here."
MISTAKES = [("Only showing it single, shuffled sentences", "Then it does not learn to stay with one person. Whole pages about the same person help."), ("Letting it learn the questions as well", "It is supposed to answer, and not to ask. So only the answers count."), ("Forgetting the strangers", "If it never sees a question that has no answer, it will always make something up")]
USE = ["To understand what is behind the large assistants"]
AVOID = ["For real work. There, you take a ready-made model, and give it your own papers."]
EXERCISES = [("There are 40 people with three facts each. How many facts is that?", "120."), ("Nobody has ever asked about Inga's job in the lessons. How does it know the answer?", "From reading. The lessons only taught it how to answer, and not what."), ("Why does it stop after its answer?", "Every good answer in the lessons ends with a special sign, and it has learned to write that as well.")]
SOURCES = ["Radford and others, *Improving Language Understanding by Generative Pre-Training*, 2018; Ouyang and others, *Training Language Models to Follow Instructions with Human Feedback*, 2022; Allen-Zhu and Li, *Physics of Language Models: Knowledge Storage and Extraction*, 2023."]
HERO = 4


def steps():
    return [
        step("A village and a library", "A village and a library",
             """Let us build an assistant, entirely from nothing. For that, it needs a world. Ours is a village with forty people. Each of them has a job, a pet and a house with a colour. That makes a hundred and twenty facts. About these people, we write a small library, a hundred and fifty thousand letters long. Kira lives in the white house. Kira works as a teacher. The parrot belongs to Anna. The same facts come up again and again, each time in other words. There is not a single question in there. Remember that, because it will be important
             later.""", flow(("40 people", "cold"), ("120 facts", "hi"), ("a small library", "ok"), box_w=135), "a whole world, but without a single question"),
        step("Pieces", "Pieces",
             """The network does not know any letters, only numbers. So we cut the texts into pieces. At the beginning, every letter is a piece of its own. Then we look at which two stand next to each other most often, and join them. The first ones are a space and an H, and then H and E. After a while, whole words come into being, all by themselves. The word house is a single piece now, and so is the name Greta. In the end, there are about three hundred. That is like with small children. First they know the letters, and at some point, they recognise a whole word at a
             glance.""", dict(type="grid", rows=[["T", "he", "house", "of", "Greta", "is", "green"]], cell_w=62, marks={"0,0": "cold", "0,1": "cold", "0,2": "ok", "0,3": "ok", "0,4": "hi", "0,5": "ok", "0,6": "ok"}), "from letters to whole words"),
        step("Reading", "Reading",
             """Now it goes to its first school. There, it has to do only one thing: read, and always guess the next piece. Its network has a quarter of a million weights, and at first, they are all random. If you begin a sentence for it, Greta has a, then it goes on: a a a a a. It is babbling. Then it reads the library, seven hundred times twenty-four small passages. And afterwards? Greta has a dog. The house of Dora is blue. These are proper sentences! Nobody has explained to it what a house is, or a name. It has only guessed, again and
             again.""", bars([("before", 17.1, "bad", "17.1"), ("after reading", .8, "ok", "0.8")], w=270, title="error when guessing"), "from babbling to proper sentences"),
        step("A question", "A question",
             """So let us ask it something. Which animal does Anna have? And what does it say? The house of Gina is blue. That has nothing to do with it! Is it stupid? No. It has never seen a question in its life. It thinks that this is a strange sentence from the library, and simply goes on writing, as it has always done. It is like a scholar who has spent all his life among books. He knows a great deal. But if you speak to him, he mumbles the next line. The knowledge is in there. We only have to teach him how to have a
             conversation.""", flow(("a question", "cold"), ("goes on writing", "bad"), ("no answer", "bad"), box_w=140), "it knows a great deal, but it cannot answer"),
        step("Good manners", "Good manners",
             """That is what the second school is for. We show it questions with good answers. Which animal does Anna have? Anna has a parrot. And it only gets marks for the answers. With some people, however, we did a test. For the last eight, we never asked about their jobs and pets in the lessons. Now we do ask. How many can it answer? All of them! It got the knowledge from reading, and the good manners from the lessons, and it has put the two together. That did not work at first, because it kept mixing people up. Whole pages about the same person were what
             helped.""", bars([("came up in the lessons", 100, "ok", "100%"), ("never asked before", 100, "ok", "100%")], w=240, top=100, title="right"), "the knowledge from reading, and the manners from the lessons"),
        step("A conversation", "A conversation",
             """And now, our first real conversation. What does Inga do? Inga is a baker. Which animal does Jan have? Jan has a horse. Both are right, and nobody had ever asked about them. And what about Kai? Kai does not live in the village. Here, many large assistants would make something up. Ours says: I do not know anybody of that name. It was taught to do that, with questions about a dozen strangers. Kai was not among them. So it has not learned these names by heart, but it has understood that there are people whom it does not
             know.""", dict(type="grid", rows=[["Inga is a baker"], ["Jan has a horse"], ["I do not know anybody ..."]], row_labels=["Inga's job?", "Jan's animal?", "Kai's pet?"], cell_w=190, marks={"0,0": "ok", "1,0": "ok", "2,0": "hi"}), "it answers, and it can also say no"),
        step("Good manners", "What to remember",
             """To sum up. An assistant is made in a few steps. Cut the texts into pieces. Let a network guess the next one, until it knows the language and the world. Then teach it with questions and good answers how to have a conversation, and also how to say that it does not know something. The knowledge comes from reading, and the lessons only open the door. The large assistants are made in just the same way. But they do not know anything about your own company. How do you build a helper that answers with your own papers, and proves what it
             says?""", flow(("pieces", "cold"), ("reading", "hi"), ("good manners", "hi"), ("a conversation", "ok"), box_w=120), "first read, and then learn to answer"),
    ]
