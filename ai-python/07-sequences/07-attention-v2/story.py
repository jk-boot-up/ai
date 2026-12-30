"""The story of two interpreters."""

from course import flow, step

TITLE = "Attention with PyTorch"
SUBTITLE = "Two interpreters translate the same sentences. One has to remember everything, and the other may look back."
ABOUT = """
An interpreter who may only listen once, and then has to say everything from memory, will fail with long sentences. If they have the text in front of them, they look at the right word each time.

Here both learn from the same sentences. The difference is dramatic, and you can watch the second one while it looks.
"""
WORDS = [("cross-attention", "the writer looks at the notes of the reader"), ("alignment", "which word belongs to which"), ("mask", "nobody looks at the filling"), ("bottleneck", "the narrow place: one thought for a whole sentence")]
CODE = ["Translator", "learn", "right", "sentence"]
CASES = [("Time, n words in, k words out", "O(n + k) without looking", "O(n · k) with looking", "O(n · k)"), ("Space", "one thought: O(m)", "all notes: O(n · m)", "O(n · m + n · k)"), ("Long sentences", "with looking: hardly any loss", "one thought: worse with each word", "one thought: nothing is right any more")]
MISTAKES = [("Looking at the filling", "Set its points to minus infinity, and its share is zero"), ("Only testing short sentences", "There, both are equally good, and you do not see the difference"), ("Reading the shares as a full explanation", "They show where it looks, not always why it decides")]
USE = ["Translating, summing up, answering: whenever one text leads to another"]
AVOID = ["When the text is only two or three words long"]
EXERCISES = [("The sentence has 8 words, and the translation has 8. How many looks are there?", "64, because each new word looks at each old one."), ("Why does the reader read from both sides?", "So that each note also knows what comes after the word."), ("What is right with 6% of the sentences?", "Every single word. One mistake, and the sentence does not count.")]
SOURCES = ["Bahdanau, Cho and Bengio, 2015; Luong, Pham and Manning, 2015. The small language is invented, with German words without their endings."]
HERO = 2


def steps():
    return [
        step("Sentences for the translators", "Two interpreters",
             """Two interpreters are to translate from English into a very simple German. In this language, the time comes first, and then the verb. So: the old tree buys the big hat today, becomes: today buys the old tree the big hat, in German words. It is nonsense, but good for practising. The order changes, and the last word even becomes the first. The first interpreter hears the sentence once, and then has to say it from memory. The other one has made notes, one for each word, and may look at
             them.""", dict(type="grid", rows=[["the", "old", "tree", "buys", "the", "big", "hat", "today"], ["heute", "kauft", "der", "alt", "baum", "der", "gross", "hut"]], cell_w=68, marks={"0,7": "hi", "1,0": "hi", "0,3": "ok", "1,1": "ok"}), "the last word becomes the first"),
        step("Remember, or look back", "How he looks at his notes",
             """How does the second one do it? For every word that he wants to write, he asks himself: what do I need now? That is his question. He compares it with all his notes, and shares out his attention. From that, he gets a mix, and it tells him what he needs right now. Then he writes the word. For the next word, he asks a new question, and looks somewhere else. It is the librarian again. Only that the shelves are now his own notes, and that he learns by himself which questions are good
             ones.""", flow(("what do I need now?", "hi"), ("look at the notes", "cold"), ("write a word", "ok"), back="a new question for each word", box_w=175), "a new question for every word"),
        step("The longer the sentence", "The longer, the clearer",
             """With six words, both are perfect. With eight, the one without notes is at ninety percent. With ten words, forty-three. And with twelve, only six percent of his sentences are right! He gets the words mixed up, forgets one, or invents another. The one who may look back stays at one hundred percent the whole time. No matter how long the sentence is, he never has to remember it. It is not that he is more clever. He just has the easier task, because he has the text in front of
             him.""", dict(type="chart", x=(5.5, 12.5), y=(0, 110), xlabel="words in the sentence", ylabel="right", xticks=[(6, "6"), (8, "8"), (10, "10"), (12, "12")], yticks=[(0, "0%"), (100, "100%")], lines=[([(6, 100), (8, 90), (10, 43), (12, 6)], "bad", "one thought"), ([(6, 100), (8, 100), (10, 100), (12, 100)], "ok", "looks back")]), "the one who looks back does not get tired"),
        step("Where does it look", "Watch him look",
             """And now the most beautiful part: we can watch him. When he writes heute, he looks at today, at the very end of the sentence. For kauft, he looks at buys, in the middle. Then he jumps to the front: der, alt, mann, for the, old, man. After that, to the back again, to red and hat. Nobody told him which word belongs to which. We only showed him pairs of sentences. He found out by himself that alt means old, and that you have to look there. You could make a dictionary out of
             this.""", dict(type="heat", rows=[[1 if c == j else 0 for c in range(8)] for j in (7, 3, 0, 1, 2, 4, 5, 6)], row_labels=["heute", "kauft", "der", "alt", "mann", "der", "rot", "hut"], col_labels=["the", "old", "man", "buys", "the", "red", "hat", "today"], cell=46, cell_h=26, top=1, text=False), "for every word he writes, he looks at one"),
        step("Where does it look", "What about the filling?",
             """One small detail, on which many have come to grief. We translate many sentences at once, and the short ones are filled up. There is nothing in this filling, and nobody may look there. So we set the points for these places to minus infinity, and in the shares, that becomes exactly zero. Such a cover is called a mask. You will meet it again soon, in a more important role. When a language model learns to guess the next word, it must not look at the words that are still to come. That is done in the same
             way.""", dict(type="grid", rows=[["the", "dog", "sees", "...", "...", "..."], ["40%", "35%", "25%", "0%", "0%", "0%"]], cell_w=72, marks={**{f"{r},{c}": "dim" for r in (0, 1) for c in (3, 4, 5)}, "1,0": "ok", "1,1": "ok", "1,2": "ok"}), "a cover for what nobody should see"),
        step("The longer the sentence", "What to remember",
             """To sum up. Whoever has to remember a whole sentence in one thought fails if it gets long. Whoever may look back at each word does not. For every word that is written, a new question is asked, and it looks at the notes that fit. You can even see where it looks. Now somebody had a daring idea. If looking back is so good, do we need the memory at all? What if all words simply look at each other, all at the same time? This question opens the door to the next
             chapter.""", flow(("one thought", "bad"), ("look back", "ok"), ("only look?", "hi"), box_w=140), "what if we only looked?"),
    ]
