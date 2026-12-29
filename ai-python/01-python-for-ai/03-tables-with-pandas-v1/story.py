"""The story of a weather table with three hidden troubles."""

from course import bars, flow, step

TITLE = "Tables, by Hand"
SUBTITLE = "Weather records with a gap, a double row and a broken thermometer: cleaned, and then grouped by month."
ABOUT = """
Most data in the world comes as a table: rows and columns. And most tables have mistakes in them. This project cleans a small table of
temperatures, and answers one question with it: how warm is each month on average?

Everything is written out without a library, so that each decision can be seen. The second form of this project does the same with pandas, the
library that everybody uses for tables.
"""
WORDS = [("row, column", "a row is one record, here one day; a column is one kind of value, here the temperature"),
         ("missing value", "a place in the table where nothing is known. It is not the same as zero."),
         ("outlier", "a value far away from all others. It may be a mistake, or the most interesting value of all."),
         ("group by", "split the rows into groups, calculate something for each group, and put the answers together")]
CODE = ["read_table", "drop_doubles", "drop_impossible", "group_by_month", "averages"]
CASES = [("Time for n rows", "O(n)", "O(n)", "O(n)"), ("Space", "O(n)", "O(n)", "O(n): a set of all rows to find doubles"),
         ("Quality", "clean data: the answer is right", "a few gaps: slightly off", "one wild value: July becomes 221 degrees")]
MISTAKES = [("Filling gaps with zero", "Leave them out, or fill them with something sensible, such as the average, and say so"),
            ("Deleting every value that looks odd", "Only what cannot be true. A very hot day may be real."),
            ("Cleaning in the original file", "Keep the original, and clean with a program that can run again")]
USE = ["Learning what a library does for you", "Small tables where every rule matters"]
AVOID = ["Real work with large tables: use pandas, as in the second form"]
EXERCISES = [("What is the warmest day of each month?", "Use `max(values)` in place of the average: 5 in January and 28 in July."),
             ("The gap on January 2 could be filled with the average of the two days beside it. What would it be?", "(2 + -4) / 2 = -1 degree."),
             ("How do you notice a 999 without knowing that it is there?", "Always look at the smallest and the largest value of each column first.")]
SOURCES = ["The records are made up for this project."]
HERO = 3
DAYS = ["Jan 1", "Jan 2", "Jan 3", "Jan 4", "Jul 1", "Jul 2", "Jul 2", "Jul 3", "Jul 4"]
VALUES = ["2", "gap", "-4", "5", "24", "28", "28", "999", "26"]


def table(marks=None, values=VALUES, days=DAYS):
    return dict(type="grid", rows=[[v] for v in values], row_labels=days, col_labels=["degrees"], cell_w=110, cell_h=36, marks={f"{r},0": m for r, m in (marks or {}).items()})


def steps():
    return [
        step("The table as it arrives", "Nine rows, and one question",
             """Somebody gives you a table with the weather of a few days, and asks: how warm is it on average in January, and in July? The table has nine rows. Each
             row is one day: the month, the day, and the temperature in degrees. In January there are the values two, then nothing, then minus four, then five. In
             July there are twenty-four, twenty-eight, twenty-eight again, nine hundred and ninety-nine, and twenty-six. Did you notice that something is
             wrong? A program does not notice anything by itself.""", table(), "nine rows, one for each day"),
        step("The answer without cleaning", "An answer that cannot be true",
             """Let us first do what a careless program does, and simply work out the averages. January gets one degree. That sounds fine. July gets two hundred and
             twenty-one degrees. That is hotter than boiling water! The program did not complain, because the sum was right. Only the data was wrong. This is
             the most important lesson about data: a wrong answer looks just as neat as a right one. So before we calculate, we look, and we clean.""",
             bars([("January", 1, None), ("July", 221, "bad")], w=340), "correct sums, wrong data"),
        step("Cleaning, one trouble at a time", "Three troubles, three decisions",
             """There are three troubles. The first is a row that appears twice: the second of July. Somebody saved it two times, so we keep only one of them. The next
             is the temperature of nine hundred and ninety-nine. No place on earth is that hot. Old machines write such a number when they are broken. We do not
             know the true value, so we turn it into a gap. And that brings us to the last trouble: gaps. The second of January has no temperature at all. We
             leave it empty. Not knowing is different from zero, and we are honest about it.""", table({1: "cold", 6: "bad", 7: "bad"}), "a gap, a double row, and an impossible value"),
        step("Split, calculate, put together", "Split, calculate, put together",
             """Now to the question. Imagine that each row is a card. We make one pile of cards for each month. That is the splitting. The pile for January has two,
             minus four and five. The pile for July has twenty-four, twenty-eight and twenty-six. Then we calculate something for each pile. January adds up to three,
             and July to seventy-eight. Each pile has three cards, so we divide by three. At the end we put the answers together in one small table. This way of
             working is called group by, and it answers a surprising number of questions.""",
             dict(type="buckets", names=["January", "July"], buckets=[["2", "-4", "5"], ["24", "28", "26"]], marks={}), "one pile of cards for each month"),
        step("The answer after cleaning", "The answer that can be trusted",
             """After cleaning, January has an average of one degree, and July has twenty-six. Now July feels like July. Notice that January did not change, although it
             had a gap. We left the gap out, both in the sum and when we counted the days. If you forget the second part, and divide by four
             in place of three, the answer is wrong again, and nobody will notice.""", bars([("January", 1, "ok"), ("July", 26, "ok")], w=340), "one degree and twenty-six degrees"),
        step("What a wrong filling does", "Why not simply write zero?",
             """Many people fill a gap with zero, because it is quick. What does that do? January then has four values, two, zero, minus four and five, and the average falls
             from one degree to three quarters of a degree. That is a small mistake. But imagine the gap in July: a zero in the middle of summer would pull the
             average down from twenty-six to under twenty. A gap filled with zero is an invention, not a measurement.""",
             bars([("gap left out", 1.0, "ok", "1.00"), ("gap as zero", 0.75, "bad", "0.75")], w=300), "an invented zero changes the answer"),
        step("Split, calculate, put together", "What to remember",
             """To sum up. Look at the data before you calculate, above all at the smallest and the largest value. Remove rows that were saved twice. Turn values that cannot
             be true into gaps, and never pretend that a gap is zero. Then split the rows into piles, calculate one answer for each pile, and put the answers
             together. A wrong answer looks as neat as a right one, so cleaning is not a chore before the work. It is the work.""",
             flow("look", ("clean", "hi"), "split", "calculate", ("combine", "ok")), "the way from a table to an answer"),
    ]
