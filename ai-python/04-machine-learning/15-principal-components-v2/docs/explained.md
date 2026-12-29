# Principal Components with scikit-learn: the story

**A handwritten digit has 64 points. Twenty numbers are enough to read it, and noise is washed off as well.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Too many numbers

![neighbouring points say almost the same](images/too-many-numbers.svg)

*neighbouring points say almost the same*

The post office is back, with its handwritten digits. Each one is a small picture with sixty-four points. The archive grows and grows, and the boss asks: do we really need sixty-four numbers for one digit? Look closely. The corners are nearly always white. Three points are white in every single digit, so we could leave them out at once. And if one point is black, its neighbour is mostly dark, too. So the numbers repeat each other, like somebody who tells the same story again and again.

```text
1797 digits with 64 points; 3 points are always white
```

## How many are enough?

![the first numbers bring the most](images/how-many-are-enough.svg)

*the first numbers bring the most*

We let the library look for the best directions. With only five numbers, we already keep half of all the differences between the digits. With thirteen, it is eighty percent. With twenty-one, ninety. So the first numbers bring a lot, and the later ones less and less. That is typical. You can simply tell the library: keep ninety percent. Then it finds out by itself how many numbers that takes.

```text
50% of the differences: 5 numbers
80% of the differences: 13 numbers
90% of the differences: 21 numbers
95% of the differences: 29 numbers
```

## Back to the picture

![a recipe in place of a picture](images/back-to-the-picture.svg)

*a recipe in place of a picture*

And what does a digit look like if we calculate it back? With two numbers, there is only a blurred spot. With ten, you can guess that it is a zero. With twenty, you recognise it at once, although each point is still a little wrong. So a digit is no longer stored as a list of points, but as a recipe. Take the average digit, add a bit of this pattern, and take away a bit of that one. The patterns are stored only once, for all digits together.

```text
 2 numbers: each point is wrong by 2.5 of 16
10 numbers: each point is wrong by 1.5 of 16
20 numbers: each point is wrong by 0.9 of 16
40 numbers: each point is wrong by 0.3 of 16
```

## Can you still read it?

![a third of the numbers is enough](images/can-you-still-read-it.svg)

*a third of the numbers is enough*

The most important question is: can the machine still read the shadow? With all sixty-four numbers, it reads ninety-three percent correctly. With twenty numbers, it is ninety-two. We have thrown away two thirds, and lost only one percent. Even with ten, it is still eighty-nine. With two numbers, it is only fifty-eight. That is not enough for letters, but remember that guessing would give ten percent. So two numbers already tell a lot about a digit.

```text
     2 numbers: 58% right
    10 numbers: 89% right
    20 numbers: 92% right
all 64 numbers: 93% right
```

## A map of the digits

![similar digits are neighbours](images/a-map-of-the-digits.svg)

*similar digits are neighbours*

Two numbers have one great advantage: you can draw them. Then you get a map of all the digits. The zeros live at the bottom, and the ones at the top. The fours are far to the right, and the sixes lie between the fours and the zeros. Digits that look similar are neighbours. Nobody told the computer which digit is which. It only looked for the directions in which they differ most. Whenever you get a table that you do not know yet, draw such a map first. You will see at once whether there are groups.

```text
the 0s are around (+2, -21)
the 1s are around (+5, +13)
the 4s are around (+22, +1)
the 6s are around (+16, -12)
```

## Washing off the noise

![a sieve that only lets digits pass](images/washing-off-the-noise.svg)

*a sieve that only lets digits pass*

Finally, a useful side effect. Some letters are dirty, and the scanner has added grey spots everywhere. Now each point is wrong by four steps on average. We squeeze the digit through fifteen numbers, and calculate it back. Then it is wrong by only two point six. Why? The fifteen patterns only know what digits look like. They have no pattern for random spots, so most of the dirt does not get through. It is like a sieve that only lets digits pass.

```text
wrong by 4.0 with noise, by 2.6 after passing through 15 numbers
```

## What to remember

![press it through a narrow place](images/what-to-remember.svg)

*press it through a narrow place*

To sum up. Pictures and long tables often repeat themselves. With principal components, you keep only the directions in which things really differ. For the digits, twenty numbers do nearly the same as sixty-four. With two numbers, you can draw a map, and see who is similar to whom. And if you squeeze data through a few directions, noise is left behind. This idea, to press things through a narrow place, will come back in neural networks.

```text
50% of the differences: 5 numbers
80% of the differences: 13 numbers
90% of the differences: 21 numbers
95% of the differences: 29 numbers
```

## Everything the demo prints

```text
Digits with 64 numbers
  1797 digits with 64 points; 3 points are always white

How many numbers are enough
  50% of the differences: 5 numbers
  80% of the differences: 13 numbers
  90% of the differences: 21 numbers
  95% of the differences: 29 numbers

A digit from a few numbers
   2 numbers: each point is wrong by 2.5 of 16
  10 numbers: each point is wrong by 1.5 of 16
  20 numbers: each point is wrong by 0.9 of 16
  40 numbers: each point is wrong by 0.3 of 16

Reading digits from their shadow
       2 numbers: 58% right
      10 numbers: 89% right
      20 numbers: 92% right
  all 64 numbers: 93% right

A map of the digits
  the 0s are around (+2, -21)
  the 1s are around (+5, +13)
  the 4s are around (+22, +1)
  the 6s are around (+16, -12)

Washing off the noise
  wrong by 4.0 with noise, by 2.6 after passing through 15 numbers
```

[Back to the project](../README.md)
