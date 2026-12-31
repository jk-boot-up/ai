"""The story of a tool shop, whose customers ask with exact numbers or with other words."""

from course import bars, flow, step

TITLE = "Better Retrieval"
SUBTITLE = "One search knows every article number, and the other one understands what is meant. Joined together, they find 15 of 16 pages. And an expensive judge does not help at all."
ABOUT = """
The search by meaning is wonderful, until somebody asks for the BX-210 and gets the BX-220. The old search for words is wonderful, until somebody uses other words. Each of them is good where the other one is weak.

This project joins both, with Lucene for the words and a small model for the meaning. Then it lets a language model take a second look, and measures honestly whether that was worth it.
"""
WORDS = [("hybrid search", "searching for words and by meaning at the same time"), ("BM25", "how Lucene counts words: rare ones count much more than frequent ones"), ("reciprocal rank fusion", "joining lists by their ranks, not by their points"), ("reranking", "a second, closer look at the first few results"), ("stop words", "small words that are everywhere, such as the and of")]
CODE = ["BothFinder.find", "WordFinder.find", "Judge.find"]
CASES = [("In first place, of 16", "15, joined", "13, by meaning", "12, by words"), ("One question to n pages", "O(n) for the meaning, and very little for the words", "O(n)", "O(n), and a call to the large model for the judge"), ("Joining two lists of k results", "O(k log k)", "O(k log k)", "O(k log k)")]
NOTE = "The simple rival is each search on its own. The search by meaning had every right page among the first three. If you give three pages to the model anyway, it may be enough."
MISTAKES = [("Adding up the points of both searches", "They count in different ways. Only compare the ranks"), ("Judging with a model that is too small", "Here, it did not get a single question more right, and costs a call each time"), ("Collecting only questions that suit you", "Ask the same for every machine, or you deceive yourself"), ("Leaving small words in the search", "Then the word it finds half of the shop")]
USE = ["Texts with numbers, names or codes, and customers who ask freely"]
AVOID = ["When one search alone already passes your exam"]
BEFORE = [("Optional: use the real models", "Everything runs with recorded answers. If you want to ask questions of your own, install Ollama from ollama.com, and fetch both models once. The downloads have 1.4 GB and 45 MB.", "ollama pull qwen3:1.7b\nollama pull all-minilm\nLIVE=1 ./run.sh")]
TROUBLE = [("`This question is not on the tape`", "You changed a question or a page. Start Ollama, and run it with `LIVE=1`.")]
EXERCISES = [("The question about the big machine is right by meaning, and wrong when joined. How can that happen?", "The words push another page up, because they share a word like machine. Joining helps on average, not in every single case."), ("How would you make sure that an exact article number always wins?", "Look for such numbers with ordinary Java first. If exactly one page has it, take that one."),
             ("When could the judge be worth it?", "With a larger model, or with one that was trained for exactly this job. The exam will tell.")]
SOURCES = ["The shop and its pages are invented. The words are searched by Apache Lucene, the meaning comes from all-MiniLM, and the judge is Qwen3. All results are counted."]
HERO = 3


