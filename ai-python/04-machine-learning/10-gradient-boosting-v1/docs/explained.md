# Gradient Boosting: the story

**How many bicycles will be needed tomorrow? Each helper only corrects what the ones before got wrong.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## How many bicycles tomorrow?

![three of four hundred days](images/how-many-bicycles-tomorrow.svg)

*three of four hundred days*

A shop rents out bicycles. Every evening, the owner wonders how many she will need tomorrow. On a mild weekend with some rain, it was eighty-two. On a cold and wet weekday, it was none at all. She knows the temperature, the rain, and whether it is the weekend. Now she could ask a crowd of experts and take the average. That would be a forest. But she has another idea. She hires a team of very modest helpers, who work one after another. And each one only has to repair what the others have left wrong.

```text
17.9 degrees, rain 4.0, weekend: 82 bicycles
33.3 degrees, rain 1.7, weekend: 94 bicycles
 5.0 degrees, rain 3.7, weekday: 0 bicycles
```

## Begin with the simplest answer

![the mistakes are the new task](images/begin-with-the-simplest-answer.svg)

*the mistakes are the new task*

The beginning is easy. For every day, we say the average: sixty-three bicycles. That is wrong by thirty-nine on a normal day, which is terrible. But now we have something to work with. For each day, we write down what is still wrong. On the mild weekend, nineteen bicycles are missing. On the cold day, there are sixty-three too many. This list of mistakes is what the next helper gets. She does not care about bicycles at all. Her only task is: guess the mistakes.

```text
63 bicycles for every day: wrong by 39
```

## A helper with one question

![one question, and two numbers](images/a-helper-with-one-question.svg)

*one question, and two numbers*

How clever is a helper? Not at all. She may ask one single question, and give one number for each side. The first one says: is it colder than about eleven degrees? Then take away fifty-one. Otherwise add twenty-five. That is the smallest tree there is. It is a very rough correction, but it goes in the right direction. Then we work out the mistakes again, and give them to the next helper. She sees something a bit different, because a part of the mistake has already been repaired.

```text
temperature up to 10.7: -51, otherwise +25
temperature up to 10.7: -46, otherwise +23
temperature up to 9.9: -45, otherwise +19
```

## Do not believe her completely

![many small steps](images/do-not-believe-her-completely.svg)

*many small steps*

There is one more rule, and it is important. We do not believe any helper completely. We take only a tenth of what she says. Why? If we believed the first one, her rough guess would go fully into the answer. With small steps, many others can have their say. Let us follow one day: a dry weekend with twenty-four degrees. We begin with sixty-three bicycles. After one helper, it is sixty-six. After ten, it is eighty. After fifty, one hundred and seven. And after three hundred, one hundred and thirty-three. Step by step, the answer comes closer to the truth.

```text
after   0 helpers: 63 bicycles
after   1 helpers: 66 bicycles
after   2 helpers: 68 bicycles
after  10 helpers: 80 bicycles
after  50 helpers: 107 bicycles
after 300 helpers: 133 bicycles
```

## Weak alone, strong together

![on new days](images/weak-alone-strong-together.svg)

*on new days*

How good is the team on new days? One helper alone is wrong by thirty-six bicycles, hardly better than the average. Ten helpers are wrong by twenty-four, fifty by fourteen, and three hundred by eleven. Better than about eight is not possible, because pure chance plays a part. So three hundred helpers, who can do almost nothing alone, have together understood the weather, the weekend, and even that people do not like to ride in great heat.

```text
  1 helpers: wrong by 36.2 on new days
 10 helpers: wrong by 24.3 on new days
 50 helpers: wrong by 14.3 on new days
300 helpers: wrong by 10.7 on new days
```

## Too many helpers

![known days get better for ever, new days do not](images/too-many-helpers.svg)

*known days get better for ever, new days do not*

Can you have too many helpers? In a forest, more trees never do harm. Here they do! Suppose that we know only forty days. After a hundred helpers, the team is wrong by twelve bicycles on new days. We hire more and more, up to three thousand. On the known days, almost no mistake is left. But on new days it gets worse again, fourteen. What do helpers do when everything sensible has been repaired? They begin to repair accidents. So watch the new days, and send the team home when they stop getting better.

```text
   5 helpers, 40 days: known 18.8, new 22.1
  20 helpers, 40 days: known  8.9, new 14.2
 100 helpers, 40 days: known  4.8, new 12.3
3000 helpers, 40 days: known  0.7, new 14.2
```

## What to remember

![each one repairs what is left](images/what-to-remember.svg)

*each one repairs what is left*

To sum up. Begin with the average. Then let one small helper after another guess what is still wrong, and add a small part of each guess. Alone, a helper can do almost nothing, but hundreds of them make a very strong team. A forest works side by side and votes. Boosting works in a line, and each one learns from the mistakes of the others. That is why too many helpers can do harm. For tables with numbers, this simple idea is still among the best that there is.

```text
after   0 helpers: 63 bicycles
after   1 helpers: 66 bicycles
after   2 helpers: 68 bicycles
after  10 helpers: 80 bicycles
after  50 helpers: 107 bicycles
after 300 helpers: 133 bicycles
```

## Everything the demo prints

```text
Bicycles on a day
  17.9 degrees, rain 4.0, weekend: 82 bicycles
  33.3 degrees, rain 1.7, weekend: 94 bicycles
   5.0 degrees, rain 3.7, weekday: 0 bicycles

The beginning: the average
  63 bicycles for every day: wrong by 39

The helpers
  temperature up to 10.7: -51, otherwise +25
  temperature up to 10.7: -46, otherwise +23
  temperature up to 9.9: -45, otherwise +19

One day, step by step
  after   0 helpers: 63 bicycles
  after   1 helpers: 66 bicycles
  after   2 helpers: 68 bicycles
  after  10 helpers: 80 bicycles
  after  50 helpers: 107 bicycles
  after 300 helpers: 133 bicycles

A team of small helpers
    1 helpers: wrong by 36.2 on new days
   10 helpers: wrong by 24.3 on new days
   50 helpers: wrong by 14.3 on new days
  300 helpers: wrong by 10.7 on new days

How much to trust each helper
  a rate of 1.0 : known days 8.0, new days 10.7
  a rate of 0.1 : known days 9.1, new days 10.7
  a rate of 0.01: known days 15.8, new days 17.3

Too many helpers on few days
     5 helpers, 40 days: known 18.8, new 22.1
    20 helpers, 40 days: known  8.9, new 14.2
   100 helpers, 40 days: known  4.8, new 12.3
  3000 helpers, 40 days: known  0.7, new 14.2
```

[Back to the project](../README.md)
