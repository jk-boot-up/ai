# Time Series Forecast with pandas and scikit-learn: the story

**Turn the past into columns, and any model can forecast. But never let it peek into the future.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Three years of ice cream

![more in summer, and more every year](images/three-years-of-ice-cream.svg)

*more in summer, and more every year*

The ice cream seller has kept his notebook for three years now. In July, he sells one hundred and sixty-five a day, and in January only ninety-two. Every year there are more customers. At weekends it is busy, and on hot days even more so. So a lot of things come together. Could we use one of the models that we know, a line, or a team of trees? They are good with tables. But they do not know what yesterday is. For them, every row stands alone.

```text
January  92 a day
April    112 a day
July     165 a day
October  121 a day
```

## The past becomes columns

![a row now knows its own past](images/the-past-becomes-columns.svg)

*a row now knows its own past*

Here is the trick. We write the past next to each day. What was sold a week before? What was the average of a week, and of a month? Which day of the week is it, and where in the year are we? For one Monday in June, that is one hundred and seventy-two, one hundred and fifty-seven, and one hundred and fifty-three. Then comes the answer: one hundred and eighty-four were sold. Now it is an ordinary table, and any model can learn from it. We take care that all columns are already known seven days before.

```text
for Monday in week 25: a week before 172, average week 157, average month 153; sold 184
1062 rows, 7 columns, all known seven days before
```

## The line wins

![the simple line is the best one here](images/the-line-wins.svg)

*the simple line is the best one here*

Now the exam. We learn from the older days, and test on later ones, never the other way round. Just like last week is wrong by seventeen. A straight line with our columns is wrong by less than fourteen. And the boosted trees, the champions of tables? Almost sixteen. The simple line wins! Why? The sales grow from year to year. A tree can only repeat what it has seen before, but a line can go on growing. The stronger model is not always the better one.

```text
like last week     wrong by 17.2
a straight line    wrong by 13.8
boosted trees      wrong by 15.8
```

## Too good to be true

![whoever shuffles the days peeks into the future](images/too-good-to-be-true.svg)

*whoever shuffles the days peeks into the future*

Suppose that somebody shuffles the days before the exam, as we have always done until now. Suddenly the trees are wrong by only twelve! Is that wonderful? No, it is cheating. When the days are shuffled, the model learns from Monday and Wednesday, and has to guess Tuesday, which lies in between. It already knows the future. In real life, nobody will give it next Wednesday. If a forecast looks surprisingly good, do not celebrate. Look for the place where it peeks.

```text
boosted trees      wrong by 12.2: too good to be true
```

## The further, the harder

![ask first when you have to decide](images/the-further-the-harder.svg)

*ask first when you have to decide*

How far ahead do you want to look? For tomorrow, the line is wrong by eleven. For a week ahead, it is fourteen, and for four weeks, fifteen. The further away, the less the last days help. In the end, only the season and the day of the week are left. So before you build a forecast, ask when the decision has to be made. If the milk is ordered seven days before, a wonderful forecast for tomorrow is of no use at all.

```text
 1 day  ahead: wrong by 11.3
 3 days ahead: wrong by 12.9
 7 days ahead: wrong by 13.8
28 days ahead: wrong by 15.1
```

## A column from the future

![in real life, nobody knows it yet](images/a-column-from-the-future.svg)

*in real life, nobody knows it yet*

There is a second trap, and it is harder to see. Somebody adds the temperature of the day. Of course that helps: the mistake falls from fourteen to eleven. But when he orders the milk, the seller does not know how hot it will be in a week! In the old notebook, the number stands neatly beside the sales, so nobody notices. So ask one question about every single column: do I really have this number on the day when I have to decide?

```text
with the heat of the day itself: wrong by 11.3, but nobody knows it a week before
```

## What to remember

![learn from yesterday, and do not peek](images/what-to-remember.svg)

*learn from yesterday, and do not peek*

To sum up. Write the past next to each day, and any model for tables can forecast. Compare it with last week, and try a simple line, because trees cannot grow beyond what they have seen. Test only on later days, and never shuffle them. Ask of each column whether you will really know it in time. And if the result is too good to be true, then somebody has peeked into the future.

```text
like last week     wrong by 17.2
a straight line    wrong by 13.8
boosted trees      wrong by 15.8
```

## Everything the demo prints

```text
Three years of ice cream
  January  92 a day
  April    112 a day
  July     165 a day
  October  121 a day

The past becomes columns
  for Monday in week 25: a week before 172, average week 157, average month 153; sold 184
  1062 rows, 7 columns, all known seven days before

Three forecasts for next week
  like last week     wrong by 17.2
  a straight line    wrong by 13.8
  boosted trees      wrong by 15.8

The same exam, but shuffled
  boosted trees      wrong by 12.2: too good to be true

How far ahead
   1 day  ahead: wrong by 11.3
   3 days ahead: wrong by 12.9
   7 days ahead: wrong by 13.8
  28 days ahead: wrong by 15.1

A column from the future
  with the heat of the day itself: wrong by 11.3, but nobody knows it a week before
```

[Back to the project](../README.md)
