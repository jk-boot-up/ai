"""The story of a positive test, and why nobody should panic."""

from course import bars, flow, step

TITLE = "Probability"
SUBTITLE = "A good test says that you are ill. How sure is that? Most people, and many doctors, guess wrong."
ABOUT = """
Probability is a number for how sure we are, from zero for never to one for always. This project answers one question that almost everybody gets wrong the first time: a good test is positive, so how
likely is the illness?

The secret is to count people in place of percentages. What comes out is the rule of Bayes: start with what you knew before, and change it when something new is seen. Spam filters, medical programs and
the thinking of many AI systems are built on it.
"""
WORDS = [("probability", "a number from 0 (never) to 1 (always)"), ("prior", "what you believe before you see anything new: 1 in 100 is ill"), ("posterior", "what you believe afterwards"),
         ("false alarm, or false positive", "the test says yes, and the truth is no"), ("miss, or false negative", "the test says no, and the truth is yes"), ("the rule of Bayes", "of all cases that look like this, how many are really it?")]
CODE = ["Checkup", "count_people", "ill_if_positive", "try_it_out"]
CASES = [("Time with the rule", "O(1)", "O(1)", "O(1)"), ("Time by trying n people", "O(n)", "O(n)", "O(n), and rare things need very many"), ("Space", "O(1)", "O(1)", "O(1)"),
         ("What a positive test means", "common illness: 83%", "1 in 100 is ill: 9%", "1 in 1,000 is ill: 1%")]
MISTAKES = [("Reading \\\"finds 90% of the ill\\\" as \\\"90% of the positive are ill\\\"".replace('\\"','"'), "These are two different questions. Count a thousand people, and you see it."), ("Forgetting how rare something is", "Always ask first: how common is it at all?"),
            ("Trying it out with a hundred people", "Rare things hardly ever happen in a small number. Take many more.")]
USE = ["Tests, spam filters, alarms, fraud: all questions with yes or no", "Changing your mind step by step when something new is seen"]
AVOID = ["When nobody knows how common something is: then say so, and show the answer for several values"]
EXERCISES = [("What does a negative test mean here?", "Of 1000 people, 1 is ill and missed, and about 901 are healthy and calm. So the chance to be ill is about 1 in 900."),
             ("Which is better for a rare illness: finding 99% of the ill, or alarming only 1% of the healthy?", "Fewer false alarms. With 1%, a positive test means almost 48%; with 99% found, only 10%."),
             ("The tests of one person are not independent, because the same thing disturbs both. What does that change?", "Another positive test then says much less. The rule for two tests is only right if they are independent.")]
SOURCES = ["Bayes, *An Essay towards solving a Problem in the Doctrine of Chances*, 1763.", "The illness and the test are made up."]
HERO = 1


def crowd(title=None):
    return bars([("ill, and found", 9, "ok"), ("ill, but missed", 1, "bad"), ("healthy, but alarmed", 89, "hi"), ("healthy, and calm", 901, None)], w=330, title=title)


def steps():
    return [
        step("A test with a good name", "The test says yes",
             """You take a medical test, only to be safe. The letter comes, and the test is positive. You read that the test is good: it finds ninety of every hundred ill people. So are you ill with a chance of ninety percent? Stop, and guess before you go on. You need two more facts. The illness is rare. Only one
             person in a hundred has it. And the test is sometimes wrong with healthy people. It alarms nine of every hundred for nothing. Now, how likely is it that you are ill? Most people say about ninety percent. Let us count.""",
             bars([("have the illness", 1, None, "1 in 100"), ("ill people it finds", 90, "ok", "90 in 100"), ("healthy it alarms", 9, "bad", "9 in 100")], w=320), "three facts about the test"),
        step("Counting a thousand people", "Count a thousand people",
             """Percentages confuse the mind, but people are easy to count. Imagine a thousand people in a hall, and all of them take the test. One in a hundred is ill, so there are ten ill people. The test finds nine of them, and misses one. Now to the other nine hundred and ninety. They are healthy. But the test alarms nine of every
             hundred for nothing, and that makes eighty-nine people. All the others, about nine hundred, get a calm answer. So everybody in the hall belongs to one of four groups. Every yes or no question in this course has these same four groups.""",
             crowd("1,000 people"), "four groups, and everybody is in one of them"),
        step("How many of the positive ones are ill", "Who got a letter like yours?",
             """Now ask everybody with a positive test to stand up. Nine ill people stand up, and eighty-nine healthy ones. That is ninety-eight people. You are one of them, but which one? Only nine of the ninety-eight are ill. So your chance is nine percent, not ninety! The test is not bad. The illness is so rare that the few false alarms
             among very many healthy people are far more than the few who are really ill. This way of thinking is called the rule of Bayes. Of all cases that look like mine, how many are really it?""",
             bars([("ill", 9, "bad"), ("healthy", 89, "ok")], w=330, title="98 people with a positive test"), "9 of 98, so about 9 percent"),
        step("Trying it out", "Do not believe it? Try it out",
             """If you do not trust the calculation, let the computer play it. We make up people, one after another. For each one, we throw dice: is this person ill? Is the test positive? At the end we count. With only a hundred people the answer is far off, because there is perhaps one ill person among them, or none. With ten thousand it comes close. With two hundred
             thousand it is almost exactly nine percent. Remember this trick for life. When you do not know the right formula, you can often simply play it many times, and count.""",
             flow("make up a person", ("throw dice", "hi"), ("count", "ok"), back="very many times"), "play it many times, and count"),
        step("New knowledge changes the chance", "New knowledge changes the chance",
             """So was the test useless? Not at all. Before the test, your chance was one percent. After it, it is nine percent, nine times as much. Now you take another test, of a different kind, and it is positive too. We do the same calculation again, but this time we start with nine percent in place of one. And the answer is about fifty percent. Do you see
             how it works? You have a belief, you see something new, and you change the belief by just the right amount. Not too little, and not too much. That is what reasoning with uncertain facts means.""",
             bars([("before any test", 1, None, "1%"), ("one positive test", 9, "hi", "9%"), ("two positive tests", 50, "bad", "50%")], w=320, top=60), "one belief, changed twice"),
        step("The same test, other people", "The same test, other people",
             """The same test can mean very different things. If the illness is even rarer, one in a thousand, then a positive test means only one percent. But in a hospital, where one of three patients with these signs is ill, the same positive answer means eighty-three percent. The test did not change. What we knew before did. So whenever a program says that it is right in ninety percent of all cases,
             ask back: how common is the thing that you are looking for?""", bars([("1 in 1,000 is ill", 1, "ok", "1%"), ("1 in 100", 9, "hi", "9%"), ("1 in 3", 83, "bad", "83%")], w=320, top=100), "what a positive test means"),
        step("How many of the positive ones are ill", "What to remember",
             """To sum up. A probability is a number for how sure we are. When percentages confuse you, imagine a thousand people, and count them. There are always four groups: found, missed, false alarm, and calm. Finding ninety percent of the ill does not mean that ninety percent of the alarms are right. How common something is matters just as much as how good the
             test is. And when you learn something new, start from what you believed before, and change it.""", crowd(), "imagine a thousand people, and count"),
    ]
