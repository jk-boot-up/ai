# Tables with pandas: the story

**A whole year of weather records: looked at, cleaned in three sentences, and answered month by month.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A whole year in one file

![370 rows for 365 days](images/a-whole-year-in-one-file.svg)

*370 rows for 365 days*

A weather station has saved a whole year, day after day, in a simple text file. We want to know how warm each month was. Going through three hundred and seventy lines by hand is no fun. So we use pandas, a library for tables. One short command reads the file, and we have a table with two columns: the date and the temperature. But wait. A year has three hundred and sixty-five days, and the table has three hundred and seventy rows. Something is not right, and we have not even begun.

```text
the first lines of the file: ['date,degrees', '2025-01-01,-1.4', '2025-01-02,-0.7']
the table: 370 rows and 2 columns
```

## Look first

![four questions before any calculation](images/look-first.svg)

*four questions before any calculation*

Before we calculate anything, we ask the table four questions. How many rows are there? Three hundred and seventy. How many of them are there twice? Five. That explains the extra rows. How many days have no temperature? Twelve. And what are the smallest and the largest value? The largest is nine hundred and ninety-nine degrees. Three days have that number, and it only means that the thermometer was broken. These four questions take one minute, and they save you from most of the embarrassing mistakes.

```text
rows: 370
double rows: 5
gaps: 12
impossible: 3
smallest and largest value: -8.2 and 999
```

## Clean whole columns at once

![three sentences, each for the whole table](images/clean-whole-columns-at-once.svg)

*three sentences, each for the whole table*

With pandas you do not visit each row. You speak about a whole column. The first sentence says: drop the double rows. The next one says: keep a temperature only where it is possible, and make a gap everywhere else. The last one reads the month from each date and puts it into a new column. That is all. Now there is exactly one row for each day of the year. Fifteen days are gaps: the twelve from before, and the three broken ones. We do not hide them, and we do not turn them into zero.

```text
rows: 365
double rows: 0
gaps: 15
impossible: 0
```

## One answer for each month

![the average of each month in degrees](images/one-answer-for-each-month.svg)

*the average of each month in degrees*

Now we group the rows by month, as if we made twelve piles of cards. For each pile we ask for the average, and pandas leaves the gaps out by itself. The coldest month is January, about three degrees below zero, and the warmest is July, with almost twenty-three degrees. In between, the values climb in spring and fall in autumn, just as they should. That is a good sign. When an answer fits what you know about the world, you may begin to trust it. When it does not, look at the data again.

```text
month  days  average    min    max
Jan      31     -3.0   -8.2    1.6
Feb      28     -0.6   -4.7    4.6
Mar      28      2.6   -2.5    8.4
Apr      30      8.6    2.6   14.1
May      31     14.4    7.6   20.1
Jun      29     19.1   15.1   24.2
Jul      27     22.6   17.7   26.7
Aug      30     19.9   16.0   25.2
Sep      29     16.2    9.9   21.7
Oct      30     11.3    6.0   17.7
Nov      29      4.9   -0.1   11.5
Dec      28      0.4   -5.5    5.9
```

## Every question is one line

![compare, then count the yes answers](images/every-question-is-one-line.svg)

*compare, then count the yes answers*

From here, new questions are easy. Which days had frost? We compare the whole column with zero, and each day answers yes or no. Then we count the yes answers. Which was the hottest day? We ask for the largest temperature, and then for the date in the same row. Such a column of yes and no is called a mask, because it lets some rows through and covers the others. A good part of working with data is only this: comparing, counting, and looking up.

```text
the warmest month: Jul, the coldest: Jan
days with frost: 66
the hottest day: 24 July, with 26.7 degrees
```

## What three bad values do

![three broken values out of 370](images/what-three-bad-values-do.svg)

*three broken values out of 370*

Was the cleaning worth it? Let us work out the average of the whole year in both ways. Cleaned, it is about ten degrees. Not cleaned, it is about eighteen. Only three of almost four hundred values were broken, less than one in a hundred, and they nearly double the answer! An average is easily pulled away by a few extreme values. Remember that whenever somebody shows you an average without showing you the data.

```text
average of the year, not cleaned: 18.0
average of the year, cleaned:     9.7
```

## What to remember

![the same path for every table](images/what-to-remember.svg)

*the same path for every table*

To sum up. pandas holds a table with named columns, and you speak about whole columns, not about single rows. First look: how many rows, how many doubles, how many gaps, the smallest and the largest value. Then clean, and leave gaps as gaps. Then group, and calculate one answer for each group. The library saves you the typing. The thinking is still yours.

```text
month  days  average    min    max
Jan      31     -3.0   -8.2    1.6
Feb      28     -0.6   -4.7    4.6
Mar      28      2.6   -2.5    8.4
Apr      30      8.6    2.6   14.1
May      31     14.4    7.6   20.1
Jun      29     19.1   15.1   24.2
Jul      27     22.6   17.7   26.7
Aug      30     19.9   16.0   25.2
Sep      29     16.2    9.9   21.7
Oct      30     11.3    6.0   17.7
Nov      29      4.9   -0.1   11.5
Dec      28      0.4   -5.5    5.9
```

## Everything the demo prints

```text
A file becomes a table
  the first lines of the file: ['date,degrees', '2025-01-01,-1.4', '2025-01-02,-0.7']
  the table: 370 rows and 2 columns

Looking before calculating
  rows: 370
  double rows: 5
  gaps: 12
  impossible: 3
  smallest and largest value: -8.2 and 999

Three sentences clean it
  rows: 365
  double rows: 0
  gaps: 15
  impossible: 0

One answer for each month
  month  days  average    min    max
  Jan      31     -3.0   -8.2    1.6
  Feb      28     -0.6   -4.7    4.6
  Mar      28      2.6   -2.5    8.4
  Apr      30      8.6    2.6   14.1
  May      31     14.4    7.6   20.1
  Jun      29     19.1   15.1   24.2
  Jul      27     22.6   17.7   26.7
  Aug      30     19.9   16.0   25.2
  Sep      29     16.2    9.9   21.7
  Oct      30     11.3    6.0   17.7
  Nov      29      4.9   -0.1   11.5
  Dec      28      0.4   -5.5    5.9

Questions that need one line
  the warmest month: Jul, the coldest: Jan
  days with frost: 66
  the hottest day: 24 July, with 26.7 degrees

What it costs to skip the cleaning
  average of the year, not cleaned: 18.0
  average of the year, cleaned:     9.7
```

[Back to the project](../README.md)
