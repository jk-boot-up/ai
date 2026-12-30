"""The story of a machine with scissors and glue."""

from course import bars, flow, step

TITLE = "Tokeniser"
SUBTITLE = "Letters are too small, and words are too many. So glue together what often stands side by side."
ABOUT = """
A network can only calculate with numbers. So text has to be cut into pieces first, and each piece gets a number. But how large should the pieces be?

The answer is surprisingly simple: begin with letters, and always glue together the pair that occurs most often. Nearly every language model today reads its text in this way.
"""
WORDS = [("token", "a piece of text with its own number"), ("tokeniser", "cuts text into pieces, and puts it together again"), ("vocabulary", "the list of all pieces"), ("byte-pair encoding", "always glue the most frequent pair"), ("merge rule", "which two pieces are glued together")]
CODE = ["split_words", "glue", "Tokeniser"]
CASES = [("Time to learn, m rules, n letters", "O(m · n)", "O(m · n)", "O(m · n)"), ("Time to cut a word of k letters", "O(m), if it is one piece early", "O(m · k)", "O(m · k)"), ("Length of the text", "one piece for each word", "a few pieces for each word", "one piece for each letter")]
MISTAKES = [("Using the rules in another order", "Then other pieces come out than in training"), ("Throwing the spaces away", "Then nobody can put the text together again"), ("Learning the pieces from a different kind of text", "Then every word falls apart into crumbs")]
USE = ["Before every language model"]
AVOID = ["If single letters matter, as in spelling or in codes"]
EXERCISES = [("The text is: low low low lot. Which pair is glued first?", "l and o, because it occurs four times."), ("Why does the space belong to the word after it?", "So that the text can be put together again exactly, without extra pieces for spaces."), ("Why is it hard for a language model to count the letters of a word?", "It never gets to know the letters, only the number of the piece.")]
SOURCES = ["Gage, *A New Algorithm for Data Compression*, 1994; Sennrich, Haddow and Birch, *Neural Machine Translation of Rare Words with Subword Units*, 2016."]
HERO = 1


def pieces(*rows, w=74, labels=None, marks=None):
    long = max(map(len, rows))
    return dict(type="grid", rows=[[*r, *[""] * (long - len(r))] for r in rows], cell_w=w, row_labels=labels, marks=marks or {})


def steps():
    return [
        step("Letters or words", "Letters or words?",
             """A computer cannot read. It can only calculate. So we have to cut a text into pieces, and give each piece a number. But how large should they be? If we take single letters, there are only a few different ones. But then even a short text gets very long, and one letter alone means nothing. If we take whole words, the list becomes endless. And what do we do with a word that nobody has ever used before? We need something in between: pieces that are as large as possible, but can still build any
             word.""", dict(type="grid", rows=[["few", "very long"], ["endless", "short"], ["manageable", "rather short"]], row_labels=["letters", "words", "pieces"], col_labels=["the list", "the text"], cell_w=125, marks={"0,1": "bad", "1,0": "bad", "2,0": "ok", "2,1": "ok"}), "something between letters and words"),
        step("Glue what often stands side by side", "Glue what is often together",
             """The idea is as simple as a craft lesson. Cut the whole text into single letters. Then count: which two stand side by side most often? In our text about bakers, it is a space and a t, twenty-four times. Glue them together. From now on, that is one piece. Then count again. H and e come next, and a little later, the two pieces become the whole word the. Nobody explained to the machine what a word is. It only counts and glues, and words appear by
             themselves.""", pieces(["_", "t", "h", "e"], ["_t", "h", "e"], ["_t", "he"], ["_the"], marks={"0,0": "hi", "0,1": "hi", "1,1": "hi", "1,2": "hi", "2,0": "hi", "2,1": "hi", "3,0": "ok"}), "count, glue, and count again"),
        step("The text gets shorter", "The text gets shorter",
             """With every rule, the list gets one piece longer, and the text gets shorter. Without any rule, our text has four hundred and eight pieces, one for each letter. With ten rules, it is two hundred and fifty-three. With sixty rules, only one hundred and seventeen are left. So you can choose. A longer list means shorter texts, and that saves a lot of work later on. But every piece on the list has to be learned by the network. Large language models usually have between thirty thousand and a few hundred thousand
             pieces.""", bars([("no rules", 408, "bad", "408"), ("10 rules", 253, "hi", "253"), ("30 rules", 171, "hi", "171"), ("60 rules", 117, "ok", "117")], w=300, title="pieces in the text"), "a longer list, a shorter text"),
        step("Cut a sentence", "A word it has never seen",
             """Now we cut new sentences. Baker, baked and bread are common in our text, so each of them is one single piece. Faster is rarer. It falls apart into f, a, s t and e r. And now the best part. The word tallest is not in the text at all! But the machine does not give up. It makes three pieces: tal, l, and est. It has even kept the ending together, because oldest, slowest and sweetest have it as well. Common words stay whole, and rare ones are built from
             parts.""", pieces(["_baker"], ["_f", "a", "st", "er"], ["_tal", "l", "est"], labels=["baker", "faster", "tallest"], marks={"0,0": "ok", "1,3": "hi", "2,2": "hi"}), "common words stay whole"),
        step("Numbers and back", "Numbers, and back again",
             """Every piece has a number on the list. So the oldest cake becomes five numbers, and only these go into the network. When the network answers, it also gives numbers. We look up the pieces, put them side by side, and we have text again. Nothing gets lost on the way, not even a space, because it is glued to the front of its word. Only one thing goes wrong here. The letter z never occurred in our text. So zebra begins with a question mark. In the next project, we will repair
             that.""", flow(("text", "cold"), ("pieces", "hi"), ("numbers", "ok"), box_w=130), "there and back, without losing anything"),
        step("How many r are in it", "Why it cannot spell",
             """You may have heard that clever language models sometimes fail at childish questions, such as how often a letter occurs in a word. Now you know why! We see letters. The machine sees numbers. For it, the sweeter bread is only a row of five numbers. The number for bread does not say which letters are inside. It is like asking somebody how many corners the word house has. They would have to know it by heart. So such a mistake does not mean that the model is stupid. It simply never got to see the
             letters.""", pieces(["the", "sweeter", "bread"], ["21, 26", "69, 44", "50"], w=110, labels=["we see", "it sees"], marks={"1,0": "hi", "1,1": "hi", "1,2": "hi"}), "we see letters, it sees numbers"),
        step("Glue what often stands side by side", "What to remember",
             """To sum up. Text becomes numbers in pieces. Letters are too small for that, and words are too many. So begin with letters, and always glue together the pair that occurs most often. Common words become one piece, and rare ones are built from several. So no word is ever completely unknown. Keep the rules in their order, and nothing gets lost on the way back. This little machine stands at the front door of every language model. Next, we let a library do it, which also knows emojis and
             Japanese.""", flow(("count pairs", "cold"), ("glue the most frequent", "hi"), ("a new piece", "ok"), back="until the list is long enough", box_w=165), "count, glue, and again"),
    ]
