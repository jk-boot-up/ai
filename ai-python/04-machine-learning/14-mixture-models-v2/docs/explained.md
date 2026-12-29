# Mixture Models with scikit-learn: the story

**When will the geyser erupt again? Two clouds in a notebook know the answer.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The next eruption

![four hundred eruptions](images/the-next-eruption.svg)

*four hundred eruptions*

In a national park, there is a geyser. Every hour or so, it shoots hot water into the air. Visitors keep asking the ranger: how long do we still have to wait? She has a notebook with four hundred eruptions. For each, she has written down how long it lasted, and how long it took until the next one. Once it was less than two minutes, and then forty-eight minutes of waiting. Another time, more than four minutes, and then seventy. If you draw it, you notice something. The dots do not form one cloud, but two.

```text
lasts 1.7 minutes, then 48 minutes until the next
lasts 4.1 minutes, then 70 minutes until the next
lasts 4.5 minutes, then 78 minutes until the next
lasts 4.3 minutes, then 83 minutes until the next
400 eruptions in the notebook
```

## How many clouds?

![two clouds are the cheapest](images/how-many-clouds.svg)

*two clouds are the cheapest*

Are there really two, or do we only imagine it? We let the library try from one to six clouds. More clouds always fit a little better, that is not an art. So each cloud has to pay a price for the numbers that it needs. Now two clouds are the cheapest. The third one brings almost nothing new, but has to pay all the same. This is an old and wise rule: take the simplest explanation that is good enough.

```text
1 cloud : 3,751
2 clouds: 3,306  <- the lowest
3 clouds: 3,331
4 clouds: 3,362
5 clouds: 3,393
6 clouds: 3,418
```

## Short and long

![after a long eruption, the wait is longer](images/short-and-long.svg)

*after a long eruption, the wait is longer*

The two kinds are quickly described. Forty-two percent are short eruptions. They last two minutes, and then you wait fifty-five. Fifty-eight percent are long ones. They last more than four minutes, and then you wait eighty-one. After a long eruption, the geyser is empty, and needs more time to fill up again. So the ranger only has to look at her watch during an eruption. Then she can tell the visitors when to come back. The average of all waiting times would have been wrong nearly every time.

```text
short 42%: lasts 2.0 minutes, wait 55 minutes
long  58%: lasts 4.3 minutes, wait 81 minutes
```

## Clouds may be slanted

![three slanted clouds, found by the mixture](images/clouds-may-be-slanted.svg)

*three slanted clouds, found by the mixture*

What can this do that k-means cannot? Think of three long clouds, lying side by side like slanted sausages. k-means only knows round groups, and cuts right across them. It gets zero point one two, which is almost pure chance. The mixture model learns the shape of each cloud: how long, how wide, and how slanted. It gets zero point nine three. It pays for that with more numbers, and with more work. For round groups that are far apart, k-means is enough.

```text
three long clouds side by side: k-means 0.12, mixture 0.93; 1 is perfect
```

## Something is strange

![two normal numbers can be strange together](images/something-is-strange.svg)

*two normal numbers can be strange together*

And now the best part. The model knows how likely every eruption is. So it also notices when something is strange. More than four minutes, and then eighty-two of waiting: normal. But only two minutes, and then ninety of waiting? Two minutes are nothing special, and ninety minutes are not, either. It is just that they never come together! Whoever looks at each number by itself does not notice it. The model does. Perhaps something has changed under the ground, or the ranger has dozed off.

```text
lasts 4.4 minutes, wait 82: normal
lasts 2.0 minutes, wait 90: strange, look at it
lasts 3.1 minutes, wait 67: strange, look at it
```

## What to remember

![two kinds, not one average](images/what-to-remember.svg)

*two kinds, not one average*

To sum up. A mixture model describes data by several clouds, which may be long and slanted. It learns their shape by going back and forth. How many clouds are there? Let each one pay for its numbers, and take the cheapest. Afterwards you know the kinds, you can calculate with their doubts, and you notice values that fit nowhere. The ranger now needs only one look at her watch. And you have learned that the average of two kinds often describes neither of them.

```text
short 42%: lasts 2.0 minutes, wait 55 minutes
long  58%: lasts 4.3 minutes, wait 81 minutes
```

## Everything the demo prints

```text
The geyser
  lasts 1.7 minutes, then 48 minutes until the next
  lasts 4.1 minutes, then 70 minutes until the next
  lasts 4.5 minutes, then 78 minutes until the next
  lasts 4.3 minutes, then 83 minutes until the next
  400 eruptions in the notebook

How many kinds of eruption
  1 cloud : 3,751
  2 clouds: 3,306  <- the lowest
  3 clouds: 3,331
  4 clouds: 3,362
  5 clouds: 3,393
  6 clouds: 3,418

The two kinds
  short 42%: lasts 2.0 minutes, wait 55 minutes
  long  58%: lasts 4.3 minutes, wait 81 minutes

Slanted clouds
  three long clouds side by side: k-means 0.12, mixture 0.93; 1 is perfect

Something is strange
  lasts 4.4 minutes, wait 82: normal
  lasts 2.0 minutes, wait 90: strange, look at it
  lasts 3.1 minutes, wait 67: strange, look at it
```

[Back to the project](../README.md)
