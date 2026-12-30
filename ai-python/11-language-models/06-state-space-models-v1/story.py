"""The story of a reader with a very small notebook."""

from course import bars, flow, step

TITLE = "State-Space Models"
SUBTITLE = "One reader leafs back for every word. Another has only a small note in their hand. Who is quicker?"
ABOUT = """
A transformer looks back at the whole text for every new word. The longer the text, the slower it gets.

There is another way. You carry one small note with you, and change it a little with every word. Its size never changes. But what do you have to write down, so that a few numbers hold the whole past?
"""
WORDS = [("state", "the note: all that is remembered"), ("state-space model", "a reader that only has a note and changes it with each word"), ("decay", "fading: how fast the old disappears"), ("convolution", "all echoes of all words, added up"), ("HiPPO", "a table with which the note describes the past as well as possible")]
CODE = ["fading", "all_at_once", "clever_table", "take_notes", "read_back", "melody", "work"]
CASES = [("Time for the next word, note of s numbers", "O(s)", "O(s²)", "O(s²)"), ("Time for n words at once", "O(n · log n)", "O(n · log n)", "O(n · log n)"), ("Space", "O(s), however long the text is", "O(s)", "O(s)")]
MISTAKES = [("Expecting a note to hold everything", "If there is no order in the text, a few numbers cannot replace it"), ("Letting everything fade equally fast", "Take several speeds: some for just now, and some for long ago"), ("Working through it word by word in the training", "It can be calculated for all words at the same time")]
USE = ["Very long rows: sound, sensors, genes, long texts"]
AVOID = ["If exact words from far back are needed: looking back is better at that"]
EXERCISES = [("A note keeps 50% each time. How much is left of an event after 3 words?", "One eighth, so 12.5%."), ("The note has 16 numbers. How many multiplications does the next word cost after a million words?", "16 · 16 = 256, always the same."), ("Why can a note not hold 1,000 random numbers?", "There is no pattern that could be described more briefly.")]
SOURCES = ["Gu and others, *HiPPO: Recurrent Memory with Optimal Polynomial Projections*, 2020; Gu, Goel and Ré, *Efficiently Modeling Long Sequences with Structured State Spaces*, 2022."]
HERO = 2


def steps():
    return [
        step("What does the next word cost", "Two readers",
             """Two people are reading a thick book. The first one leafs back to the beginning for every new word, and looks at everything again. That is what a transformer does. The second one never leafs back. They hold a small note in their hand, and change it a little with every word. After a million words, the first one needs sixty-four million multiplications for the next word. The second one needs two hundred and fifty-six, just as on the first page. That sounds like magic. But what must be on such a note, so that nothing important gets
             lost?""", dict(type="grid", rows=[["6,400", "256"], ["640,000", "256"], ["64,000,000", "256"]], row_labels=["100 words", "10,000", "1,000,000"], col_labels=["leaf back", "a note"], cell_w=125, marks={"0,0": "hi", "1,0": "bad", "2,0": "bad", "0,1": "ok", "1,1": "ok", "2,1": "ok"}), "the note always costs the same"),
        step("One number as a note", "One number as a note",
             """Let us begin very small, with a single number. With each word, the old fades a little, and the new comes in. It is like the smell in a kitchen. You still smell what was cooked just now, and hardly anything from yesterday. How fast it fades is up to us. If half of it stays each time, there are only three percent left after five words. If ninety-nine percent stay, there are still sixty-one percent after fifty. So one note can be good for what happened just now, and another one for what was long
             ago.""", dict(type="grid", rows=[["3%", "0%"], ["59%", "1%"], ["95%", "61%"]], row_labels=["keeps 50%", "keeps 90%", "keeps 99%"], col_labels=["after 5 words", "after 50"], cell_w=125, marks={"0,0": "bad", "0,1": "bad", "1,0": "hi", "1,1": "bad", "2,0": "ok", "2,1": "ok"}), "like the smell in a kitchen"),
        step("The whole past in a few numbers", "The whole past in a few numbers",
             """Now it gets really clever. We take several numbers. The first one remembers the average of everything so far. The second one, whether it has risen or fallen on the whole. The third one, whether there was a hill in the middle, and so on, finer and finer. After each word, all of them are corrected a little. How this has to be done can be calculated exactly. With four numbers, the memory is still very rough. With thirty-two, it is almost perfect. Five thousand values are held in thirty-two numbers, and the error is only two
             thousandths!""", bars([("4 numbers", 749, "bad", "0.749"), ("16 numbers", 208, "hi", "0.208"), ("32 numbers", 2, "ok", "0.002")], w=290, title="how far off, with 5,000 values"), "first roughly, then finer and finer"),
        step("Read the note back", "Read the note back",
             """Can we check that? We take a melody of a thousand values, and note it in twenty-four numbers. Then we throw the melody away, and only keep the note. Now we ask: what was there at the beginning, in the middle, and shortly before the end? The note says zero point four seven, and it really was zero point four seven. In the middle, it says zero point nine two, and in truth it was zero point nine three. We have never leafed back. The whole melody was in these few numbers, like a drawing with just a few
             lines.""", dict(type="grid", rows=[["0.47", "-1.41", "0.93", "-0.60", "1.84"], ["0.47", "-1.42", "0.92", "-0.62", "1.84"]], row_labels=["really there", "from the note"], cell_w=72, marks={f"1,{i}": "ok" for i in range(5)}), "a thousand values from twenty-four numbers"),
        step("One after the other, or all at once", "All at once",
             """There is one objection. If each note depends on the one before, you have to do one word after the other. And that is slow in the training. That was exactly the trouble with the older networks with a memory. But here, there is a way out. Every word leaves an echo that gets weaker and weaker. The note is simply the sum of all these echoes. And there is a very fast method for adding up echoes for all words at the same time. We have tried both, and the result is the same. So you train everything at once, and later read word by
             word.""", flow(("training: all at once", "ok"), ("the same result", "hi"), ("reading: word by word", "ok"), box_w=180), "fast in training, and cheap in reading"),
        step("What it cannot do", "What it cannot do",
             """Is there a catch? Of course. We take a thousand numbers without any order, thrown with dice, and note them in thirty-two. Then we read them back. The result is useless. It is almost as wrong as if we had written down nothing at all. A melody can be described briefly, because it has a pattern. Chance has none. It is the same with a telephone number from chapter one of a book. If you have not written it down, it is gone. Those who leaf back can still find it. So a note is wonderful for the course of things, but bad for exact
             details.""", dict(type="group", items=[bars([("a melody", .02, "ok", "0.02")], w=130, top=1, title="with a pattern"), bars([("dice", .97, "bad", "0.97")], w=130, top=1, title="without one")]), "chance does not fit on a small note"),
        step("What does the next word cost", "What to remember",
             """To sum up. Instead of leafing back, you can carry a note that always stays the same size. Then the millionth word costs no more than the first. With the right table, a few numbers hold the whole course of the past, first roughly, and then more and more finely. In training, all words are calculated at once. But whatever has no pattern gets lost. Our reader has one more weakness. It writes everything down, whether it is important or not. In the next project, it learns to choose what is worth a
             note.""", flow(("a word", "cold"), ("change the note", "hi"), ("never look back", "ok"), box_w=150), "a small note, and no leafing back"),
    ]
