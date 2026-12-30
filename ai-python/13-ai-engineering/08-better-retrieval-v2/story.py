"""The story of a restaurant, two searches, and a waiter."""

from course import bars, flow, step

TITLE = "Better Retrieval"
SUBTITLE = "Something hot for my cold, please. And a dessert, but without chocolate. A search alone cannot do that. Perhaps a waiter who thinks for a moment can?"
ABOUT = """
In the version by hand, two searches and a careful boss worked together perfectly, in a tidy little shop. Now we do the same with real models, and with wishes in ordinary language.

The search for words comes from a library, the search by meaning from a real model, and a small language model is the waiter who takes a second look. It helps, but it is far from perfect. That, too, is worth knowing before you rely on it.
"""
WORDS = [("hybrid search", "searching for words and by meaning at the same time"), ("TF-IDF", "a word counts more if it is rare in all the texts"), ("reranking", "taking a second look at the shortlist"), ("cross-encoder", "a network that reads question and text together, and is trained for just that"), ("top k", "how long the shortlist is")]
CODE = ["by_words", "by_meaning", "together", "second_look", "careful", "score"]
CASES = [("Time to search n dishes", "O(n)", "O(n)", "O(n · log n)"), ("Second look at k dishes", "O(k) words to read", "O(k)", "O(k), and a call of the language model"), ("Space", "O(n)", "O(n)", "O(n)")]
NOTE = "The answers really come from two small open models on a laptop, and are kept in the file answers.json. A larger language model, or a network trained only for this task, makes a much better waiter."
BIGGER = "To ask the models yourself, you need about 1.4 GB of disk space, and 8 GB of memory. Close large programs first."
BEFORE = [("If you like: ask the real models", "Without this step, you see the recorded answers. With it, small open models answer on your own computer. Install Ollama first. The download has about 1.4 GB, and other words may come out.", "ollama pull qwen3:1.7b && ollama pull all-minilm && LIVE=1 ./run.sh")]
MISTAKES = [("Letting everyday words count", "Words that stand in every text say nothing, and spoil the joined list. Leave them out."), ("Believing that a second look always helps", "It is only as good as the one who takes it. Measure before and after."), ("Making the shortlist longer and longer", "A small model gets confused by many choices. Here, two dishes are better than eight.")]
USE = ["If people ask in both ways, with numbers and with wishes"]
AVOID = ["If the second look is slower or more expensive than the gain is worth"]
EXERCISES = [("Why does the search for words find every order number, but not a single wish?", "The number stands in the text. The wish is put in quite different words."), ("The right dish is not on the shortlist. What can the waiter do?", "Nothing. They can only choose from what is on it."), ("Why is a shortlist of two better here than one of eight?", "With eight, there are more ways of choosing something wrong.")]
SOURCES = ["Robertson and Zaragoza, *The Probabilistic Relevance Framework*, 2009; Cormack and others, *Reciprocal Rank Fusion*, 2009; Sun and others, *Is ChatGPT Good at Search?*, 2023."]
HERO = 2


