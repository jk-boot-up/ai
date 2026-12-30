"""The story of a diary full of small talk."""

from course import bars, flow, step

TITLE = "State-Space Models with PyTorch"
SUBTITLE = "Whoever writes everything down soon has a full note. Whoever chooses can read for ever."
ABOUT = """
A small note that changes with every word: that is quick, but there is not much room on it. So it matters what you put down.

Here, two readers get a diary full of small talk. Only three things in it are important. One of them notes everything, and the other one decides for each word how much it is worth.
"""
WORDS = [("selective state space", "each word decides how much is kept and how much comes in"), ("Mamba", "the best-known model of this kind"), ("gate", "the little door through which something gets into the note"), ("streaming", "reading in parts, without starting again"), ("hybrid model", "some floors with notes, and some that look back")]
CODE = ["diary", "Notes", "Reader", "learn", "right", "size_of_notes"]
CASES = [("Time for the next word, note of s numbers", "O(s)", "O(s)", "O(s)"), ("Space after n words", "O(s)", "O(s)", "O(s); a transformer needs O(n · s)"), ("Right with long texts", "all, if it chooses well", "most", "hardly any, if everything is noted")]
MISTAKES = [("Testing only as long as in training", "There, both look equally good. The difference shows only with longer texts."), ("Reading in parts and forgetting the last word", "Not only the note, but also the word before has to be handed over"), ("Using it for exact quotations", "The note is small. For those, combine it with looking back.")]
USE = ["Long rows, small devices, and everything that comes in bit by bit"]
AVOID = ["If many exact details from far back are needed"]
EXERCISES = [("The note has 256 numbers after 24 words. How many after a million words?", "256. It never grows."), ("What does the gate have to do with small talk?", "Keep the old completely, and let nothing new in."), ("Guessing among 8 words is right 12.5% of the time. What does 15% mean, then?", "It has forgotten nearly everything.")]
SOURCES = ["Gu and Dao, *Mamba: Linear-Time Sequence Modeling with Selective State Spaces*, 2023."]
HERO = 2


def steps():
    return [
        step("A diary full of small talk", "A diary full of small talk",
             """You are reading a very long diary. What there was for lunch, what the weather was like, whom somebody met on the stairs. And every now and then, there is something really important. In our diary, a bell rings before each important word. That happens three times. At the end, you have to say what these three words were. The mean thing is that the same words also occur in the small talk, without a bell. So you cannot simply remember certain words. You have to notice when it matters. How would you do it, with only one small
             note?""", dict(type="array", items=["12", "15", "5", "bell", "5", "9", "bell", "6", "10"], marks={"3": "hi", "4": "ok", "6": "hi", "7": "ok"}), "only what follows the bell counts"),
        step("Note everything, or choose", "Note everything, or choose",
             """We train two readers. The first one has a fixed rule: with every word, a certain share of the old fades, and the new comes in. It is always the same, whether it is small talk or a treasure. The second one may choose. For each word, it decides for itself: do I keep my note as it is, or do I open the door and let the new in? After the training, the first one is right in ninety-eight percent, and the second one in one hundred. That is hardly a difference. So is all this choosing not worth it at
             all?""", bars([("notes everything", 98, "ok", "98%"), ("chooses", 100, "ok", "100%")], w=290, top=100, title="right, with 24 words"), "hardly any difference, it seems"),
        step("Longer than in training", "And now a longer diary",
             """Then we give both a longer diary. They have practised with twenty-four words. With forty-eight, the first one falls to eighty-three percent. With ninety-six, to fifty. And with four hundred words, it is down to fifteen, and that is almost pure guessing. All the small talk has washed away what was important. And the second one? One hundred percent, with forty-eight, with ninety-six, and also with four hundred! With small talk, it simply keeps its door shut. So nothing can blur, no matter how long somebody goes on
             chatting.""", dict(type="grid", rows=[["98%", "100%"], ["83%", "100%"], ["50%", "100%"], ["15%", "100%"]], row_labels=["24 words", "48", "96", "400"], col_labels=["notes everything", "chooses"], cell_w=130, marks={"0,0": "ok", "1,0": "hi", "2,0": "bad", "3,0": "bad", "0,1": "ok", "1,1": "ok", "2,1": "ok", "3,1": "ok"}), "with small talk, the door stays shut"),
        step("The size of the note", "The size of the note",
             """How much does the reader carry around? After twenty-four words, it is two hundred and fifty-six numbers. After four hundred words, it is still two hundred and fifty-six. A transformer of the same size has to keep something for every single word. After four hundred words, that would be over a hundred thousand numbers. And with a whole book, it would be millions. That is why such readers are interesting for small devices, and for everything that never ends, such as sound, or the values of a sensor. They never have to stop and tidy
             up.""", bars([("with a note", 256, "ok", "256"), ("a transformer", 102400, "bad", "102,400")], w=270, title="numbers to keep after 400 words"), "the note never grows"),
        step("Read in two parts", "Take a break",
             """And there is one more nice thing. You can stop at any time. We let the reader read seventeen words, and put the note into a drawer. Later, we take it out again, and read the rest. The answer is exactly the same as without a break. Because everything it knows about the past is on this note, and on nothing else. Only one little thing had to be put with it: the very last word, because the bell might just have rung. You could even copy the note, and go on with two different endings of the
             story.""", flow(("read a part", "cold"), ("put the note away", "hi"), ("go on later", "ok"), box_w=150), "everything it knows is on the note"),
        step("Longer than in training", "What to remember",
             """To sum up. A small note is quick, and never grows. But what is on it has to be chosen well. If everything is noted, small talk slowly washes away what is important. If each word decides for itself whether it gets in, the memory lasts almost for ever. For exact details from far back, looking back is still better, though. That is why many new models mix both kinds of floors. So far, all our models can only go on with a text. How do they learn to answer when somebody asks them
             something?""", flow(("a word", "cold"), ("is it important?", "hi"), ("only then a note", "ok"), box_w=150), "choose what is worth a note"),
    ]
