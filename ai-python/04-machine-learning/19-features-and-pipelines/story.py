"""The story of a treasurer and a messy table."""

from course import bars, flow, step

TITLE = "Features and Pipelines"
SUBTITLE = "Holes, three spellings of the same city, dates as text. One recipe turns the mess into a model that you can trust."
ABOUT = """
In films, people train models. In real life, they clean tables. Real data have holes, typing mistakes and columns that say nothing in the form they are in.

A pipeline puts all of this work into one recipe: fill, tidy, change, learn. It is learned as a whole, tested as a whole and stored as a whole. So the kitchen for the exam is the same as the kitchen for real life.
"""
WORDS = [("feature", "a column that the model gets to see"), ("imputing", "filling a hole, for example with the median"), ("one-hot", "a word becomes several columns, one for each possible value"), ("pipeline", "all steps in a fixed order, as one object"), ("leakage", "something from the exam slips into the learning"), ("feature engineering", "making columns that say what matters")]
CODE = ["tidy_words", "years_since", "recipe", "careless", "mark"]
CASES = [("Time to prepare, n rows, k columns", "O(n · k)", "O(n · k)", "O(n · k · log n) for the medians"), ("Time for one new row", "O(k)", "O(k)", "O(k)"), ("Space", "O(k)", "O(n · values) while learning, without the zeros", "a word column in which every value is different: one new column for each row")]
NOTE = "How good the result is depends more on the columns than on the model."
MISTAKES = [("Filling holes before splitting", "The median then knows the exam. Inside the recipe, it cannot happen."), ("Throwing away rows with holes", "Here, a third of all members would be lost, and perhaps a special third"), ("Preparing by hand, once for learning and once for later", "Sooner or later, the two will differ. Store the recipe and not only the model.")]
USE = ["Always, as soon as a table comes from real life"]
AVOID = ["Clever columns that nobody understands, for a gain that nobody notices"]
EXERCISES = [("Why is \"the age is missing\" a column of its own?", "Whoever does not tell their age may be different from the others. So the hole itself can be useful."), ("Why does the city become three columns, and not the numbers 1, 2 and 3?", "Zurich is not three times Bern. Numbers would claim an order that does not exist."), ("What happens with a member from Geneva?", "All city columns are zero, and the rest decides.")]
SOURCES = ["The members are made up."]
HERO = 2


def steps():
    return [
        step("A messy table", "A messy table",
             """The treasurer of a sports club wants to know who will stay for another year. She has a table with fifteen hundred members. But look at it! One age is missing, and there is an income without a number. Basel is written in capital letters here, and in small ones there. For the computer, those are different cities. There are nine spellings for only three cities. And when somebody joined is written as a text. This is what nearly all real tables look like. Nobody shows you that in the
             brochure.""", dict(type="grid", rows=[["54", "2630", "Basel", "cat", "2021-11-12"], ["32", "", "ZURICH", "dog", "2023-08-04"], ["18", "5050", "BASEL", "", "2019-03-28"]], col_labels=["age", "income", "city", "pet", "since"], cell_w=98, marks={"1,1": "bad", "2,3": "bad", "1,2": "hi", "2,2": "hi", "0,4": "hi", "1,4": "hi", "2,4": "hi"}), "holes, spellings, and dates as text"),
        step("Throw it all away?", "Throw it all away?",
             """The quickest way is to throw away every row with a hole, and to use only the columns with numbers. Then nine hundred and sixty-four of fifteen hundred members are left. More than a third is gone! And the model is right in sixty-eight percent. That sounds acceptable, until you notice that sixty-seven percent of the members stay anyway. So whoever always says yes is nearly as good. We have thrown away exactly what was worth
             knowing.""", bars([("always say yes", 67, None, "67%"), ("numbers, whole rows", 68, "bad", "68%")], w=290, top=100), "a third of the rows is gone, for nothing"),
        step("The recipe", "One recipe for everything",
             """So we do it properly, and write a recipe. Holes in the numbers are filled with the median, and we also note down that there was a hole. The names of the cities all get the same spelling. Then each city becomes a column of its own, with a one or a zero. The date becomes the number of years. In the end, five messy columns have become twelve clean ones, and the model learns from those. All rows may stay. Now it is right in seventy-seven
             percent.""", flow(("fill the holes", "cold"), ("tidy the words", "cold"), ("dates to years", "cold"), ("learn", "ok"), box_w=135), "every row goes through the same kitchen"),
        step("The recipe", "Why in one piece?",
             """Why do we put all this into one object, and not simply do it beforehand? Because the recipe also has to learn. The median, for example, is learned from the data. If you calculate it before the exam, from all the rows, then the exam has a small share in it. That is cheating, even if nobody meant it. If everything is in one recipe, the library learns it anew for each exam, only from the rows that it may see. So the mistake cannot happen at all.""",
             flow(("rows to learn", "cold"), ("recipe + model", "hi"), ("rows of the exam", "ok"), box_w=165), "the exam stays outside of the kitchen"),
        step("What each part is worth", "What is each part worth?",
             """Was the work worth it? We leave out one part of the recipe after the other. Without the numbers, it is still seventy-four percent. Without the date, seventy-two. And without the words, that is, without city and pet, only seventy. So the most valuable columns were just those that the hasty person had thrown away! No clever model can make up for that. Good columns are worth more than a famous name.""",
             bars([("everything", 77, "ok", "77%"), ("without the numbers", 74, None, "74%"), ("without the dates", 72, "hi", "72%"), ("without the words", 70, "bad", "70%")], w=280, top=100), "the words were the most valuable part"),
        step("A new member, never seen before", "A surprise at the door",
             """Then a new member comes, and of course everything is different. She does not want to tell her age. And she lives in Geneva, a city that the model has never seen. A badly built program would now stop with an error, at the weekend, when nobody is there. The recipe stays calm. The hole is filled, and for an unknown city, all the city columns stay at zero. She will stay with ninety-one percent, mostly because she has been in the club for years, and has a
             dog.""", flow(("no age, from Geneva", "bad"), ("the same recipe", "hi"), ("stays: 91%", "ok"), box_w=175), "holes and unknown words do not stop it"),
        step("Take the recipe along", "What to remember",
             """To sum up. Real tables are messy, and cleaning them is most of the work. Do not throw away rows with holes, fill them, and note that there was a hole. Turn words into columns, and dates into something with a meaning. Put all steps and the model into one recipe. Then nothing from the exam can slip in, and you can store it, take it along, and get exactly the same answers later. And remember that a good column is worth more than a clever
             model.""", flow(("a messy table", "bad"), ("one recipe", "hi"), ("a model to trust", "ok"), box_w=165), "fill, tidy, change, learn"),
    ]
