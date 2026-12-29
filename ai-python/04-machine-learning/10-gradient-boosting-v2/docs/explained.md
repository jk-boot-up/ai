# Gradient Boosting with scikit-learn: the story

**A broken rain gauge, a team that goes home by itself, and an answer that says between 110 and 189 bicycles.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The rain gauge is broken

![a hole is not a zero](images/the-rain-gauge-is-broken.svg)

*a hole is not a zero*

The bicycle rental has grown. There are now two thousand days in its list, and the month is written down as well. But the rain gauge is a cheap one. On one day in ten it did not work, and then there is a hole in the table. What do we do with the holes? We could throw these days away, and lose two hundred. We could write a zero, but that would be a lie: it would mean that it was dry. Most models refuse to work with holes. This one does not.

```text
 2.5 degrees, rain 1.4, weekend, month 3: 1 bicycles
20.8 degrees, rain 0.7, weekday, month 4: 110 bicycles
10.3 degrees, rain 1.7, weekday, month 11: 23 bicycles
the rain is unknown on 10% of all days
```

## Three models compete

![the forest and boosting are almost equal](images/three-models-compete.svg)

*the forest and boosting are almost equal*

We let three models compete. A straight line is wrong by seventeen bicycles. It cannot understand that people like warm days, but not very hot ones. A forest with a hundred trees is wrong by seven point four. And boosting, by seven point three. So the two are practically equal! That happens often. Boosting tends to win by a hair if you take care of the settings. The forest is content without any care. If somebody tells you that one of them is always better, ask on which table.

```text
a straight line        wrong by 17.1 bicycles
a forest of 100 trees  wrong by 7.4 bicycles
boosting               wrong by 7.3 bicycles
```

## The team goes home by itself

![no more improvement, so it stops](images/the-team-goes-home-by-itself.svg)

*no more improvement, so it stops*

Do you remember that too many helpers do harm? The library takes care of that. We allow a thousand trees. It keeps a tenth of the days aside, without being asked, and looks at them after each new tree. When nothing has improved there for a while, it stops. Here that happened after one hundred and thirty-six trees. You do not have to guess the number any more. You only say how many are allowed at most, and how small the steps should be.

```text
up to 1,000 trees were allowed, and it stopped after 136
```

## A hole is a value too

![unknown lies in between](images/a-hole-is-a-value-too.svg)

*unknown lies in between*

How does it deal with the holes? When a tree asks about the rain, the days without a value must go somewhere, left or right. The tree simply tries out both, and keeps what works better. So unknown becomes a value of its own. Take a warm weekend in June. Without rain, it expects one hundred and seventy-eight bicycles. With heavy rain, only thirty-eight. And if the rain is unknown, one hundred and forty-nine. That is sensible. Most days are rather dry, but you never know.

```text
22 degrees, weekend, June, no rain: 178 bicycles
22 degrees, weekend, June, heavy rain: 38 bicycles
22 degrees, weekend, June, unknown: 149 bicycles
```

## How many must be ready?

![not one number, but a range](images/how-many-must-be-ready.svg)

*not one number, but a range*

Now the boss comes in. She does not want to know how many bicycles are needed on average. She asks: how many must I have ready, so that it is almost always enough? For that, we train two models. One gives a low number, and only one day in ten falls below it. The other gives a number that is passed only one time in ten. For the warm weekend, that is between one hundred and ten and one hundred and eighty-nine. On a cold and rainy day, at most eighteen.

```text
22 degrees, rain 0: between 110 and 189 bicycles
5 degrees, rain 3: between -1 and 18 bicycles
78% of the new days lie in between; 80% was the plan
```

## Check the promise

![count how often the truth was inside](images/check-the-promise.svg)

*count how often the truth was inside*

The promise was that eight of ten days lie in between. Is that true? We count it on a thousand new days: seventy-eight percent. That is nearly right. But it was not so at first. With larger trees, only seventy percent of the days were in between, because the models were too sure of themselves. If somebody promises you a range, always count afterwards how often the truth was really inside. A forecast that is too sure of itself is more dangerous than one that is wrong.

```text
22 degrees, rain 0: between 110 and 189 bicycles
5 degrees, rain 3: between -1 and 18 bicycles
78% of the new days lie in between; 80% was the plan
```

## What to remember

![quick, robust, and honest about its doubts](images/what-to-remember.svg)

*quick, robust, and honest about its doubts*

To sum up. Boosting from the library is quick, and very good with tables. It stops by itself when nothing gets better, so allow many trees. Do not fill holes with zeros, for it can work with unknown values. A forest is often just as good, with less care. And if somebody has to plan with your answer, do not give one number only. Give a range, and check on new days whether it keeps its promise.

```text
a straight line        wrong by 17.1 bicycles
a forest of 100 trees  wrong by 7.4 bicycles
boosting               wrong by 7.3 bicycles
```

## Everything the demo prints

```text
Days with holes
   2.5 degrees, rain 1.4, weekend, month 3: 1 bicycles
  20.8 degrees, rain 0.7, weekday, month 4: 110 bicycles
  10.3 degrees, rain 1.7, weekday, month 11: 23 bicycles
  the rain is unknown on 10% of all days

Three models
  a straight line        wrong by 17.1 bicycles
  a forest of 100 trees  wrong by 7.4 bicycles
  boosting               wrong by 7.3 bicycles

It stops by itself
  up to 1,000 trees were allowed, and it stopped after 136

A hole is a value too
  22 degrees, weekend, June, no rain: 178 bicycles
  22 degrees, weekend, June, heavy rain: 38 bicycles
  22 degrees, weekend, June, unknown: 149 bicycles

How many to have ready
  22 degrees, rain 0: between 110 and 189 bicycles
  5 degrees, rain 3: between -1 and 18 bicycles
  78% of the new days lie in between; 80% was the plan
```

[Back to the project](../README.md)
