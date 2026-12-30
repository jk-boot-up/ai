"""The story of a large newspaper office with many typing mistakes."""

from course import bars, flow, step

TITLE = "Text to Numbers with scikit-learn"
SUBTITLE = "Hundreds of articles, and terrible typing mistakes. Pieces of words help where whole words fail."
ABOUT = """
In a large office, nobody counts by hand any more. The library builds the table, and stores only what is not zero.

Then the real world comes in: typing mistakes, words in pairs, and the wish to find topics without anybody telling them. Each of these takes only one or two lines.
"""
WORDS = [("sparse table", "only what is not zero is stored"), ("n-gram", "n words, or n letters, in a row"), ("character n-gram", "pieces of words, for example three letters long"), ("latent semantic analysis", "presses the many columns into a few hidden topics"), ("pipeline", "all steps in a row, as one")]
CODE = ["newspaper", "sorter", "typos", "topics", "pairs"]
CASES = [("Time to turn n words into numbers", "O(n)", "O(n · piece lengths)", "O(n · piece lengths)"), ("Space for m articles", "O(words that occur)", "the same", "O(m · vocabulary) if you make it a full table"), ("Finding k topics", "O(k · entries)", "O(k · entries)", "O(k · entries)")]
MISTAKES = [("Turning the sparse table into a full one", "With many texts, the memory is full at once"), ("Pieces of words from the start", "They need ten times as many columns. Try whole words first."), ("Judging by texts made from the same pieces", "Our articles are simple. With real ones, 100% would be suspicious.")]
USE = ["Sorting mail, reviews and tickets, also with many typing mistakes"]
AVOID = ["When the meaning matters more than the words"]
EXERCISES = [("Which pieces of three letters does \"storm\" have?", "sto, tor and orm, and with the edges also \" st\" and \"rm \"."), ("Why do pieces survive a typing mistake?", "Only the pieces around the mistake change. The others are still right."), ("The table is 91% empty. How much does the sparse form save?", "Almost as much: it stores the 9%, and where they are.")]
SOURCES = ["Deerwester and others, *Indexing by Latent Semantic Analysis*, 1990."]
HERO = 2


def steps():
    return [
        step("A table full of nothing", "A table full of nothing",
             """The newspaper has grown. Six hundred articles lie in the archive, and together they use one hundred and nineteen different words. That makes a large table: one row for each article, and one column for each word. But each article only uses a few of them. So ninety-one percent of the table is empty! With real newspapers, it is more like ninety-nine point nine. The library is clever: it only writes down what is not zero, and where it is. Otherwise, the memory would soon be full of
             nothing.""", bars([("empty", 91, "dim", "91%"), ("used", 9, "ok", "9%")], w=300, top=100, title="the table"), "store only what is there"),
        step("Which page", "Which words decide?",
             """Then a simple model learns which words belong to which page. All the new articles land in the right place. That sounds fantastic, but be careful: our articles are put together from simple pieces. Real ones are more difficult. The nice thing is that we can look inside. For money, the strongest words are company, investor and shop. For sport, team and goalkeeper, and for the weather, valley, hikers and rain. That makes sense. If a strange word had been there, for example Tuesday, we would have become
             suspicious.""", dict(type="grid", rows=[["company, investor, shop"], ["team, goalkeeper, final"], ["valley, hikers, rain"]], row_labels=["money", "sport", "weather"], cell_w=260, marks={f"{i},0": "ok" for i in range(3)}), "look at the words that decide"),
        step("Typing mistakes", "Terrible typing mistakes",
             """Now a tired reporter writes. In every longer word, two letters are swapped. Satdium, mroe, hikres. You can still read it without trouble. But for the computer, satdium is a completely unknown word, and it is ignored. It falls from one hundred to seventy-seven percent. What do you do differently? You do not only look at the whole word, but also at its parts. A few letters are in the wrong place, but the rest of the word is still
             there.""", bars([("clean text", 100, "ok", "100%"), ("with mistakes", 77, "bad", "77%")], w=300, top=100, title="whole words"), "one swapped letter, and the word is unknown"),
        step("Typing mistakes", "Pieces of words",
             """So we cut the words into small pieces of three to five letters. Goalkeeper becomes goa, oal, alk, lke, and so on. If two letters are swapped somewhere, only the pieces around that place are wrong. All the others still fit. With these pieces, it is right in ninety-seven percent of the cases, in spite of all the mistakes. The price is a table that is ten times as wide. By the way, the large language models of today also read pieces of words, for a very similar
             reason.""", bars([("whole words", 77, "bad", "77%"), ("pieces of words", 97, "ok", "97%")], w=290, top=100, title="with typing mistakes"), "most pieces survive a mistake"),
        step("A little of the order", "Words in pairs",
             """What about the order, which gets lost? A small piece of it can be saved. We do not only count single words, but also pairs. The bank lost, the fans won: here we find the pairs bank lost, and fans won. The other way round, there are bank won and fans lost. Now the computer can tell the two apart. But it has its price. With ten thousand words, there are up to a hundred million pairs, and most of them never occur. So this only works for neighbours, and not for a whole
             sentence.""", dict(type="grid", rows=[["bank lost", "fans won"], ["bank won", "fans lost"]], cell_w=130, marks={"0,0": "ok", "0,1": "ok", "1,0": "hi", "1,1": "hi"}), "pairs keep a little of the order"),
        step("Topics without a teacher", "Topics without a teacher",
             """Finally, something astonishing. We do not tell the computer which pages there are at all. It should describe each article with only three numbers in place of one hundred and nineteen, and lose as little as possible. To do that, it has to notice which words occur together: bank and shares, or storm and coast. After that, articles from the same page have a likeness of zero point seven nine, and from different pages, zero point four one. So it has discovered the topics by itself, without ever hearing the word
             sport.""", bars([("same page", .79, "ok", "0.79"), ("different pages", .41, None, "0.41")], w=290, top=1, title="how alike, with three numbers"), "words that occur together form a topic"),
        step("Typing mistakes", "What to remember",
             """To sum up. In a table of texts, almost everything is empty, so only the rest is stored. Look at which words decide, and you will notice mistakes early. If people make typing mistakes, cut the words into pieces. Pairs of words bring back a little of the order. And if you press the table into a few numbers, topics appear by themselves. Simple tools, but in many offices, they are still doing their work every day, reliably and very
             fast.""", flow(("whole words", "cold"), ("pieces against mistakes", "hi"), ("pairs for the order", "ok"), box_w=180), "choose the pieces that fit your texts"),
    ]
