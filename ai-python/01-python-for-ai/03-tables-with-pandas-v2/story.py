"""The story of a year of weather in one table."""

from course import bars, flow, step
from weather import by_month, clean, read, year_as_text

TITLE = "Tables with pandas"
SUBTITLE = "A whole year of weather records: looked at, cleaned in three sentences, and answered month by month."
ABOUT = """
pandas is the library that Python uses for tables. You say what you want for a whole column, and pandas does it for every row. This project takes a year
of weather records, with the usual troubles in them, and ends with one small table: an answer for each month.

The decisions are the same as in the form written by hand. pandas saves the typing, not the thinking.
"""
WORDS = [("DataFrame", "a table in pandas: columns with names, and rows"), ("Series", "one column of it"), ("NaN", "how pandas writes a gap: not a number"),
         ("mask", "a column of yes and no, used to choose rows"), ("groupby", "split the rows into groups, calculate for each, put together")]
CODE = ["troubles", "clean", "by_month"]
CASES = [("Time for n rows", "O(n)", "O(n) to group with few groups", "O(n log n) where rows have to be sorted"), ("Space", "O(n)", "O(n)", "often two or three times the file, because steps make copies"),
         ("Quality", "all days there", "15 gaps of 365 days: the averages hardly move", "a month with one single value: its average says little, so always show the count")]
MISTAKES = [("Showing only the average", "Show the number of values too: an average of one day is no average"), ("Filling gaps with `fillna(0)` out of habit", "Leave them: pandas leaves gaps out of sums and averages by itself"),
            ("Months in the order of the alphabet, beginning with April", "Give the column an order, as `pd.Categorical` does"), ("Going through the rows with a loop", "Say it for the whole column")]
USE = ["Tables that fit into the memory, up to some millions of rows", "Dates, names, gaps, files of other programs"]
AVOID = ["Pure number work: NumPy is simpler and faster", "Data much larger than the memory: use a database, or read it in pieces"]
EXERCISES = [("How many days were warmer than 20 degrees?", "`(table[\"degrees\"] > 20).sum()`"), ("Which month had the greatest difference between its warmest and coldest day?",
              "`(answer[\"max\"] - answer[\"min\"]).idxmax()`"), ("How would you fill each gap with the average of its month?", "`table[\"degrees\"].fillna(table.groupby(\"month\", observed=True)[\"degrees\"].transform(\"mean\"))`")]
SOURCES = ["McKinney, *Data Structures for Statistical Computing in Python*, 2010.", "The records are made up for this project."]
HERO = 3


def steps():
    answer = by_month(clean(read(year_as_text())))
    mean = {m: round(float(v), 1) for m, v in answer["mean"].items()}
    ok = {"warmest": max(mean, key=mean.get), "coldest": min(mean, key=mean.get)}
    return [
        step("A file becomes a table", "A whole year in one file",
             """A weather station has saved a whole year, day after day, in a simple text file. We want to know how warm each month was. Going through three hundred and
             seventy lines by hand is no fun. So we use pandas, a library for tables. One short command reads the file, and we have a table with two columns: the date
             and the temperature. But wait. A year has three hundred and sixty-five days, and the table has three hundred and seventy rows. Something is not right, and
             we have not even begun.""", flow(("weather file", None, "text"), ("read", "hi", "one command"), ("table", "ok", "370 rows, 2 columns")), "370 rows for 365 days"),
        step("Looking before calculating", "Look first",
             """Before we calculate anything, we ask the table four questions. How many rows are there? Three hundred and seventy. How many of them are there twice? Five. That
             explains the extra rows. How many days have no temperature? Twelve. And what are the smallest and the largest value? The largest is nine hundred and
             ninety-nine degrees. Three days have that number, and it only means that the thermometer was broken. These four questions take one minute, and they save
             you from most of the embarrassing mistakes.""", bars([("rows", 370, None), ("double rows", 5, "bad"), ("gaps", 12, "hi"), ("impossible", 3, "bad")], w=340), "four questions before any calculation"),
        step("Three sentences clean it", "Clean whole columns at once",
             """With pandas you do not visit each row. You speak about a whole column. The first sentence says: drop the double rows. The next one says: keep a temperature
             only where it is possible, and make a gap everywhere else. The last one reads the month from each date and puts it into a new column. That is all. Now
             there is exactly one row for each day of the year. Fifteen days are gaps: the twelve from before, and the three broken ones. We do not hide them, and we
             do not turn them into zero.""", flow("drop doubles", "impossible to gap", ("add the month", "ok")), "three sentences, each for the whole table"),
        step("One answer for each month", "One answer for each month",
             f"""Now we group the rows by month, as if we made twelve piles of cards. For each pile we ask for the average, and pandas leaves the gaps out by itself. The
             coldest month is {dict(Jan='January', Feb='February', Dec='December')[ok['coldest']]}, about three degrees below zero, and the warmest is {dict(Jul='July', Aug='August', Jun='June')[ok['warmest']]}, with
             almost twenty-three degrees. In between, the values climb in spring and fall in autumn, just as they should. That is a good sign. When an answer fits what
             you know about the world, you may begin to trust it. When it does not, look at the data again.""",
             bars([(m, v, "cold" if v < 6 else "bad" if v > 17 else "hi") for m, v in mean.items()], w=360, bar_h=20, top=24), "the average of each month in degrees"),
        step("Questions that need one line", "Every question is one line",
             """From here, new questions are easy. Which days had frost? We compare the whole column with zero, and each day answers yes or no. Then we count the yes
             answers. Which was the hottest day? We ask for the largest temperature, and then for the date in the same row. Such a column of yes and no is called a mask,
             because it lets some rows through and covers the others. A good part of working with data is only this: comparing, counting, and looking up.""",
             flow("whole column", ("compare", "hi"), "yes or no", ("count", "ok")), "compare, then count the yes answers"),
        step("What it costs to skip the cleaning", "What three bad values do",
             """Was the cleaning worth it? Let us work out the average of the whole year in both ways. Cleaned, it is about ten degrees. Not cleaned, it is about eighteen. Only
             three of almost four hundred values were broken, less than one in a hundred, and they nearly double the answer! An average is easily pulled away
             by a few extreme values. Remember that whenever somebody shows you an average without showing you the data.""",
             bars([("cleaned", 10.0, "ok", "about 10"), ("not cleaned", 18.3, "bad", "about 18")], w=320), "three broken values out of 370"),
        step("One answer for each month", "What to remember",
             """To sum up. pandas holds a table with named columns, and you speak about whole columns, not about single rows. First look: how many rows, how many doubles, how
             many gaps, the smallest and the largest value. Then clean, and leave gaps as gaps. Then group, and calculate one answer for each group. The library saves you
             the typing. The thinking is still yours.""", flow("look", ("clean", "hi"), "group", ("answer", "ok")), "the same path for every table"),
    ]
