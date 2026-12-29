# Time Series Forecast: the story

**How many ice creams next week? Remember a level, a trend, and what each day of the week is like.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Milk for next week

![it grows, and every week has a shape](images/milk-for-next-week.svg)

*it grows, and every week has a shape*

It is Sunday evening. An ice cream seller has to order the milk for the whole of next week. If he orders too little, the children go home without ice cream. If he orders too much, the milk turns sour. He has written down how much he sold on each day. In the first week of spring, there were seventy-six on Monday, and one hundred and forty-four on Saturday. By now it is more than twice as many on a Monday. So there are two things in there. It grows from week to week, and each week has the same shape.

```text
the first week       Mon 76, Tue 80, Wed 98, Thu 99, Fri 111, Sat 144, Sun 133
the last known week  Mon 182, Tue 188, Wed 214, Thu 224, Fri 231, Sat 250, Sun 247
```

## Correct yourself a little

![calm and late, or quick and nervous](images/correct-yourself-a-little.svg)

*calm and late, or quick and nervous*

First, the level: how much is sold at the moment, apart from the whims of single days? We keep one number in mind. After each day, we compare it with what was really sold, and move it a small part of the way. New level is old level, plus a part of the mistake. If the part is large, the level jumps up and down with each day. If it is small, it follows calmly, but it lags behind. So you must decide how much you trust a single day.

```text
trust 0.1: the level jumps by 2 a day; the sales jump by 16
trust 0.5: the level jumps by 10 a day; the sales jump by 16
trust 0.9: the level jumps by 16 a day; the sales jump by 16
```

## Level, trend, and the week

![nine numbers are the whole memory](images/level-trend-and-the-week.svg)

*nine numbers are the whole memory*

The level alone is not enough. It always lags behind, because the sales grow. So we remember a second number: how much more is it each day? That is the trend. And seven more numbers, one for each day of the week. On a Monday it is twenty-three below the level, and on a Saturday thirty-five above. After each day, all of these are corrected a little in the same way. In the end, the seller has nine numbers in his head. The level is two hundred and twenty-three, and it grows by about one ice cream a day.

```text
level 223, +1.2 a day
the week: Mon -23, Tue -19, Wed -7, Thu -0, Fri +13, Sat +35, Sun +17
```

## The next week

![forecast and truth](images/the-next-week.svg)

*forecast and truth*

And how does the forecast work? Take the level. Add the trend, once for each day that lies ahead. Then add what is typical for that day of the week. For Monday, that makes two hundred and one, and for Saturday two hundred and sixty-four. A week later, we know the truth. On Saturday it was two hundred and sixty-two. On Thursday, the forecast was twenty too high. Perhaps it rained. Nobody can know such things in advance. But on most days, the forecast was close.

```text
Mon: forecast 201, really 191
Tue: forecast 206, really 201
Wed: forecast 219, really 223
Thu: forecast 227, really 207
Fri: forecast 242, really 244
Sat: forecast 264, really 262
Sun: forecast 247, really 249
```

## A fair exam

![always compare with last week](images/a-fair-exam.svg)

*always compare with last week*

Is that good? We compare it with simple rivals. And we must be fair: with time, you may never look ahead. So we stand at many Sundays in the past, forget everything that came later, and forecast the next week each time. The average of all days is wrong by forty-nine. Whoever says that every day will be like the last one is wrong by twenty-two. Whoever says, just like last week, is wrong by only eleven. That is a strong rival! Our nine numbers get eight.

```text
like the last day      wrong by 22 a day
the average so far     wrong by 49 a day
like last week         wrong by 11 a day
level, trend and week  wrong by 8 a day
```

## Do not look too far

![ice cream in autumn](images/do-not-look-too-far.svg)

*ice cream in autumn*

Now the seller gets bold. How many will it be in half a year? The forecaster answers without hesitation: four hundred and forty a day. But then it is the middle of autumn! It only knows that it has always grown so far. It has never seen an autumn, and it does not know that it does not know. For the next week, a trend is worth gold. For next year, it is a joke. The further you look ahead, the more humble you should be.

```text
in half a year it expects 440 a day, in the middle of autumn
```

## What to remember

![three parts make a forecast](images/what-to-remember.svg)

*three parts make a forecast*

To sum up. Data with an order in time must stay in order. A good forecast remembers the level, the trend, and the typical shape of a week. After each day, it corrects itself by a small part of its mistake. That is all: nine numbers. Test it by standing in the past and never looking ahead. Always compare with the simplest rival, which says that it will be like last week. And do not trust a forecast that looks further than its experience.

```text
level 223, +1.2 a day
the week: Mon -23, Tue -19, Wed -7, Thu -0, Fri +13, Sat +35, Sun +17
```

## Everything the demo prints

```text
Ice cream in spring
  the first week       Mon 76, Tue 80, Wed 98, Thu 99, Fri 111, Sat 144, Sun 133
  the last known week  Mon 182, Tue 188, Wed 214, Thu 224, Fri 231, Sat 250, Sun 247

A level that follows
  trust 0.1: the level jumps by 2 a day; the sales jump by 16
  trust 0.5: the level jumps by 10 a day; the sales jump by 16
  trust 0.9: the level jumps by 16 a day; the sales jump by 16

What it has learned
  level 223, +1.2 a day
  the week: Mon -23, Tue -19, Wed -7, Thu -0, Fri +13, Sat +35, Sun +17

The next week
  Mon: forecast 201, really 191
  Tue: forecast 206, really 201
  Wed: forecast 219, really 223
  Thu: forecast 227, really 207
  Fri: forecast 242, really 244
  Sat: forecast 264, really 262
  Sun: forecast 247, really 249

A fair exam
  like the last day      wrong by 22 a day
  the average so far     wrong by 49 a day
  like last week         wrong by 11 a day
  level, trend and week  wrong by 8 a day

Far ahead
  in half a year it expects 440 a day, in the middle of autumn
```

[Back to the project](../README.md)
