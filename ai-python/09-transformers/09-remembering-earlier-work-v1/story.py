"""The story of a writer who takes notes."""

from course import bars, flow, step

TITLE = "Remembering Earlier Work"
SUBTITLE = "Why does the first word take so long, and then the text flows? The model takes notes."
ABOUT = """
A language model reads everything again for each new word. That sounds like a terrible waste, and it would be one.

But nothing of what it has worked out about the earlier words changes. So it writes it down. This small trick makes chat programs hundreds of times faster, and the result stays exactly the same.
"""
WORDS = [("KV cache", "the notes: labels and contents of all earlier words"), ("prefill", "reading the question; that is why the first word takes longer"), ("decode", "writing word by word, with the notes"), ("time to first token", "how long one waits for the first word"), ("cache", "something is kept so that it need not be worked out again")]
CODE = ["Model.read", "write", "room"]
CASES = [("Work for one more word, n before it", "with notes: O(n · d + d²)", "without: O(n² · d + n · d²)", "without: O(n² · d + n · d²)"), ("Work for a text of n words", "with notes: O(n² · d + n · d²)", "without: O(n³ · d + n² · d²)", "without: O(n³ · d + n² · d²)"), ("Space for the notes, f floors", "O(n · d · f)", "O(n · d · f)", "O(n · d · f)")]
MISTAKES = [("Beginning to count the places from zero again for the new word", "It has to get the place after all the earlier ones"), ("Changing something in the earlier text", "Then all the notes after that place are wrong"), ("Notes for a model that looks in both directions", "There, a new word changes all the earlier ones. It only works if nobody looks ahead.")]
USE = ["Whenever a model writes"]
AVOID = ["In training: there, all the words are known, and they are worked out at the same time"]
EXERCISES = [("Which of question, label and content need not be written down?", "The question: only the new word asks something."), ("A text has 100 words, and one is added. How many words are read with notes?", "Only 1."), ("Why does each further word cost a tiny bit more?", "It has to look at one more earlier word.")]
SOURCES = ["Pope and others, *Efficiently Scaling Transformer Inference*, 2023."]
HERO = 1


def steps():
    return [
        step("Read everything again", "Read everything again?",
             """You ask a chat program something. For a moment, nothing happens. Then the first word appears, and suddenly the text flows. Why this pause at the beginning? Let us look at how a model writes. For each new word, it reads the whole text from the beginning, all of it. The first word costs our little model about three hundred and ninety thousand multiplications. The fortieth costs two point three million, because the text has become longer. It is as if you read a whole letter from the start, just to add one more
             word.""", bars([("first word", 389, None, "0.39 million"), ("fortieth word", 2269, "bad", "2.27 million")], w=270, title="multiplications for one word"), "every word costs more than the one before"),
        step("Take notes", "Take notes",
             """But wait. What changes about the earlier words when a new one is added? Nothing at all! They may only look back, never ahead. So they never notice that the text goes on. Their labels and their contents stay the same for ever. Then why do we work them out again and again? We write them down. A new word only has to work out its own things, and looks at the notes of the others. Now the first word costs as much as before, but the second only forty thousand. That is almost ten times less. And the text is exactly the
             same.""", bars([("the first word", 389, "hi", "389,440"), ("the second", 40.6, "ok", "40,576"), ("the last", 47.9, "ok", "47,872")], w=280, title="multiplications, with notes"), "earlier words never change"),
        step("Take notes", "What is in the notes?",
             """Each word has three roles, as you know: a question, a label, and a content. Which of them do we have to keep? The question of an old word has long been answered. Nobody needs it any more. But its label and its content are needed again and again, because all the later words look at them. So exactly these two are in the notes, and that for each brick of the tower. When a new word arrives, it asks its question, compares it with all the labels in the notes, and takes the contents that fit. Then it adds its own to the
             list.""", dict(type="grid", rows=[["answered long ago", "throw away"], ["needed again", "keep"], ["needed again", "keep"]], row_labels=["question", "label", "content"], cell_w=145, marks={"0,1": "dim", "1,1": "ok", "2,1": "ok"}), "keep the labels and the contents"),
        step("Why the first word takes longer", "Why the first word takes longer",
             """Now the pause at the beginning is easy to explain. Before the first word, the model has to read your whole question, and take notes about all of it. If your question has ten words, that is quick. With a thousand words, the first one costs almost two hundred and thirty million multiplications. But the second only costs two hundred and thirty thousand, a thousand times less! So a long question makes you wait for the first word, and not for all the others. Whoever pastes in a whole book has to be patient for a
             moment.""", dict(type="grid", rows=[["389 thousand", "41 thousand"], ["5.6 million", "58 thousand"], ["229 million", "231 thousand"]], row_labels=["10 words", "100 words", "1,000 words"], col_labels=["first word", "second word"], cell_w=130, marks={"2,0": "bad", "2,1": "ok"}), "first read, and then write quickly"),
        step("How much is saved", "How much is saved?",
             """How much does it save in total? For ten new words, it is almost eight times less work. For a hundred, fifty-seven times. For four hundred words, about one page, two hundred and thirty-five times less! The longer the text, the more it pays. Without this trick, a page would take minutes in place of seconds. There would be no chat programs as we know them. And it costs no accuracy at all. We have compared both texts word by word, and they are the same. It is rare to get so much for so
             little.""", bars([("10 words", 7.6, "hi", "8 times"), ("100 words", 56.9, "ok", "57 times"), ("400 words", 235.2, "ok", "235 times")], w=290, title="how many times less work"), "the longer the text, the more it saves"),
        step("The notes need room", "Notes need room",
             """Is there really no price? There is one: the notes need room. For ten words, our little model keeps about two thousand numbers. For a thousand words, it is one hundred and ninety-two thousand. So it grows evenly with the text. In our case, that is nothing. But in a large model, each word leaves behind hundreds of thousands of numbers, and the notes can become larger than one would like. We have swapped time for space. You know this trade from the very first chapters, and it turns up again and again in
             computing.""", dict(type="chart", x=(0, 1050), y=(0, 210), xlabel="words in the text", ylabel="thousand numbers", xticks=[(10, "10"), (1000, "1,000")], yticks=[(0, "0"), (192, "192")], lines=[([(10, 1.9), (100, 19.2), (1000, 192)], "hi")]), "less time, but more space"),
        step("Take notes", "What to remember",
             """To sum up. When a model writes, the earlier words no longer change, because they never look ahead. So it keeps their labels and contents as notes. Then each new word costs only a little, and the text stays exactly the same. First the question has to be read, and that is why you wait for the first word. After that, it flows. The price is space, which grows with the length of the text. In the next project, we do this for many people at once, and see how large such notes become in
             practice.""", flow(("read the question", "hi"), ("take notes", "cold"), ("write quickly", "ok"), box_w=150), "never work anything out twice"),
    ]