def steps():
    return [
        step("Two ready-made searches", "Two ready-made searches",
             """A small restaurant has twelve dishes. Some guests order by number: please send me number four thousand and seventy-six. Others have a wish: something hot, because I have a cold. We take two ready-made searches. The one from a library compares words, and rare words count more. It finds every number, four out of four, but not one of the eight wishes. The other one, a real model, looks for meaning. It gets five of the eight wishes, but not a single number. You know this from the version by hand. One can do what the other one
             cannot.""", dict(type="grid", rows=[["0 of 8", "4 of 4"], ["5 of 8", "0 of 4"]], row_labels=["by words", "by meaning"], col_labels=["wishes", "numbers"], cell_w=115, marks={"0,0": "bad", "0,1": "ok", "1,0": "ok", "1,1": "bad"}), "one can do what the other one cannot"),
        step("Join the lists", "Join the lists",
             """So we join the two lists by rank, as before. Now all the numbers are right again. But the wishes drop from five to three! What has happened? A guest wants something hot. The search for words finds the word hot, in the recipe for scrambled eggs, because there is a hot pan in it. So it votes for the eggs, loudly, and with a clear conscience. In our tidy shop, something like that did not happen. In ordinary language, words turn up everywhere by accident. So joining is not free. You win something in one place, and lose something in
             another.""", bars([("meaning alone, wishes", 5, "ok", "5 of 8"), ("joined, wishes", 3, "bad", "3 of 8"), ("joined, numbers", 4, "ok", "4 of 4")], w=250, top=8), "a hot pan is no remedy for a cold"),
        step("The waiter takes a second look", "The waiter takes a second look",
             """Now a waiter comes in, a small language model. They get the guest's wish and the four best dishes, and may choose one. With that, the wishes go up from three to five, and all the numbers stay right. Nine of twelve, more than with any search before. That is good. But look what happens with a dessert without chocolate. On the shortlist, there are chocolate cake, lemonade, apple tart and fish curry. Our waiter brings lemonade! At least there is no chocolate in it. But they have forgotten that it should be a dessert. A small model is like a trainee on the first
             day.""", bars([("by words", 4, "bad", "4 of 12"), ("by meaning", 5, "hi", "5 of 12"), ("joined", 7, "hi", "7 of 12"), ("with the waiter", 9, "ok", "9 of 12")], w=270, top=12, title="wishes and numbers together"), "better than before, but still a trainee"),
        step("How long is the shortlist", "How long should the list be?",
             """How many dishes should we show to the waiter? In the version by hand, it was simple: more is better, or at least not worse. With a real, small model, it is different. With one dish, there is nothing to choose, and three wishes are right. With two, it is six. With four or eight, it is only five. With a long menu, our trainee gets confused. You have to weigh up two things. If the list is short, the right dish may be missing. If it is long, there are more ways of being wrong. Where the best place is, no book will tell you. You have to try it out, with your own
             guests.""", bars([("1 dish", 3, "bad", "3 of 8"), ("2 dishes", 6, "ok", "6 of 8"), ("4 dishes", 5, "hi", "5 of 8"), ("8 dishes", 5, "hi", "5 of 8")], w=280, top=8, title="wishes that are fulfilled"), "a long menu confuses the trainee"),
        step("Where it is still wrong", "Where it is still wrong",
             """The most useful list is the one with the mistakes. There are three. Every time, the waiter brought lemonade, even to the guest with a cold. And every time, something better was on the shortlist: peppermint tea, chocolate cake, apple tart. So the searches have done their job, and the mistake lies with the waiter. That is good news, because now you know exactly where to repair. You could take a larger language model. Or a small network that has been trained for nothing else but this second look. Without this list, you would perhaps have spent a week improving the wrong
             part.""", dict(type="grid", rows=[["lemonade", "peppermint tea"], ["lemonade", "chocolate cake"], ["lemonade", "apple tart"]], row_labels=["a cold", "birthday", "no chocolate"], col_labels=["brought", "was on the list"], cell_w=135, marks={"0,0": "bad", "1,0": "bad", "2,0": "bad", "0,1": "ok", "1,1": "ok", "2,1": "ok"}), "now you know where to repair"),
        step("The waiter takes a second look", "What to remember",
             """To sum up. A search for words and one by meaning complement each other. If you join them, look at what gets better, and also at what gets worse. A second look can help a lot, but it is only as good as the one who takes it. A long shortlist is not always better. And look at the mistakes one by one, because they tell you which part you have to repair. So far, the answer was always in a single text. But what if it is spread over several of them? Who is the boss of the person who repaired the lift? For that, we need a net, and we build it
             next.""", flow(("two searches", "cold"), ("a shortlist", "hi"), ("a second look", "hi"), ("read the mistakes", "ok"), box_w=130), "measure every part by itself"),
    ]
