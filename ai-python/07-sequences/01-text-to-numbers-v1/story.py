"""The story of an editor and a desk full of articles."""

from articles import ARTICLES, Counter2D
from course import bars, flow, step

TITLE = "Text to Numbers"
SUBTITLE = "Which page does this article belong on? Count the words, make the rare ones louder, and compare."
ABOUT = """
A computer can only calculate with numbers. So before it can do anything with a text, the text must become numbers.

The oldest way is still surprisingly good: count the words, and give more weight to those that are rare. Search engines worked like that for decades. Here you also see what gets lost.
"""
WORDS = [("token", "a piece of text, here a word"), ("vocabulary", "all the words that are known"), ("bag of words", "only how often each word occurs, without the order"), ("tf-idf", "the count, times how rare the word is"), ("cosine similarity", "how much two texts point in the same direction, from 0 to 1"), ("stop word", "a word that is everywhere and says nothing, such as \"the\"")]
CODE = ["Counter2D", "alike", "guess"]
CASES = [("Time to count a text with n words", "O(n)", "O(n)", "O(n)"), ("Time to compare with m articles", "O(m · n)", "O(m · n)", "O(m · n)"), ("Space", "O(different words in each article)", "the same", "O(m · vocabulary) as a full table")]
MISTAKES = [("Counting the words of the new texts when learning how rare they are", "The loudness comes only from the known texts"), ("\"Fog\" and \"fog\" count as two words", "Turn everything into small letters first"), ("Long texts always win", "Make all of them equally long")]
USE = ["As a first try for every task with texts: it is fast, and it can be explained"]
AVOID = ["When the order matters, or when people use other words for the same thing"]
EXERCISES = [("A word is in all 18 articles. How loud is it?", "ln(19 / 19) + 1 = 1: as quiet as possible."), ("How alike are \"the bank lost\" and \"lost the bank\"?", "1.00: a bag has no order."), ("What happens to words that were never seen?", "They are ignored.")]
SOURCES = ["Spärck Jones, 1972, for the loudness of rare words; Salton and others, 1975, for texts as directions."]
HERO = 1


def loud(*words):
    t = Counter2D([a for _, a in ARTICLES])
    return bars([(w, round(t.loudness(w), 2), "ok" if t.loudness(w) > 2 else "dim", f"{t.loudness(w):.2f}") for w in words], w=300, title="how loud a word is")


def steps():
    return [
        step("The desk of the editor", "A desk full of articles",
             """An editor sits at her desk. Before her lie eighteen old articles about sport, weather and money. Now new ones come in all the time, and each of them must go onto the right page. She only has to glance at them. A computer cannot do that, for it does not know words, only numbers. So how do you turn an article into numbers, in such a way that articles on the same subject get similar ones? That is the first question in every program that deals with
             language.""", flow(("a new article", "cold"), ("numbers", "hi"), ("sport, weather or money", "ok"), box_w=170), "first, a text must become numbers"),
        step("Cut and count", "Cut and count",
             """The simplest idea: cut the text into words, and count them. A late goal decided the match in front of the home fans. That makes: the, two times. Goal once, match once, fans once. Everything else is zero. The order is thrown away, as if you had put all the words into a bag and shaken it. That is why it is called a bag of words. Two of them, decided and front, have never appeared before. The computer simply ignores them, because it knows nothing about
             them.""", bars([("the", 2, "dim", "2"), ("goal", 1, "ok", "1"), ("match", 1, "ok", "1"), ("fans", 1, "ok", "1"), ("home", 1, "ok", "1")], w=260), "a bag of words has no order"),
        step("Loud and quiet words", "Loud and quiet words",
             """But the most frequent word is: the. It is in almost every article, and says nothing at all about the subject. The word striker, however, appears in only one of them. If you read it, you know at once that this is about sport. So we make rare words louder, and frequent ones quieter. In how many articles is the word? The fewer, the louder. The gets one point one, and striker three point two five. Nobody had to write a list of unimportant words. It comes out by
             itself.""", loud("the", "final", "goal", "striker"), "the rarer a word, the more it says"),
        step("How much are they alike", "Do they point the same way?",
             """Now we can compare two articles. Imagine that each of them is an arrow. Every word is a direction, and the louder the word, the further the arrow goes that way. If two articles use the same loud words, their arrows point the same way, and we say one. If they have no word in common, it is zero. An article about a final and one about a storm are at zero point four five if you only count, just because both say the so often. With loudness, only zero point one one is left. That is much more
             honest.""", dict(type="group", items=[bars([("two finals", .60, None, "0.60"), ("final and storm", .45, "bad", "0.45")], w=130, top=.7, title="only counted"), bars([("two finals", .29, "ok", "0.29"), ("final and storm", .11, None, "0.11")], w=130, top=.7, title="with loudness")]), "with loudness, the difference becomes clear"),
        step("Which page", "Onto the right page",
             """Now a new article comes in: shares of the bank fell after interest rates rose. The computer looks for the three old ones that are most alike. The closest says: the bank raised interest rates, and shares fell on the market. The words are in another order, but there are nearly the same ones. So it belongs on the page about money. All six new articles land on the right page. And you can even ask why, because it shows you the article that was decisive. Not every clever machine can do
             that.""", bars([("the bank raised interest rates ...", .65, "ok", "0.65")], w=240, top=1, title="most alike"), "ask the most similar articles"),
        step("What gets lost", "What gets lost",
             """But this way of doing it is a bit dumb. The bank lost, and the fans won. The fans lost, and the bank won. For the computer, that is exactly the same! The bag has shaken up the order. And it gets even stranger. How alike are warm sun and sunny heat? Zero! There is not a single word in common, and so it does not notice that both mean the same. To understand that, it would have to know what words mean. That is just where the journey goes in this
             chapter.""", dict(type="grid", rows=[["the bank lost, the fans won", "the fans lost, the bank won", "1.00"], ["warm sun", "sunny heat", "0.00"]], cell_w=215, cell_h=46, marks={"0,2": "bad", "1,2": "bad"}), "the order is lost, and so is the meaning"),
        step("Cut and count", "What to remember",
             """To sum up. Before a computer can read, texts must become numbers. The simplest way is to count the words. Rare words say more, so they get louder. Then you compare the directions of two texts, and one means that they are the same. Like that, you can sort articles, and search for similar ones, and you can explain every decision. What gets lost are the order and the meaning. We will bring both of them back, step by
             step.""", flow(("count", "cold"), ("rare words louder", "hi"), ("compare", "ok"), box_w=155), "simple, fast, and easy to explain"),
    ]
