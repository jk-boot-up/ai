"""The story of a small word that has to find out what it means."""

from course import bars, flow, step

TITLE = "Attention in Java"
SUBTITLE = "The lamp does not fit into the box because it is too large. What is too large? A word finds out by looking at the others."
ABOUT = """
The word "it" means nothing by itself. It has to look at the other words to find out what it stands for. This looking is called attention, and it is the heart of every large language model.

Here it is in about thirty lines of plain Java. The numbers for the words are set by hand, so that you can follow every step. A real model learns them.
"""
WORDS = [("attention", "each word looks at all words, and takes over something from those that fit"), ("query", "the question that a word asks"), ("key", "the label that a word shows"), ("value", "the content that it passes on"), ("softmax", "turns any scores into shares that add up to one hundred percent"), ("mask", "stops a word from looking at words that come later")]
CODE = ["Attention.shares", "Attention.looks", "Attention.mix"]
CASES = [("Time for n words with k numbers each", "O(n · k), for one word only", "O(n² · k)", "O(n² · k)"), ("Space for the looks", "O(n)", "O(n²)", "O(n²)"), ("Quality", "one label fits clearly best", "a mixture of several", "all fit equally: a blurred average")]
NOTE = "The simple rival takes the nearest thing before \"it\". That would always be the box, and it is wrong in half of the cases."
MISTAKES = [("Forgetting to divide by the square root of the length", "With long lists, the scores become huge, one word gets everything, and nothing more can be learned"), ("Calculating the shares without taking away the highest score first", "The numbers become too large for the computer, and the result is not a number"),
            ("Thinking that attention knows the order of the words", "It does not. Real models add the position to each word")]
USE = ["To understand what large models do, and why long texts are so expensive"]
AVOID = ["As a real model in Java: load a finished one instead, or call a service"]
EXERCISES = [("How many looks does a text of two thousand words need?", "Four million. Twice as long means four times as much."), ("What happens if a word asks a question of zeros only?", "Everything fits equally, and it looks at all words with the same share."), ("Swap lamp and box in the sentence. Does the answer change?", "No. The labels have moved along, and the positions play no part here.")]
SOURCES = ["Vaswani and others, *Attention Is All You Need*, 2017. The riddle follows the examples of Hector Levesque's Winograd schemas."]
HERO = 2


def steps():
    return [
        step("The riddle", "What does it mean?",
             """Listen to this sentence. The lamp does not fit into the box, because it is too large. What is too large? The lamp, of course. And now a tiny change. The lamp does not fit into the box, because it is too small. What is too small? Now it is the box! Only one word was different, and suddenly the little word it means something else. You solved that without any effort. For computers, this was an almost impossible riddle for decades. How can a word find out what it stands for?""",
             dict(type="grid", rows=[["too large", "the lamp"], ["too small", "the box"]], col_labels=["because it is", "then it means"], marks={"0,1": "ok", "1,1": "cold"}), "one word changes, and the meaning flips"),
        step("Question and label", "A question and a label",
             """Imagine a party. Everybody wears a label that says what they are. You walk in with a question, and look for somebody who fits. This is how words do it. The word it asks: who is a thing, and can be too large? The lamp shows its label, and the box shows its own. Question and label are both just short lists of numbers. Multiply them place by place, and add everything up. The better they fit, the higher the score. The lamp gets fourteen points. The box gets eight, because it is also a thing. And a word like the gets nothing at all.""",
             bars([("lamp", 14, "ok", "14"), ("box", 8, "hi", "8"), ("the", 0, None, "0")], w=300, title="how well the label fits"), "the best label gets the highest score"),
        step("Where it looks", "Dividing the attention",
             """Scores become shares, and all shares together make one hundred percent. In doing so, the highest one is rewarded very generously. So the word it looks at the lamp with ninety-seven percent, and at the box with three. All the other words get practically nothing. Now ask the other question: who is a thing, and can be too small to hold something? The picture turns around. Ninety-seven percent for the box, and three for the lamp. The riddle is solved. And nobody has written a rule for it. It was only a question that met the right label.""",
             dict(type="group", items=[bars([("lamp", 97, "ok", "97%"), ("box", 3, None, "3%")], w=170, title="too large"), bars([("lamp", 3, None, "3%"), ("box", 97, "ok", "97%")], w=170, title="too small")]), "the same sentence, another question"),
        step("What it knows afterwards", "Taking something along",
             """Looking alone is not enough. The word also wants to take something along. So everybody passes on a little of what they know, in proportion to how much they were looked at. Before, the word it was empty: zero, zero, zero. Afterwards, it carries four, two point nine, and zero point one. These are almost exactly the numbers of the lamp. The empty little word has become a lamp! When the model goes on reading, it no longer has to wonder. And in a real model, all words do this at the same time, layer after layer.""",
             dict(type="grid", rows=[["0.0", "0.0", "0.0"], ["4.0", "2.9", "0.1"], ["4.0", "3.0", "0.0"]], row_labels=["it, before", "it, afterwards", "lamp"], col_labels=["thing", "too large", "holds things"], marks={"1,0": "ok", "1,1": "ok", "1,2": "ok", "2,0": "cold", "2,1": "cold", "2,2": "cold"}), "the empty word has become a lamp"),
        step("No looking ahead", "No peeking",
             """One rule is still missing. A chat assistant guesses the next word. If it could already look at that word while practising, it would be like a pupil with the answers under the table. So we forbid looking ahead. The first word only sees itself. The second sees two words, each with fifty percent. The third sees three, and the fourth sees four. In Java, this is one small condition. The score of a later word becomes minus infinity, and its share becomes exactly zero.""",
             dict(type="grid", rows=[["100%", "", "", ""], ["50%", "50%", "", ""], ["33%", "33%", "33%", ""], ["25%", "25%", "25%", "25%"]], marks={"0,0": "ok", "1,0": "ok", "1,1": "ok", "2,0": "ok", "2,1": "ok", "2,2": "ok", "3,0": "ok", "3,1": "ok", "3,2": "ok", "3,3": "ok"}), "everybody only looks back"),
        step("The price", "Why long texts are expensive",
             """And what does all this cost? Every word looks at every word. With ten words, that makes a hundred looks. With a hundred words, it is already ten thousand. And with a thousand words, one million. Ten times as much text means a hundred times as much work. Now you know why models have a limit for the length of a conversation. And you know why it is wise to send only the pages that really matter, and not the whole folder. You will use this again and again in this course.""",
             bars([("10 words", 1, "ok", "100"), ("100 words", 10, "hi", "10,000"), ("1000 words", 300, "bad", "1,000,000")], w=280, title="looks, not to scale"), "ten times the text, a hundred times the work"),
        step("Where it looks", "What to remember",
             """To sum up. Each word asks a question, and each word shows a label. What fits well gets a large share of the attention, and passes on what it knows. That is how a small word like it finds out what it stands for. While practising, nobody may look ahead. And because everybody looks at everybody, long texts quickly become expensive. This was the last piece of the inside view. From now on, we no longer build models. We call finished ones from Java, and make something useful with them.""",
             flow(("a question", "cold"), ("the labels", "hi"), ("shares", "hi"), ("take it along", "ok")), "ask, compare, take along"),
    ]
