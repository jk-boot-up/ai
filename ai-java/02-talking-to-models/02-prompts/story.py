"""The story of a shop that sorts its letters, and of the instructions for it."""

from course import bars, flow, step

TITLE = "Prompts"
SUBTITLE = "The same model sorts one letter correctly, or eleven of twelve. The only difference is what you tell it, and only counting shows what helps."
ABOUT = """
A prompt is the instruction for a model. Good ones look so simple that people believe they can write them by feeling.

Here, an online shop has its letters sorted. Four instructions are tried on the same twelve letters, and the results are counted. One of them is longer and more careful than the one before, and helps nothing at all.
"""
WORDS = [("prompt", "the instruction and the text that a model gets"), ("few-shot, or examples", "showing solved examples in the prompt"), ("zero-shot", "only describing the task, without examples"), ("test set", "letters with known answers, to count how many are right"), ("parsing", "making something that a program can use out of a text")]
CODE = ["Sorter.sort", "Sorter.test"]
CASES = [("Right, of twelve", "11, with examples", "5, with a clear task", "1, with a vague wish"), ("Cost of one letter", "few words of instructions", "grows with the instructions, which are read every time", "a long chat as an answer"), ("Time to improve a prompt", "minutes, with a test", "hours, by feeling", "never finished")]
NOTE = "The simple rival is a list of words: whoever writes broken goes to damage. The book in the rain, and the table that wobbles, show where such a list ends."
MISTAKES = [("Trying a prompt on one letter only", "One letter proves nothing. Count on a dozen at least, better on a hundred"), ("Believing that longer is better", "The careful explanation did not help this model at all"), ("Using the test letters as examples", "Then the model has seen the answers"), ("Expecting exactly one word", "Read generously, but never guess: two departments at once are no answer")]
USE = ["Before you think about training or a bigger model: improve the prompt first"]
AVOID = ["When a simple rule in Java does the job, for example a word in the subject line"]
BEFORE = [("Optional: use the real model", "Everything runs with recorded answers. If you want to ask the real model yourself, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB.", "ollama pull qwen3:1.7b\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("The table that wobbles is still sorted wrongly. How would you help?", "With one more example of something that is not quite right, but not the table itself. Then count again: nothing else may get worse."), ("Why are the examples no letters of the test?", "Otherwise the model could copy the answer, and the number would say nothing."), ("The examples make each call longer. When is that a problem?", "With paid models and many letters, because the instructions are read and paid for each time.")]
SOURCES = ["The letters are invented. The model is Qwen3 with 1.7 billion numbers, run by Ollama. Its answers are counted as they came. A larger model needs less help."]
HERO = 3


def steps():
    return [
        step("The letters", "A pile of letters",
             """You run an online shop, and every morning there is a pile of letters. My parcel is late. The cup has a crack. You took the money twice. Do you also have it in blue? Four departments could take care of them: delivery, damage, bill, and questions. Only, somebody has to sort. A rule with words does not get you far. The driver left it in the rain, and now the book is a sponge. There is no word like broken in it, and still everybody knows what is meant. That is a job for a language model.""",
             dict(type="grid", rows=[["my parcel is late"], ["the book is a sponge"], ["you took the money twice"], ["also in blue?"]], row_labels=["delivery", "damage", "bill", "question"], marks={"0,0": "cold", "1,0": "bad", "2,0": "hi", "3,0": "ok"}), "four departments, and one pile"),
        step("A vague wish", "Sort this letter!",
             """We begin as people often do, with a short wish. Sort this letter. The model reads about the book in the rain, and replies: the sentence you provided is a bit of a riddle, let us break it down. And then it begins to explain the art of words. It is not being silly. It does not know what you want! Sort, but into what? You know your four departments, and the model does not. Imagine that you had said that to a new colleague on the first morning, and then left the room. A prompt is a letter to somebody who knows nothing about you.""",
             flow(("sort this letter", "hi"), ("into what?", "bad"), ("a long chat", "bad")), "it cannot know what you know"),
        step("A clear task", "A clear task",
             """So, once more, and clearly. You sort letters to an online shop. Answer with exactly one word: delivery, damage, bill, or question. Now it knows who it is, what it has to do, and what the answer looks like. And it obeys. One word comes back, and a Java program can work with that. For the book in the rain, it says: delivery. Hm. That is not completely stupid, since the driver is to blame. But the customer needs a new book, so it should have been damage. Is this prompt good, then? From a single letter, nobody can tell.""",
             flow(("who you are", "cold"), ("what to do", "hi"), ("how to answer", "ok")), "three things that belong in every prompt"),
        step("Counting instead of guessing", "Count, do not guess",
             """Now we do what most people leave out. We take twelve letters, sort them by hand, and count. The vague wish gets one right, and that by accident. The clear task gets five. So we explain each department in a full sentence, carefully and in detail. And the result? Five again. All this effort for nothing! Then we try something else. No explanation, but four solved examples, one for each department. And suddenly, eleven of twelve are right. For small models especially, showing is often better than explaining. But you only know it because you have counted.""",
             bars([("vague", 1, "bad", "1 of 12"), ("clear", 5, "hi", "5 of 12"), ("explained", 5, "hi", "5 of 12"), ("with examples", 11, "ok", "11 of 12")], w=280, title="in the right department"), "explaining did not help, showing did"),
        step("What is still wrong", "Look at the mistakes",
             """The number says how good it is. Only the mistakes say why. With the clear task, the model sends almost everything to the bill, even the lamp for the bathroom. With the long explanation, it is suddenly in love with another department. Now almost everything is a question. So the explanation did have an effect, only not the right one. With the examples, one mistake is left: the table that wobbles, because one leg is too short. It is a question, says the model. Perhaps one more example would help. But then you have to count again. Otherwise something else quietly gets worse.""",
             dict(type="grid", rows=[["too much to the bill"], ["too much to the questions"], ["only the wobbly table"]], row_labels=["clear", "explained", "with examples"], marks={"0,0": "bad", "1,0": "bad", "2,0": "hi"}), "each prompt makes mistakes of its own"),
        step("Counting instead of guessing", "Reading generously",
             """There is a small thing in the Java code that saves a lot of trouble. We asked for exactly one word. Mostly it comes, but sometimes the model writes: answer, colon, damage. A strict program would throw that away. Ours looks whether exactly one of the four departments is named, and takes it. And if two are named? Then it does not guess, but says: unusable. A person has a look at this letter. That is a good rule for every program with a model inside. Be generous about the form, and strict about the content.""",
             dict(type="grid", rows=[["damage"], ["damage"], ["a person decides"]], row_labels=["damage", "Answer: damage.", "delivery or damage"], marks={"0,0": "ok", "1,0": "ok", "2,0": "hi"}), "generous about the form, strict about the content"),
        step("Counting instead of guessing", "What to remember",
             """To sum up. A prompt tells somebody who knows nothing about you who they are, what to do, and how to answer. Examples often help more than explanations, especially with small models. Longer is not better by itself. Collect letters with known answers, and count, before and after every change. Look at the mistakes, because they tell you what to try next. And keep the examples and the test apart. So a prompt is not a magic spell. It is a piece of your program, and it is tested like every other piece.""",
             flow(("change it", "cold"), ("count", "hi"), ("read the mistakes", "ok"), back="and again"), "a prompt is tested like code"),
    ]
