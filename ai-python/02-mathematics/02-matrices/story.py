"""The story of a bakery with a recipe book and three days of orders."""

from course import bars, flow, group, step

TITLE = "Matrices"
SUBTITLE = "A recipe book is a grid of numbers. Orders go in, and the shopping list comes out."
ABOUT = """
A matrix is a grid of numbers, but the best way to think of it is a machine: a list of numbers goes in, and another list comes out. A recipe book is such a
machine. Orders go in, and the shopping list comes out.

Every layer of a neural network is a matrix. The recipes are not written by a person there; they are learned. But the calculation is the one of this bakery.
"""
WORDS = [("matrix", "a grid of numbers with rows and columns"), ("matrix product", "each row of the left one meets each column of the right one: multiply place by place, add up"),
         ("shape", "rows by columns; for a product, the inner two numbers have to be the same"), ("transpose", "the grid turned, so that rows become columns"),
         ("identity", "the matrix that changes nothing"), ("inverse", "the matrix that undoes another one")]
CODE = ["times_vector", "times", "undo_two_by_two"]
CASES = [("Time for two n by n matrices", "O(n²) if one has mostly zeros", "O(n³)", "O(n³)"), ("Space", "O(n²)", "O(n²)", "O(n²)"),
         ("The way back", "columns that say different things: exact", "columns that are nearly the same: small errors grow large", "the same columns: there is no way back")]
NOTE = "There are cleverer ways than O(n³) in theory. In practice the speed comes from doing many multiplications at the same moment, which is what graphics chips are good at."
MISTAKES = [("Multiplying in the wrong order", "A times B is not B times A. Say aloud what goes in and what comes out."), ("Using `*` in NumPy for a matrix product", "`*` goes place by place; the product is `@`"),
            ("Guessing when shapes do not fit", "Write down both shapes. The inner numbers have to be the same.")]
USE = ["Many sums of the same kind at once", "Turning, stretching and mixing data", "Every layer of a neural network"]
AVOID = ["Grids that are almost all zeros: store only what is there"]
EXERCISES = [("How much flour and how many eggs for 3 breads and 2 cakes?", "200 · 3 + 100 · 2 = 800 grams, and 3 · 3 + 5 · 2 = 19 eggs."),
             ("A matrix with 3 rows and 4 columns is multiplied by one with 4 rows and 2 columns. Which shape comes out?", "3 by 2. The 4 in the middle disappears."),
             ("A pie needs 150 grams of flour and 2 eggs. What changes in the recipe book?", "It gets one more column, and every order gets one more number.")]
SOURCES = ["The recipes are made up. Do not bake them."]


def book(marks=None, title="recipes"):
    return dict(type="grid", rows=[["200", "100"], ["3", "5"]], row_labels=["flour", "eggs"], col_labels=["bread", "cake"], cell_w=76, cell_h=50, marks=marks or {}, title=title)


def col(values, title, mark=None, w=70):
    return dict(type="grid", rows=[[v] for v in values], cell_w=w, cell_h=50, marks={f"{i},0": mark for i in range(len(values))} if mark else {}, title=title)