def steps():
    return [
        step("Each has a weakness", "A shop with two assistants",
             """You have a shop for tools, with help pages for every machine. Customers ask on your website, and the search should find the right page. We have two searches. Imagine them as two shop assistants. One of them knows all the article numbers by heart, and otherwise understands very little. The other one listens, and knows what you mean, but is hopeless with numbers. You surely know both types. Until now, we have always relied on the second one, the search by meaning. Let us see what happens when a customer comes with a number.""",
             dict(type="grid", rows=[["very good", "weak"], ["weak", "very good"]], row_labels=["words", "meaning"], col_labels=["exact numbers", "other words"], marks={"0,0": "ok", "0,1": "bad", "1,0": "bad", "1,1": "ok"}), "each is good where the other one is weak"),
        step("Each has a weakness", "The wrong drill",
             """How long does this drill have to charge? There are four drills in the shop, and their names differ only in the number. For the search by meaning, they all lie at almost the same place on the map. So for two of the four, it brings the page of another drill. That is a nasty mistake! The answer sounds perfectly right, only the time is wrong. The search for words never makes this mistake. The number is either there, or it is not. But then somebody asks: it is broken, who can fix it? And the page is called repairs. Not a single common word, and nothing is found.""",
             dict(type="grid", rows=[["right", "wrong drill"], ["nothing", "Repairs"]], row_labels=["BX-210 charging?", "who can fix it?"], col_labels=["words", "meaning"], marks={"0,0": "ok", "0,1": "bad", "1,0": "bad", "1,1": "ok"}), "the wrong page, and it sounds right"),
        step("Together", "Only the rank counts",
             """So let both of them search, and join the results. But how? One of them gives points from zero to one, and the other one gives seven, or twelve. You cannot simply add that up. It would be like adding metres and kilograms. The trick is to forget the points, and only look at the rank. First place in a list brings the most, second place a little less, and so on. Then we add up what each page has received from both lists. A page that is quite high in both usually wins. In Java, that is a map and one short loop.""",
             flow(("words: ranks", "cold"), ("add up", "hi"), ("meaning: ranks", "cold")), "forget the points, compare the ranks"),
        step("Together", "Fifteen of sixteen",
             """And does it help? We ask the same question for every drill, every saw, and every error. Then six questions in other words. That makes sixteen. It is important to do this for all of them, and not only for the ones that suit us. The words alone get twelve right. The meaning alone gets thirteen. And both together get fifteen! The numbers now come from one of them, and the understanding from the other. That is why nearly every serious search today works like this. It costs very little, because the search for words is incredibly fast.""",
             bars([("words", 12, "hi", "12 of 16"), ("meaning", 13, "hi", "13 of 16"), ("both", 15, "ok", "15 of 16")], w=280, title="in first place"), "together better than each alone"),
        step("Together", "The expensive judge",
             """There is one more idea that is often recommended. Let a language model take a second look at the first three pages, and choose the best one. That sounds sensible. A judge, who really reads. So we try it, and count. Fifteen of sixteen, exactly as before. Not one more! For the one difficult question, it even chose something quite absurd. And every question now costs a call to the large model. So it goes out again. With a larger judge, or one that was trained for this, it may be different. But you should only keep what the exam has confirmed.""",
             bars([("both", 15, "ok", "15 of 16, fast"), ("and a judge", 15, "bad", "15 of 16, slow")], w=230, title="in first place"), "more effort, and nothing gained"),
        step("What is still wrong", "A small loss",
             """If you look closely, joining has also cost something. I only need a big machine once. The search by meaning knew at once: rental. After joining, the page about repairs is in front, because the word machine is in it. So the assistant with the numbers has talked the other one into a mistake. That happens. Joining helps on average, and not in each single case. By the way, by meaning alone, the right page was always among the first three. So if you give your model three pages to read anyway, you may not need any of this. Look at your own exam, and then decide.""",
             dict(type="grid", rows=[["Rental", "Repairs"]], row_labels=["a big machine, once"], col_labels=["meaning alone", "joined"], marks={"0,0": "ok", "0,1": "bad"}), "better on average, not always"),
        step("Together", "What to remember",
             """To sum up. A search for words is unbeatable for numbers and names. A search by meaning understands people who use other words. Let both of them search, and join the lists by their ranks, never by their points. In our shop, that brought fifteen of sixteen, more than each of them alone. A judge on top brought nothing, so we left it out. Build your exam in such a way that it does not flatter you: the same question for everything on the shelf. And then keep only what makes the number better, and not what sounds clever.""",
             flow(("words", "cold"), ("and meaning", "cold"), ("joined by rank", "hi"), ("then count", "ok")), "keep what the exam confirms"),
    ]
