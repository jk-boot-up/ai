"""The story of the flats, now with the floor and the way to the station."""

from course import bars, flow, step

TITLE = "Linear Regression with scikit-learn"
SUBTITLE = "Size, floor and the way to the station: a fair price from three things at once."
ABOUT = """
A flat is more than its size. With the library, a model with three columns, or with three hundred, takes the same two lines of code as a model with one.

The numbers that it learns can be read like a price list. That is the great strength of a linear model, and also its trap: the numbers are easy to misread. This project shows two ways of doing that.
"""
WORDS = [("coefficient, or weight", "how much the price changes for one more in this column, while all others stay as they are"), ("mean absolute error", "by how much the model is usually wrong, in the unit of the price"), ("collinear", "two columns that say almost the same"), ("least squares", "the method that finds the numbers with the smallest squared mistakes")]
CODE = ["fit", "by_numpy", "usual_mistake"]
CASES = [("Time, n rows and k columns", "O(n · k²)", "O(n · k²)", "O(n · k²): heavy for many thousands of columns"), ("Space", "O(n · k)", "O(n · k)", "O(n · k)"), ("Mistake on new flats", "all that matters is in the table: only the noise is left", "here 16 thousand", "an important column is missing")]
MISTAKES = [("Comparing weights with different units", "One square metre and one minute are not the same. Compare what a usual difference does to the price."), ("Two columns that say the same", "The predictions stay good, but the single weights mean nothing. Leave one out."), ("Reading a weight as a cause", "It says what goes together in this table, and nothing more"), ("Words such as the district as numbers 1, 2, 3", "Make one yes or no column for each district")]
USE = ["Tables with a handful of columns, when people want to know why"]
AVOID = ["When columns work together in twisted ways: trees are better at that"]
EXERCISES = [("What does the model say about 80 square metres on floor 2, five minutes from the station?", "About 3.0 · 80 + 2.9 · 2 - 2.2 · 5 + 85, so roughly 320 thousand."), ("The true value for a floor is 4, but the model learned 2.9. Why?", "With 150 flats and a lot of noise, a small effect cannot be measured well. With 5,000 it is close."), ("How would you let the model know that the ground floor is special?", "Add a column that is 1 for the ground floor and 0 for all others.")]
SOURCES = ["The flats are made up."]
HERO = 1


def steps():
    return [
        step("Three columns and a price", "A flat is more than its size",
             """The line from size to price was a good start. But two flats of the same size can differ a lot. One is on the fifth floor, three minutes from the station. The other one is on the ground floor, half an hour away. So we write down more: the size, the floor, and the minutes to the station. That gives a table with three columns, and the price beside it. With one column, we had a line on a sheet of paper. With three columns, nobody can draw it any more. But the calculation does not
             mind.""", dict(type="grid", rows=[["73", "5", "3", "328"], ["76", "0", "29", "244"], ["98", "2", "15", "349"]], col_labels=["size", "floor", "minutes", "price"], cell_w=92, marks={f"{i},3": "hi" for i in range(3)}), "almost the same size, but very different prices"),
        step("From one column to three", "Does more knowledge help?",
             """We let the model learn from one hundred and fifty flats, and test it on five hundred new ones. If it knows only the size, it is usually wrong by twenty-three thousand. With the floor added, it is twenty-two, so that hardly helps. But when it also knows the way to the station, it is only sixteen. So the way to the station matters a lot, and the floor matters very little. And by the way, that is a cheap method to find out what is worth knowing: leave a column out, and see how much worse
             it gets.""", bars([("size", 23, None), ("and the floor", 22, None), ("and the station", 16, "ok")], w=330, title="usually wrong by, in thousands"), "on flats that it has never seen"),
        step("What the model has learned", "Read it like a price list",
             """What has the model learned? Four numbers, and you can read them like a price list. Start with eighty-five thousand. Add three thousand for each square metre. Add almost three for each floor. And take away a bit more than two for each minute to the station. That is the whole model. You can check it with a pencil, and you can explain it to your grandmother. With the huge models that come later, nobody can do that. So if a simple model is good enough, be glad, and
             take it.""", bars([("each square metre", 3.0, "ok", "+3.0"), ("each floor", 2.9, "ok", "+2.9"), ("each minute", -2.2, "bad", "-2.2")], w=300, title="in thousands"), "the whole model, as a price list"),
        step("The largest number is not the most important one", "Three is not three",
             """Now watch out for a trap. One square metre counts three thousand, and one floor counts nearly three as well. So are they equally important? No! Sizes differ by dozens of square metres from flat to flat, but floors only by one or two. So the size moves the price by about seventy-eight thousand, and the floor by only five. The number alone tells you nothing, as long as you do not know the unit. Ask: how much does the price move, when this column moves as much as it usually
             does?""", bars([("size", 78, "ok"), ("station", 19, "hi"), ("floor", 5, None)], w=330, title="how much it moves the price, in thousands"), "what a usual difference does"),
        step("Two columns that say the same", "Two columns that say the same",
             """The other trap is even nastier. Somebody adds the size once more, but in square feet. Now the model has the same knowledge twice. What does it do? It gives almost nothing to the square metres, and everything to the square feet. The predictions are still fine. But whoever reads the price list will think: size does not matter! That is wrong, of course. When two columns say the same, the model cannot know which one deserves the credit. So before you believe the numbers, look for
             twins, and send one of them away.""", bars([("size alone", 3.0, "ok", "3.0"), ("size, with its twin", .1, "bad", "0.1")], w=320), "thousands for each square metre"),
        step("What the model has learned", "What to remember",
             """To sum up. A linear model takes several columns at once, gives each one a number, and adds everything up. More columns can help, but only if they say something new. You can read the numbers like a price list, and that is worth a lot. But mind the units, because the largest number is not always the most important one. And if two columns say the same, their numbers mean nothing. Test on new examples, as always. Many tasks in real offices need nothing more than
             this.""", flow(("three columns", "cold"), ("one number for each", "hi"), ("a price", "ok"), box_w=190), "multiply, add up, done"),
    ]