def steps():
    return [
        step("A recipe book as a grid", "A recipe book as a grid",
             """A small bakery makes two things: bread and cake. For one bread it needs two hundred grams of flour and three eggs. For one cake it needs one hundred grams of flour and five eggs. We write this
             down as a grid. The columns are the two things we bake, bread and cake. The rows are what we have to buy, flour and eggs. So the grid has two rows and two columns. Such a grid is called a matrix. And now the question of
             every baker: when the orders come in, what do I have to buy?""", book(), "two rows, two columns"),
        step("One order", "Orders go in, a shopping list comes out",
             """On Friday, the guests order two breads and one cake. How much flour is that? Take the row for flour, two hundred and one hundred, and lay the order next to it, two and one. Multiply place by place, and add up: two hundred
             times two is four hundred, and one hundred times one is one hundred. Together that is five hundred grams. For the eggs we do the same with the other row: three times two, plus five times one, is eleven. So the order goes in,
             two and one, and the shopping list comes out, five hundred and eleven. That is why it helps to think of a matrix as a machine.""",
             group(book({"0,0": "hi", "0,1": "hi"}), col(["2", "1"], "order", "cold"), col(["500", "11"], "to buy", "ok"), vertical=False), "each row meets the order"),
        step("Three days at once", "Three days at once",
             """There are orders for three days: Friday, Saturday and Sunday. Do we need three calculations? We can write the orders side by side, one column for each day. That is a matrix too. Then every row of the recipe book meets
             every column of the orders, and out comes a table with a shopping list for each day. Friday needs five hundred grams of flour, Saturday also five hundred, and Sunday two hundred. This is called multiplying two matrices. It is nothing
             new. It is only the same small calculation, done for all days in one go.""",
             group(book(), dict(type="grid", rows=[["2", "1", "0"], ["1", "3", "2"]], col_labels=["Fri", "Sat", "Sun"], row_labels=["bread", "cake"], cell_w=56, cell_h=50, title="orders"),
                   dict(type="grid", rows=[["500", "500", "200"], ["11", "18", "10"]], col_labels=["Fri", "Sat", "Sun"], cell_w=64, cell_h=50, marks={f"{r},{c}": "ok" for r in (0, 1) for c in (0, 1, 2)}, title="to buy"), vertical=False),
             "one shopping list for each day"),
        step("The shapes have to fit", "The shapes have to fit",
             """Can we multiply any two grids? No. The recipe book has one column for each thing we bake. So the orders need one row for each thing we bake. The recipe book is two by two, and the orders are two by three. The two numbers in the
             middle are the same, so they fit, and the outer numbers give the shape of the result: two by three. The other way round, two by three meets two by two, and three is not two. It does not work, and it would not mean
             anything either. So with matrices, the order matters. When you program neural networks, most of your error messages will be about shapes. Just write the shapes down.""",
             flow(("2 by 2", None, "recipes"), ("2 by 3", None, "orders"), ("2 by 3", "ok", "shopping lists")), "the inner numbers must be the same"),
        step("Back from the shopping list to the order", "Can we go back?",
             """On another evening, the baker finds an empty kitchen: five hundred grams of flour and eleven eggs are gone. What was baked? We want to run the machine backwards. For many matrices there is a second one that undoes the first, called the inverse. We
             put in the shopping list, and out come two breads and one cake. But it does not always work. Imagine that bread and cake had exactly the same recipe. Then nobody could tell from the missing flour what was baked. When two
             columns say the same, there is no way back.""", flow(("2 breads, 1 cake", None), ("500 g, 11 eggs", "hi"), ("2 breads, 1 cake", "ok"), box_w=200), "there and back again"),
        step("What it costs", "The price of large grids",
             """What does it cost? For two grids of ten by ten, there are one hundred results, and each one needs ten multiplications. That makes a thousand. For a hundred by a hundred, it is a million. For a thousand by a thousand, it is a
             billion. So ten times the size is a thousand times the work. A language model multiplies grids of that size, again and again, for every single word it writes. This is why it needs special chips that can do thousands of small multiplications
             at the same moment.""", bars([("10 by 10", 3, None, "a thousand"), ("100 by 100", 6, "hi", "a million"), ("1000 by 1000", 9, "bad", "a billion")], w=300), "ten times the size, a thousand times the work"),
        step("One order", "What to remember",
             """To sum up. A matrix is a grid of numbers, and it works like a machine: a list goes in, and a list comes out. Each row meets the list, multiplies place by place, and adds up. With several lists side by side, you
             get several answers at once. The inner numbers of the shapes have to be the same. And large grids are expensive, because the work grows much faster than the size. In a recipe book, a person writes the numbers. In a neural network, they are
             learned. But the calculation stays the same.""", group(book(), col(["2", "1"], "order", "cold"), col(["500", "11"], "to buy", "ok"), vertical=False), "in goes a list, out comes a list"),
    ]
