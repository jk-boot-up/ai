# Overfitting and Regularisation: the story

**A curve that hits every point can be the worst one. A small price on large numbers keeps it calm.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Twelve temperatures

![twelve readings, each a little wrong](images/twelve-temperatures.svg)

*twelve readings, each a little wrong*

On one day, somebody looks at a thermometer twelve times. In the morning it is about twelve degrees, later eighteen, and in the evening twenty-four. The thermometer is old, so each reading is a little wrong, by about one degree. Now we want a curve that tells us the temperature at any moment of the day, also between the readings. The question sounds harmless: how much may the curve bend? But the answer decides whether a model has understood something, or only remembers.

```text
13, 12, 13, 16, 16, 18, 18, 19, 24, 24, 24, 24 degrees
```

## The more it bends, the better?

![9 bends: close to every point, and wild in between](images/the-more-it-bends-the-better.svg)

*9 bends: close to every point, and wild in between*

We begin with a straight line. It cannot bend, and it misses the shape of the day. Now we allow three bends. The curve follows the points nicely, and it is wrong by less than half a degree. With nine bends, it is wrong by only a fifth of a degree on our twelve points. So more is better? Then we take two hundred new readings of the same day. The curve with three bends is wrong by one point four degrees, which is about as good as the old thermometer allows. The one with nine bends is wrong by three point six! On known points it was the best, and on new ones it is the worst.

```text
 1 bends allowed: wrong by 1.2 on the known points, by 2.2 on new ones
 3 bends allowed: wrong by 0.4 on the known points, by 1.4 on new ones
 6 bends allowed: wrong by 0.4 on the known points, by 1.4 on new ones
 9 bends allowed: wrong by 0.2 on the known points, by 3.6 on new ones
```

## The student who learns by heart

![wild curves need wild numbers](images/the-student-who-learns-by-heart.svg)

*wild curves need wild numbers*

Think of a student before an exam. One does not learn at all: that is the straight line. One understands how it works: that is the curve with three bends. And one learns every answer by heart, even the printing mistakes. That is the curve with nine bends. It has not only learned the day, it has also learned the mistakes of the thermometer. How can you tell, without new readings? Look inside. The calm curve is made of numbers up to about thirteen. The wild one has numbers above six hundred. To hit every little accident, it must pull very hard, up here and down there.

```text
 3 bends: the largest number is 13
 9 bends: the largest number is 629
```

## Large numbers cost something

![the same nine bends, but calm](images/large-numbers-cost-something.svg)

*the same nine bends, but calm*

That gives us an idea. If wild curves have large numbers, let us make large numbers expensive. We still want to be close to the points. But for every large number, the curve has to pay a price. Now it thinks twice before it bends. We keep all nine bends, and add only a tiny price. The largest number falls from six hundred to about thirteen. On our twelve points, the curve becomes a little worse. But on new points, it goes from three point six to one point four. It is as good as the curve with three bends, and we did not have to know how many bends are right.

```text
price 0      largest number     629.3, known points 0.2, new points 3.6
price 0.0001 largest number      38.5, known points 0.3, new points 1.6
price 0.001  largest number      13.3, known points 0.3, new points 1.4
price 0.01   largest number      12.0, known points 0.4, new points 1.5
price 0.1    largest number       9.5, known points 0.6, new points 1.7
price 1      largest number       5.2, known points 1.6, new points 2.5
price 10     largest number       1.7, known points 3.0, new points 3.7
```

## Too much is wrong as well

![good in the middle, bad at both ends](images/too-much-is-wrong-as-well.svg)

*good in the middle, bad at both ends*

How high should the price be? If it is zero, the curve goes wild. If it is very high, the curve does not dare to do anything. It becomes almost flat, and is wrong by three or four degrees everywhere, on old and new points alike. The best price lies somewhere in between. You will meet this shape again and again, whenever you turn a knob in machine learning: bad on the left, good in the middle, bad on the right.

```text
price 0      largest number     629.3, known points 0.2, new points 3.6
price 0.0001 largest number      38.5, known points 0.3, new points 1.6
price 0.001  largest number      13.3, known points 0.3, new points 1.4
price 0.01   largest number      12.0, known points 0.4, new points 1.5
price 0.1    largest number       9.5, known points 0.6, new points 1.7
price 1      largest number       5.2, known points 1.6, new points 2.5
price 10     largest number       1.7, known points 3.0, new points 3.7
```

## Who chooses the price?

![three piles again, as with the apples](images/who-chooses-the-price.svg)

*three piles again, as with the apples*

Who tells us the best price? Not the twelve points themselves. They would always say: no price, please, then we are hit best. So we need other points, which the curve has not learned from. We take twelve more readings, try all the prices, and ask which curve fits the new readings best. They choose one thousandth, and that is a good choice. And there is one more cure, the best of all: more examples. With five hundred readings, even nine bends without a price are harmless, because nobody can learn five hundred accidents by heart.

```text
twelve other points choose the price 0.001: wrong by 1.4 on new points
```

## What to remember

![not too simple, and not too wild](images/what-to-remember.svg)

*not too simple, and not too wild*

To sum up. Too simple is bad, because the model misses the shape. Too flexible is bad, because it learns every accident by heart. You notice it when the known points look wonderful, and new points look terrible. Make large numbers expensive, and the model stays calm. Choose the price with examples that it has not learned from. And if you can, get more examples. This balance, between learning too little and learning too much, will follow us through the whole course.

```text
price 0      largest number     629.3, known points 0.2, new points 3.6
price 0.0001 largest number      38.5, known points 0.3, new points 1.6
price 0.001  largest number      13.3, known points 0.3, new points 1.4
price 0.01   largest number      12.0, known points 0.4, new points 1.5
price 0.1    largest number       9.5, known points 0.6, new points 1.7
price 1      largest number       5.2, known points 1.6, new points 2.5
price 10     largest number       1.7, known points 3.0, new points 3.7
```

## Everything the demo prints

```text
Twelve measurements of one day
  13, 12, 13, 16, 16, 18, 18, 19, 24, 24, 24, 24 degrees

More and more bends
   1 bends allowed: wrong by 1.2 on the known points, by 2.2 on new ones
   3 bends allowed: wrong by 0.4 on the known points, by 1.4 on new ones
   6 bends allowed: wrong by 0.4 on the known points, by 1.4 on new ones
   9 bends allowed: wrong by 0.2 on the known points, by 3.6 on new ones

The wild curve has wild numbers
   3 bends: the largest number is 13
   9 bends: the largest number is 629

Large numbers cost something
  price 0      largest number     629.3, known points 0.2, new points 3.6
  price 0.0001 largest number      38.5, known points 0.3, new points 1.6
  price 0.001  largest number      13.3, known points 0.3, new points 1.4
  price 0.01   largest number      12.0, known points 0.4, new points 1.5
  price 0.1    largest number       9.5, known points 0.6, new points 1.7
  price 1      largest number       5.2, known points 1.6, new points 2.5
  price 10     largest number       1.7, known points 3.0, new points 3.7

Choosing the price
  twelve other points choose the price 0.001: wrong by 1.4 on new points

More examples help as well
   12 points, 9 bends, no price: wrong by 3.6 on new points
   50 points, 9 bends, no price: wrong by 1.5 on new points
  500 points, 9 bends, no price: wrong by 1.3 on new points
```

[Back to the project](../README.md)
