# Anomaly Detection: the story

**Which payment on this card was not yours? The odd one is quickly alone.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Something is wrong here

![you know at once that this is not usual](images/something-is-wrong-here.svg)

*you know at once that this is not usual*

You look through the payments on your card. Eleven fifty for lunch, twelve, nine eighty, thirteen twenty, and so on. And then: nine hundred and fifty! You stop at once. Nobody has ever explained to you what a theft looks like. You simply know what is usual for you, and this is not. Could a computer do that, too? It cannot learn from examples of theft, because there are hardly any, and each one is different. But it can learn what is normal.

```text
11.5, 12, 9.8, 13.2, 12.4, 10.9, 14, 950
```

## The crazy one hides itself

![the median cannot be fooled](images/the-crazy-one-hides-itself.svg)

*the median cannot be fooled*

The first idea: calculate the average, and look for whatever is far away from it. But look what happens. The nine hundred and fifty pulls the average up to one hundred and twenty-nine. And it makes the usual spread huge. Suddenly it seems to be only a little unusual itself. The thief has hidden behind his own theft! So we take the median, the value in the middle of the row. It stays at about twelve, no matter how crazy the largest value is. Measured like that, the payment is five hundred and fifty times further away than usual.

```text
average 129, standard deviation 310: the 950 is only 2.6 deviations away
median 12.2, usual distance 1.1: the 950 is 550 away
```

## Two habits

![lunch at noon, shopping in the evening](images/two-habits.svg)

*lunch at noon, shopping in the evening*

Now it gets more difficult. Here are two hundred payments, with the hour and the amount. You can recognise two habits: small amounts at noon, for lunch, and larger ones in the evening, for shopping. If we look at each number by itself, we get nonsense. A shopping trip for sixty in the evening is called odd, because most payments are small. But it is completely ordinary. We must not look at the hour alone, or at the amount alone. We must look at both together.

```text
small ones around noon, larger ones in the evening
```

## Cut until it is alone

![two cuts, and it is alone](images/cut-until-it-is-alone.svg)

*two cuts, and it is alone*

Here is a wonderful idea. Take a big pair of scissors, and cut the map at some random place. Throw away the half in which your point does not lie. Cut again, and again. How many cuts does it take until your point is alone? If it lies in the middle of a crowd, it takes many cuts. If it stands far outside, it is alone after two or three. Of course, a single try is pure luck. So we do it a hundred times, and take the average. Whoever is quickly alone is odd.

```text
12 at noon         0.40
60 in the evening  0.48
60 at noon         0.66  odd
15 at night        0.73  odd
900 at night       0.88  odd
```

## The odd combination

![the combination makes it odd](images/the-odd-combination.svg)

*the combination makes it odd*

We make a mark out of it. Close to one means very odd, and well below a half means ordinary. Twelve at noon gets zero point four. The sixty in the evening is ordinary as well. But the same sixty at noon gets zero point six six. The amount is fine, and so is the hour, only the combination is odd. Fifteen at three o'clock at night is odd, too. And nine hundred at night gets zero point eight eight. Here the bank should call you.

```text
12 at noon         0.40
60 in the evening  0.48
60 at noon         0.66  odd
15 at night        0.73  odd
900 at night       0.88  odd
```

## Where do you draw the line?

![strict or relaxed: both have a price](images/where-do-you-draw-the-line.svg)

*strict or relaxed: both have a price*

From which mark on should the bank stop a payment? If the line is at a half, it stops sixty-five of two hundred honest payments. You would throw the card away! At zero point six, it is still ten. At zero point six five, only two. But then a careful thief gets through sometimes. It is the same question as with the smoke alarm. Every line costs something, either false alarms or missed thefts. Which of them is worse is not for the computer to decide.

```text
above 0.5 :  65 of 200 ordinary payments would be stopped
above 0.55:  27 of 200 ordinary payments would be stopped
above 0.6 :  10 of 200 ordinary payments would be stopped
above 0.65:   2 of 200 ordinary payments would be stopped
```

## What to remember

![whoever is quickly alone is odd](images/what-to-remember.svg)

*whoever is quickly alone is odd*

To sum up. For rare and always different things, you do not learn the bad, you learn the usual. Take the median and not the average, or the odd one will hide itself. Look at all the numbers together, because sometimes only the combination is odd. Cut the data at random places, and count: whoever is quickly alone does not fit in. And remember that odd does not mean wrong. It only means: have a look at this one.

```text
12 at noon         0.40
60 in the evening  0.48
60 at noon         0.66  odd
15 at night        0.73  odd
900 at night       0.88  odd
```

## Everything the demo prints

```text
Eight payments for lunch
  11.5, 12, 9.8, 13.2, 12.4, 10.9, 14, 950

The crazy one hides itself
  average 129, standard deviation 310: the 950 is only 2.6 deviations away
  median 12.2, usual distance 1.1: the 950 is 550 away

Two hundred payments
  small ones around noon, larger ones in the evening

Each number by itself
  12 at noon         hour  0.3, amount   0.3: normal
  60 in the evening  hour  3.1, amount   4.7: odd
  60 at noon         hour  0.4, amount   4.9: odd
  15 at night        hour  5.5, amount   0.0: odd
  900 at night       hour  5.6, amount  92.6: odd

How quickly is it alone
  12 at noon         0.40
  60 in the evening  0.48
  60 at noon         0.66  odd
  15 at night        0.73  odd
  900 at night       0.88  odd

Where to draw the line
  above 0.5 :  65 of 200 ordinary payments would be stopped
  above 0.55:  27 of 200 ordinary payments would be stopped
  above 0.6 :  10 of 200 ordinary payments would be stopped
  above 0.65:   2 of 200 ordinary payments would be stopped
```

[Back to the project](../README.md)
