# Nearest Neighbours: the story

**Which fruit is this? Ask the five known fruits that are most like it.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A strange fruit

![ninety fruits, three clouds](images/a-strange-fruit.svg)

*ninety fruits, three clouds*

You are at a market in a foreign country. Somebody puts a fruit into your hand, and you do not know what it is. It weighs one hundred and seventy-eight grams, and it is quite sweet. What do you do? You compare it with fruits that you know. You know lemons: small, and sour. You know peaches: middle sized, and sweet. And you know mangoes: larger, and also sweet. Imagine a sheet of paper. To the right goes the weight, and upwards goes the sweetness. Each known fruit is a dot, and each kind forms its own little cloud.

```text
lemon   142 grams, sweetness 3.2
peach   152 grams, sweetness 6.8
mango   161 grams, sweetness 7.0
```

## Ask the neighbours

![three peaches, two mangoes](images/ask-the-neighbours.svg)

*three peaches, two mangoes*

Now put the strange fruit on this map, too. Who lives next door? We measure the distance to every known fruit, and take the five nearest. They are a mango of one hundred and eighty-four grams, another mango, and then three peaches. So they vote. Three say peach, two say mango. It is probably a peach. That is the whole method! It is called nearest neighbours. There is no training and no formula to learn. Tell me who your neighbours are, and I will tell you who you are.

```text
like this one: mango   184 grams, sweetness 7.3
like this one: mango   188 grams, sweetness 7.4
like this one: peach   179 grams, sweetness 7.6
like this one: peach   172 grams, sweetness 7.6
like this one: peach   190 grams, sweetness 7.4
so it is probably a peach
```

## Grams shout, sweetness whispers

![both get the same say](images/grams-shout-sweetness-whispers.svg)

*both get the same say*

But there is a trap. The weight goes up to three hundred, and the sweetness only up to ten. If two fruits differ by twenty grams, that is a distance of twenty. If one is as sour as a lemon and the other as sweet as a mango, that is a distance of only five. So the grams shout, and nobody hears the sweetness. The answers are right in seventy-six percent of the cases. Now we bring both to the same range, from zero to one. The smallest value becomes zero, the largest becomes one. Suddenly eighty-four percent are right.

```text
as it is: 76% right; on one scale: 84% right
```

## How many should you ask?

![not too few, and not too many](images/how-many-should-you-ask.svg)

*not too few, and not too many*

Why five neighbours, and not one? If you ask only one, a single odd fruit can mislead you: a very light mango, for example. If you ask five or fifteen, one odd fruit does not matter any more. But do not ask too many. If you ask almost everybody, people from the other end of town vote as well, who have nothing in common with your fruit. In our market, fifteen to forty-five neighbours are best, with eighty-six percent. How do you find the right number? Try several, on fruits that are not in the exam.

```text
 1 neighbours: 83% right
 5 neighbours: 84% right
15 neighbours: 86% right
45 neighbours: 86% right
89 neighbours: 83% right
```

## Lazy, and that has a price

![the work for one single question](images/lazy-and-that-has-a-price.svg)

*the work for one single question*

This method is lazy. It learns nothing, it only collects. That has a nice side. If a new kind of fruit comes to the market, you add a few examples, and you are done. But every question means work. With a hundred known fruits, you measure a hundred distances. With a million, you measure a million, for every single question. Other models work hard once, while they learn, and answer quickly afterwards. Here it is the other way round.

```text
      100 known fruits:       100 distances for every single question
   10,000 known fruits:    10,000 distances for every single question
1,000,000 known fruits: 1,000,000 distances for every single question
```

## What to remember

![tell me who your neighbours are](images/what-to-remember.svg)

*tell me who your neighbours are*

To sum up. Things that are alike belong together. To name something new, find the nearest known examples, and let them vote. Bring all columns to the same range first, or the one with the large numbers shouts down the others. Ask several neighbours, but not everybody. There is nothing to train, but every answer means looking through all examples. Keep this idea in mind. When a modern system searches texts by their meaning, it does nothing else. It looks for the nearest neighbours.

```text
like this one: mango   184 grams, sweetness 7.3
like this one: mango   188 grams, sweetness 7.4
like this one: peach   179 grams, sweetness 7.6
like this one: peach   172 grams, sweetness 7.6
like this one: peach   190 grams, sweetness 7.4
so it is probably a peach
```

## Everything the demo prints

```text
Ninety known fruits
  lemon   142 grams, sweetness 3.2
  peach   152 grams, sweetness 6.8
  mango   161 grams, sweetness 7.0

A strange fruit: 178 grams, sweetness 7.2
  like this one: mango   184 grams, sweetness 7.3
  like this one: mango   188 grams, sweetness 7.4
  like this one: peach   179 grams, sweetness 7.6
  like this one: peach   172 grams, sweetness 7.6
  like this one: peach   190 grams, sweetness 7.4
  so it is probably a peach

Grams drown the sweetness
  as it is: 76% right; on one scale: 84% right

How many neighbours to ask
   1 neighbours: 83% right
   5 neighbours: 84% right
  15 neighbours: 86% right
  45 neighbours: 86% right
  89 neighbours: 83% right

No learning, but slow answers
        100 known fruits:       100 distances for every single question
     10,000 known fruits:    10,000 distances for every single question
  1,000,000 known fruits: 1,000,000 distances for every single question
```

[Back to the project](../README.md)
