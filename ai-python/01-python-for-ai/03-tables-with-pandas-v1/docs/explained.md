# Tables, by Hand: the story

**Weather records with a gap, a double row and a broken thermometer: cleaned, and then grouped by month.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Nine rows, and one question

![nine rows, one for each day](images/nine-rows-and-one-question.svg)

*nine rows, one for each day*

Somebody gives you a table with the weather of a few days, and asks: how warm is it on average in January, and in July? The table has nine rows. Each row is one day: the month, the day, and the temperature in degrees. In January there are the values two, then nothing, then minus four, then five. In July there are twenty-four, twenty-eight, twenty-eight again, nine hundred and ninety-nine, and twenty-six. Did you notice that something is wrong? A program does not notice anything by itself.

```text
Jan 1: 2
Jan 2: gap
Jan 3: -4
Jan 4: 5
Jul 1: 24
Jul 2: 28
Jul 2: 28
Jul 3: 999
Jul 4: 26
```

## An answer that cannot be true

![correct sums, wrong data](images/an-answer-that-cannot-be-true.svg)

*correct sums, wrong data*

Let us first do what a careless program does, and simply work out the averages. January gets one degree. That sounds fine. July gets two hundred and twenty-one degrees. That is hotter than boiling water! The program did not complain, because the sum was right. Only the data was wrong. This is the most important lesson about data: a wrong answer looks just as neat as a right one. So before we calculate, we look, and we clean.

```text
Jan: 1.0 degrees on average
Jul: 221.0 degrees on average
```

## Three troubles, three decisions

![a gap, a double row, and an impossible value](images/three-troubles-three-decisions.svg)

*a gap, a double row, and an impossible value*

There are three troubles. The first is a row that appears twice: the second of July. Somebody saved it two times, so we keep only one of them. The next is the temperature of nine hundred and ninety-nine. No place on earth is that hot. Old machines write such a number when they are broken. We do not know the true value, so we turn it into a gap. And that brings us to the last trouble: gaps. The second of January has no temperature at all. We leave it empty. Not knowing is different from zero, and we are honest about it.

```text
rows: 9, without the double one: 8
the 999 becomes a gap, because no day is that hot
gaps now: 2, and they stay gaps
```

## Split, calculate, put together

![one pile of cards for each month](images/split-calculate-put-together.svg)

*one pile of cards for each month*

Now to the question. Imagine that each row is a card. We make one pile of cards for each month. That is the splitting. The pile for January has two, minus four and five. The pile for July has twenty-four, twenty-eight and twenty-six. Then we calculate something for each pile. January adds up to three, and July to seventy-eight. Each pile has three cards, so we divide by three. At the end we put the answers together in one small table. This way of working is called group by, and it answers a surprising number of questions.

```text
Jan: ['2', '-4', '5'] add up to 3, divided by 3
Jul: ['24', '28', '26'] add up to 78, divided by 3
```

## The answer that can be trusted

![one degree and twenty-six degrees](images/the-answer-that-can-be-trusted.svg)

*one degree and twenty-six degrees*

After cleaning, January has an average of one degree, and July has twenty-six. Now July feels like July. Notice that January did not change, although it had a gap. We left the gap out, both in the sum and when we counted the days. If you forget the second part, and divide by four in place of three, the answer is wrong again, and nobody will notice.

```text
Jan: 1.0 degrees on average
Jul: 26.0 degrees on average
```

## Why not simply write zero?

![an invented zero changes the answer](images/why-not-simply-write-zero.svg)

*an invented zero changes the answer*

Many people fill a gap with zero, because it is quick. What does that do? January then has four values, two, zero, minus four and five, and the average falls from one degree to three quarters of a degree. That is a small mistake. But imagine the gap in July: a zero in the middle of summer would pull the average down from twenty-six to under twenty. A gap filled with zero is an invention, not a measurement.

```text
January with the gap as 0:   0.75
January without the gap:     1.00
```

## What to remember

![the way from a table to an answer](images/what-to-remember.svg)

*the way from a table to an answer*

To sum up. Look at the data before you calculate, above all at the smallest and the largest value. Remove rows that were saved twice. Turn values that cannot be true into gaps, and never pretend that a gap is zero. Then split the rows into piles, calculate one answer for each pile, and put the answers together. A wrong answer looks as neat as a right one, so cleaning is not a chore before the work. It is the work.

```text
Jan: ['2', '-4', '5'] add up to 3, divided by 3
Jul: ['24', '28', '26'] add up to 78, divided by 3
```

## Everything the demo prints

```text
The table as it arrives
  Jan 1: 2
  Jan 2: gap
  Jan 3: -4
  Jan 4: 5
  Jul 1: 24
  Jul 2: 28
  Jul 2: 28
  Jul 3: 999
  Jul 4: 26

The answer without cleaning
  Jan: 1.0 degrees on average
  Jul: 221.0 degrees on average

Cleaning, one trouble at a time
  rows: 9, without the double one: 8
  the 999 becomes a gap, because no day is that hot
  gaps now: 2, and they stay gaps

Split, calculate, put together
  Jan: ['2', '-4', '5'] add up to 3, divided by 3
  Jul: ['24', '28', '26'] add up to 78, divided by 3

The answer after cleaning
  Jan: 1.0 degrees on average
  Jul: 26.0 degrees on average

What a wrong filling does
  January with the gap as 0:   0.75
  January without the gap:     1.00
```

[Back to the project](../README.md)
