"""The story of a model that knows everything, and answers nothing."""

from course import bars, flow, step

TITLE = "Instruction Tuning"
SUBTITLE = "After reading, a model knows a lot. But if you ask it something, it just goes on chatting. It has to learn what a question is."
ABOUT = """
A freshly trained language model does only one thing: it goes on with a text. If you ask it a question, you may get another question back.

So a second, much shorter training follows. It gets examples of questions and good answers. Here, you see how thirty examples turn a chatterbox into something that answers, even about people it was never asked about.
"""
WORDS = [("base model", "a model that only goes on with texts"), ("instruction tuning", "a short training with questions and good answers"), ("supervised fine-tuning", "another name for it"), ("loss masking", "only the answer is graded, and not the question"), ("chat template", "fixed signs that show where a question ends and an answer begins"), ("generalisation", "it also works for questions that it has never seen")]
CODE = ["books", "lessons", "Model", "read", "teach", "go_on", "right"]
CASES = [("Time for the lessons, s steps, w weights", "O(s · w)", "O(s · w)", "O(s · w)"), ("Examples needed", "a few dozen, if it already knows everything", "a few thousand good ones", "no number helps, if it lacks the knowledge"), ("Space", "O(w)", "O(w)", "O(w)")]
SIZE = "model"
BIGGER = "For a model with 7 billion weights, one graphics chip with 24 GB is enough, if you only train a small add-on."
MISTAKES = [("Grading the question as well", "It would then learn to ask, and not to answer"), ("Teaching new facts in this way", "It then learns to claim things that it does not know. Facts belong in the reading."), ("Many bad examples", "A thousand good ones are better than a hundred thousand sloppy ones"), ("Changing the signs later", "In use, a question has to look exactly as in the lessons")]
USE = ["To turn a base model into an assistant, or to teach it a certain form of answer"]
AVOID = ["To bring in knowledge that changes every day: look it up instead"]
EXERCISES = [("Why is only the answer graded?", "The question comes from people. The model does not have to be able to write it."), ("What does <end> do?", "The model says with it that the answer is finished. Without it, it would go on for ever."), ("Without reading before, 11% are right about new people. Where does that come from?", "From guessing. Each time, there are only six possible answers.")]
SOURCES = ["Wei and others, *Finetuned Language Models are Zero-Shot Learners*, 2022; Ouyang and others, *Training Language Models to Follow Instructions with Human Feedback*, 2022; Zhou and others, *LIMA: Less Is More for Alignment*, 2023."]
HERO = 3


def steps():
    return [
        step("It reads about people", "It reads a lot",
             """First, our small model reads. It is about sixteen people, and there are only plain sentences. Pia lives in Paris. The baker is called Zoe. Leo works as a farmer. There is not a single question among them. It learns as all language models do, by guessing the next word again and again. After that, we test what it knows. We begin sentences about all the people, and let it finish them. Forty-eight out of forty-eight are right. So it knows everything that there is to know about these people. Shall we ask it something,
             then?""", dict(type="grid", rows=[["Pia", "lives in Paris"], ["Zoe", "is the baker"], ["Leo", "is a farmer"]], cell_w=140, marks={"0,1": "ok", "1,1": "ok", "2,1": "ok"}), "it knows everything about everybody"),
        step("It does not answer", "It does not answer",
             """We ask: which pet has Mia? And what does it say? Pia. The snake of Lea is hungry. Excuse me? It simply goes on chatting, as if nothing had happened! Not a single one of our questions gets a right answer. Is it stupid, then? No, it knows the pet very well. But it has never learned what a question is. It only knows one game: how could this text go on? Think of somebody who has read a thousand books, but has never talked to anybody. The knowledge is there. What is missing are the
             manners.""", flow(("a question", "cold"), ("it goes on chatting", "bad"), ("no answer", "bad"), box_w=160), "the knowledge is there, the manners are not"),
        step("Teach it what a question is", "A few lessons",
             """So it gets lessons. We show it thirty examples, about ten of the people. Question: where does Mia live? Answer: Lima. And then a sign that says, finished. That is important, or it would never stop talking. We only grade the answer, and not the question, because it does not have to learn how to ask. In between, it goes on reading a little, so that it does not forget anything. The lessons take only a few seconds. Then we ask again: which pet has Mia? And it says, snake. One word, right, and then it is
             quiet.""", dict(type="grid", rows=[["question: where does Mia live?", "Lima", "end"]], col_labels=["not graded", "graded", "graded"], cell_w=165, marks={"0,0": "dim", "0,1": "ok", "0,2": "ok"}), "only the answer is graded"),
        step("People it was never asked about", "People it was never asked about",
             """Now comes the most beautiful moment. In the lessons, there were only ten people. About the other six, nobody has ever asked it anything. It has only read about them. We ask: where does Uma live? Rome, it says, and that is right. All the questions about the other six are right as well! So it has not simply learned thirty answers by heart. It has understood what a question is. And now it can use everything that it has ever read. A short lesson has opened the door to the whole
             library.""", bars([("in the lessons", 100, "ok", "100%"), ("never in the lessons", 100, "ok", "100%")], w=280, top=100, title="right answers"), "it has understood what a question is"),
        step("Lessons without reading before", "Lessons without reading",
             """Would the lessons be enough on their own, then? We take a new model that has hardly read anything, and give it the same thirty examples. The answers from the lessons are all right, one hundred percent. It has learned them by heart. But for the other people, only eleven percent are right, and that is no more than guessing. It knows the manners, but it has nothing to say. That is an important difference. Knowledge comes from reading, and the lessons only teach how to use it. If you want to bring in new facts through the lessons, the model learns to
             bluff.""", dict(type="grid", rows=[["100%", "100%"], ["100%", "11%"]], row_labels=["has read before", "has not"], col_labels=["in the lessons", "never asked"], cell_w=130, marks={"0,0": "ok", "0,1": "ok", "1,0": "ok", "1,1": "bad"}), "manners alone are not enough"),
        step("How many lessons", "How many lessons?",
             """How many examples does it take? With three, about one single person, only seventeen percent of the others are right. It believes that everything is about this one person. With nine examples, it is a third. With thirty, all of them. So variety matters. If all the examples are similar, the model learns the wrong lesson. For large models, a thousand carefully written examples have been enough to turn a chatterbox into a good assistant. That is almost nothing, compared with the billions of pages it had read before. A few good ones are worth more than many sloppy
             ones.""", bars([("3 examples", 17, "bad", "17%"), ("9 examples", 33, "hi", "33%"), ("30 examples", 100, "ok", "100%")], w=290, top=100, title="right about the others"), "a few, but good and varied"),
        step("People it was never asked about", "What to remember",
             """To sum up. By reading, a model gets to know the world, but it can only go on with texts. With a few examples of questions and good answers, it learns to answer, and it knows when to stop. That also works for questions that were never in the lessons. But the lessons do not bring any knowledge. They only open the door. Here, all the weights were changed for it. With a large model, that needs a gigantic computer. Luckily, there is a trick by which you leave the model alone, and only add something
             small.""", flow(("read", "cold"), ("a few lessons", "hi"), ("it answers", "ok"), box_w=145), "first the knowledge, then the manners"),
    ]
