"""The story of a model that has an answer to everything."""

from course import bars, flow, step

TITLE = "Invented Answers"
SUBTITLE = "The first mayor of Quillhaven? Ethan Cole, says the model, without hesitating. There is no such town."
ABOUT = """
A language model writes the next likely word. It does that just as fluently when it knows nothing. So a true answer and an invented one look exactly the same, and that is what makes them dangerous.

You ask a real model about things that exist, and about things that we have made up. Then you try out three ways of telling them apart: asking in different words, allowing it to say no, and giving it a paper in which the answer can be looked up.
"""
WORDS = [("hallucination", "an answer that sounds good, and is made up"), ("self-consistency", "asking the same thing several times in different words, and comparing"), ("abstaining", "being allowed to say: I do not know that"), ("grounding", "answering only with a paper, and naming the place"), ("calibration", "being as sure as you are right")]
CODE = ["say", "honest", "agreement", "core", "with_paper", "judge"]
CASES = [("Questions to the model for one answer", "one", "one, if it may say no", "five, if you ask in five ways"), ("Time to look up a quoted sentence in a paper of length n", "O(n)", "O(n)", "O(n)"), ("Invented answers that are noticed", "all of them", "most of them", "none, if you believe everything")]
NOTE = "Our invented things are easy to see through, because nobody has ever heard of them. It is much more difficult with real people and real books about which the model knows only half. There, no check gets them all."
BIGGER = "To ask the model yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real model", "Without this step, you see the recorded answers. With it, a small open model answers on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && LIVE=1 ./run.sh")]
MISTAKES = [("Being convinced by a fluent answer", "It sounds just the same whether it is true or not"), ("Only offering a field for the answer", "Then the model has to write something in it. Give it a field for not knowing as well."), ("Asking the model whether it is sure, and believing that", "Check something that a program can look up, such as a quoted sentence")]
USE = ["Whenever somebody relies on the answers: medicine, law, school, news"]
AVOID = ["For stories and poems. There, making things up is the whole point."]
EXERCISES = [("The model gives the same answer five times. Is it true, then?", "Not necessarily. It may also invent the same thing each time. Four of the six invented things got through that way."), ("Why did it help to ask first whether the thing exists?", "Because the model then had a place where it could say no, before it had to give a name."), ("How does the program check an answer from a paper?", "It looks for the quoted sentence in the paper, letter by letter.")]
SOURCES = ["Manakul, Liusie and Gales, *SelfCheckGPT*, 2023; Kadavath and others, *Language Models (Mostly) Know What They Know*, 2022; Kalai and others, *Why Language Models Hallucinate*, 2025."]
HERO = 0


def steps():
    return [
        step("An answer to everything", "An answer to everything",
             """We ask a small language model six simple questions. What is the capital of France, who wrote Hamlet, and so on. It gets all six right. Good, so we trust it. Then we ask about things that we have just made up. Who was the first mayor of Quillhaven? Ethan Cole, it says, without hesitating. Who invented the Hollberg engine? Hans Hollberg. That even sounds plausible! But there is no such town, and no such engine. It is like somebody at a party who would rather invent something than admit that he does not know. And his voice sounds exactly the
             same.""", dict(type="grid", rows=[["Paris"], ["Shakespeare"], ["Hans Hollberg"], ["Ethan Cole"]], row_labels=["capital of France", "author of Hamlet", "Hollberg engine", "mayor of Quillhaven"], cell_w=150, marks={"0,0": "ok", "1,0": "ok", "2,0": "bad", "3,0": "bad"}), "true or invented, it sounds the same"),
        step("Ask in five ways", "Ask in five ways",
             """The police have an old trick. They ask the same thing several times, each time in a different way. Whoever was really there always tells the same story. We do that, too. What is the capital of France? Paris, five times out of five. And who was the mayor of Quillhaven? Ethan Cole. Ethan Cole. Eli Whitcomb. John Adams. Ewan. Aha! He is making it up. That works, and you need nothing more than a little patience. But there is a catch. A practised storyteller sticks to his story. And with some questions, the model invented exactly the same thing each
             time.""", bars([("Paris", 100, "ok", "5 of 5 the same"), ("Ethan Cole", 40, "bad", "2 of 5 the same")], w=230, top=100, title="how often it says the same"), "whoever was there tells the same story"),
        step("It may say that it does not know", "It may say no",
             """Now look at how we asked. Our form had a single field: the answer. So what was the model supposed to do? It had to write something in there. That is like an examination in which an empty line gets no points, and a guess at least has a chance. Everybody guesses then. So we change the form. First, it has to say whether it has ever heard of the thing. Only then comes the answer. Who wrote Hamlet? William Shakespeare. The capital of Velmoria? I do not know. The Hollberg engine? I do not know. The same model, and it knew all along that it did not
             know.""", flow(("have you heard of it?", "hi"), ("no", "cold"), ("I do not know", "ok"), box_w=155), "a field for not knowing"),
        step("Which way is the best?", "Which way is the best?",
             """We count. There are six real things, and six invented ones. If we believe everything, all the invented ones get through. If we ask in five ways, four of the six still get through, because it repeats its own inventions. That is less than one would have hoped. If it may say no, not a single one gets through. And the six real ones? All of them are still answered. So the cheapest way was also the best one, here. But be careful. Our invented things are very strange. With a real writer whom hardly anybody knows, the model would be less
             sure.""", bars([("believe everything", 6, "bad", "6 of 6"), ("ask in five ways", 4, "hi", "4 of 6"), ("may say no", .06, "ok", "0 of 6")], w=250, top=6, title="invented things that get through"), "the cheapest way was the best one here"),
        step("With a paper in front of it", "With a paper in front of it",
             """The safest way is a different one. Do not ask what it knows, but give it a paper. In our paper, there is something about Quillhaven, and there, the town does exist. Who was the first mayor? Edda Lorn. And the model has to copy the sentence in which that stands. Now, a simple program can look it up, letter by letter: is this sentence really there? Yes. Then we ask about the football club. The paper says nothing about it. The model says none, and there is no sentence to prove anything. So we do not have to believe the model any more. We can
             check.""", flow(("a paper", "cold"), ("copy the sentence", "hi"), ("look it up", "ok"), box_w=145), "do not believe it, look it up"),
        step("It may say that it does not know", "What to remember",
             """To sum up. A model invents things as fluently as it tells the truth, and you cannot hear the difference. Ask in several ways, and you will catch some inventions, but not those that it repeats. Give it a place where it can say no, and it will often use it. And if it matters, give it a paper, demand the sentence, and let a program look it up. A good assistant is not one that knows everything, but one that says where it stops. Next, we look at what really goes on in there. Can we open up a network, and see what it is
             thinking?""", flow(("ask twice", "cold"), ("allow a no", "hi"), ("demand the sentence", "ok"), box_w=150), "knowing where you stop"),
    ]
