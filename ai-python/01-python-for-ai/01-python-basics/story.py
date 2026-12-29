"""The story of the shop: text becomes data, and data becomes an answer."""

from course import bars, flow, group, step
from demo import MORNING

TITLE = "Python Basics"
SUBTITLE = "A small shop's sales: lines of text become data, and data becomes an answer."
ABOUT = """
Every AI program begins in the same way: something arrives as text, it is turned into data, wrong lines are put aside, and the rest is
added up. This project does exactly that with one morning in a small shop, and shows the parts of Python that all later projects use:
functions, a class for data, lists, dictionaries and errors.

If you know another language, you will recognise everything here. Python only writes it with fewer signs: blocks are made by moving the text
to the right, and a type is a hint for the reader and for tools.
"""
WORDS = [("list", "values in a row, in order: `[3, 8, 5]`"),
         ("dictionary", "boxes with names: `{\"apple\": 250}`. Python goes straight to the right box, without searching."),
         ("dataclass", "a class that only holds data; Python writes the usual parts of it"),
         ("exception", "how a function says that it cannot go on; the caller may catch it"),
         ("type hint", "`count: int` says what is expected. Python itself does not check it.")]
CODE = ["Sale", "read_sale", "read_all", "income_by_item"]
CASES = [("Time, with a dictionary", "O(n)", "O(n)", "O(n) in practice"),
         ("Time, searching a list of names", "O(n), always the same item", "O(n · k), k different items", "O(n²), all items different"),
         ("Space", "O(1), one item", "O(k)", "O(n), all items different"),
         ("Quality of the data", "all lines can be read", "a few are put aside and shown", "most are wrong: then the answer means little")]
NOTE = """`n` is the number of sales. The demo counts it: for 10,000 sales, searching a list takes about ten thousand comparisons at best and
about fifty million at worst. In theory a dictionary can also have a very bad day, when all names fall into the same place, but Python makes that
very unlikely."""
MISTAKES = [("Counting money with decimal numbers, so that three times 0.10 is not exactly 0.30", "Count whole cents"),
            ("Stopping the whole program at the first bad line", "Put the line aside, go on, and say at the end how many there were"),
            ("Throwing bad lines away without a word", "Always show them: if half of them are gone, the answer is wrong"),
            ("Writing `except:` for every error", "Catch only the error that you expect, here `ValueError`")]
USE = ["Small amounts of data, up to about a million lines", "When you want to see and understand every step"]
AVOID = ["Big tables with many columns: the pandas project does that with less code", "Long calculations with numbers: NumPy is much faster"]
EXERCISES = [("Which item was sold the most often, whatever its price?", "Add up `sale.count` in place of `sale.total`. For this morning it is the apple, with 5."),
             ("The line `milk, two, 1.20` is lost. How could it be saved?", "A small dictionary `{\"one\": 1, \"two\": 2}` can be asked first. But decide carefully: "
              "guessing what somebody meant can also put wrong data into the answer."),
             ("How many comparisons does the list need for 20,000 items that are all different?",
              "About four times as many as for 10,000, almost 200 million: twice the data, four times the work.")]
SOURCES = ["The sales are made up for this project."]
HERO = 3


def steps():
    return [
        step("The till writes lines of text", "What brings in the most money?",
             """Imagine a small shop on a busy morning. For each sale, the till writes a line of text: the item, how many were sold, and the price of
             one. For example: apple, three, fifty cents. By noon there are six lines. The owner asks a simple question: which item brings in the most
             money? A person could work it out with a pencil. We want a program to do it, for six lines or for six million.""",
             dict(type="words", words=MORNING, wrap=460, size=18, title="the lines of the till"), "six lines of text, and one question"),
        step("A line becomes a sale", "Text becomes data",
             """The first problem is that a computer cannot calculate with text. For the computer, the line about the apples is only a row of letters. So we
             write a function. A function is a small machine with a name: something goes in, and something else comes out. Into this one goes a line of text.
             It cuts the line at the commas, and out comes a sale with three parts: the item is apple, the count is three, and the price is fifty cents.
             Now the computer can multiply. Three times fifty is one hundred and fifty cents.""",
             flow(("apple, 3, 0.50", None, "text"), ("read_sale", "hi", "a function"), ("apple · 3 · 50", "ok", "data")), "in goes text, out comes data"),
        step("One line makes no sense", "A line that makes no sense",
             """One of the six lines is a problem. Somebody has typed the word two, with letters, where a number belongs. The function cannot turn that into a
             number, so it reports an error. In Python, such an error is called an exception. Should the whole program stop because of one bad line? No. We
             put that line aside, go on with the others, and at the end we say honestly: five of six lines were read, and one was not. Real data
             always has such lines, and hiding them is one of the most common mistakes in the whole field.""",
             dict(type="words", words=MORNING, wrap=460, size=18, marks={str(i): "bad" if "two" in t else "ok" for i, t in enumerate(MORNING)}), "five are read, one is put aside"),
        step("One box for each item", "One box for each item",
             """Now we have five good sales, and we want the money for each item. Think of a shelf with boxes, and each box has a name on it. A sale of apples
             comes, so its money goes into the box called apple. Bread goes into the box called bread. When apples come again, the money goes into the same box
             as before. In Python, such a set of boxes with names is called a dictionary. You say the name, and Python goes straight to the right box. After
             all five sales, bread has six hundred cents, apple has two hundred and fifty, and milk has one hundred and twenty.""",
             group(dict(type="buckets", names=["apple", "bread", "milk"], buckets=[["150", "100"], ["200", "400"], ["120"]], marks={"0:1": "hi", "1:1": "hi"})),
             "each amount goes into the box with its name"),
        step("The answer", "The answer",
             """The last step is to put the boxes in order, with the highest amount first. And there is the answer for the owner. Bread brings in the most,
             with six euros. Apples follow with two euros fifty, and milk with one euro twenty. Notice something about the path we took. We read text,
             turned it into data, put aside what was wrong, added up, and sorted. Almost every program in artificial intelligence begins with these same
             five moves.""",
             bars([("bread", 6.0, "ok", "6.00"), ("apple", 2.5, None, "2.50"), ("milk", 1.2, None, "1.20")]), "bread brings in the most"),
        step("Why the boxes have names", "Good days and bad days",
             """Why did we use boxes with names, and not simply a list? Let us count, with ten thousand sales. In a list, Python has to look at one name after
             another until it finds the right one. At best, everything sold is the same item. Then the first look is enough, and it takes about ten thousand
             comparisons. On average, with a hundred different items, it takes a little more than half a million. At worst, every item is different, and it takes
             fifty million! With the dictionary it is ten thousand steps, every time, because Python never searches.""",
             bars([("best, same item", 9_999, "ok", "9,999"), ("average, 100 items", 504_900, "hi", "about half a million"), ("worst, all different", 49_995_000, "bad", "about 50 million"),
                   ("dictionary, always", 10_000, "ok", "10,000")], w=360), "the same answer, with very different work"),
        step("The answer", "What to remember",
             """To sum up. A function turns something into something else, here a line of text into a sale. A list keeps things in a row. A dictionary keeps
             them in boxes with names, and finds each box at once. An exception is how a function says that something is wrong, and we decide what
             happens then. Text, data, checking, adding up, answering: with these few tools you can already read any program in this course.""",
             flow("text", "data", ("check", "hi"), "add up", ("answer", "ok")), "the path of almost every AI program"),
    ]
