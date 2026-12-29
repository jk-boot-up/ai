# Gradient Descent: the story

**The best price for lemonade is found by small steps downhill. Almost every AI model learns in just this way.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The best price for lemonade

![the profit for five prices](images/the-best-price-for-lemonade.svg)

*the profit for five prices*

A child sells lemonade in front of the house. Each cup costs one coin to make. What should the price be? If the price is one coin, many people come, but there is no profit at all. If the price is five coins, nobody buys. Somewhere in between is the best price. With two coins, sixty cups are sold, and each one brings one coin of profit. That makes sixty. With three coins it is eighty, and with four it is sixty again. For five prices, we can simply try them all. But a model has millions of numbers, and nobody can try everything. We need a way to find the best place by walking.

```text
price 1: 80 cups sold, profit  0
price 2: 60 cups sold, profit 60
price 3: 40 cups sold, profit 80
price 4: 20 cups sold, profit 60
price 5:  0 cups sold, profit  0
```

## Turn the mountain into a valley

![the best price lies at the bottom](images/turn-the-mountain-into-a-valley.svg)

*the best price lies at the bottom*

We want the highest profit. But in this field, people always look for the lowest point of something. So they turn the picture upside down, and put a minus sign in front. A profit of eighty becomes minus eighty. The mountain becomes a valley, and the best price lies at the bottom. The number that should become as small as possible has a name: the loss. You will hear it in every project from now on. The loss says how bad things are, and learning means making the loss smaller. Now, how do we get to the bottom?

```text
price 1.5: loss -35, slope -60
price 3: loss -80, slope 0
price 4: loss -60, slope 40
```

## One step after another

![each step is shorter than the one before](images/one-step-after-another.svg)

*each step is shorter than the one before*

We walk as if we were in thick fog. We begin at a price of one coin, and feel the slope under our feet. It is minus eighty, so the way down is ahead, and it is steep. We take one hundredth of the slope as our step. That is eight tenths, so we go from one coin to one coin eighty. There we feel the slope again. It is less steep, so the next step is shorter, to two twenty-eight. Then two fifty-seven, and two seventy-four. The nearer we come to the bottom, the shorter the steps become, all by themselves. After twenty-three steps we stand at three coins, and the ground is flat. This walk is called gradient descent.

```text
price 1.00, profit 0.00  the start
price 1.80, profit 51.20
price 2.28, profit 69.63
price 2.57, profit 76.27
price 2.74, profit 78.66
price 2.84, profit 79.52
... after 23 steps: price 3.00, profit 80.00
```

## How long should a step be?

![the steps until the bottom, for five learning rates](images/how-long-should-a-step-be.svg)

*the steps until the bottom, for five learning rates*

We took one hundredth of the slope. That number is called the learning rate, and it is the one thing we choose ourselves. If it is far too small, we creep. After a thousand steps we have still not arrived. If it is a little too large, we jump over the bottom to the other side, and back again, and it takes one hundred and thirty-six steps. If it is far too large, each jump lands higher up than the one before. The price goes to six, then below zero, then above eight, and we fly out of the valley. So when a model does not learn, look at the learning rate first. Creeping means that it is too small. Jumping about means that it is too large.

```text
far too small       too slow after 1000 steps, first prices 1.01, 1.02, 1.02
careful             arrived after 23 steps, first prices 1.80, 2.28, 2.57
just right          arrived after 1 steps, first prices 3.00
a little too large  arrived after 136 steps, first prices 4.84, 1.31, 4.56
far too large       ran away after 39 steps, first prices 5.80, -0.92, 8.49
```

## What if there are two valleys?

![two starts, two ends](images/what-if-there-are-two-valleys.svg)

*two starts, two ends*

The lemonade has only one valley, so we always find the best price. But a landscape can have several. Imagine two valleys with a hill between them, one deep and one not so deep. If you start on the left, you end in the deep one. If you start on the right, you end in the other one, and there the ground is flat as well. You feel no slope, so you stay, and you never learn that there was something better behind the hill. Such a place is called a local minimum. Large networks have so many directions to go in that they rarely get stuck badly. Still, the start matters, and it is good to try more than one.

```text
from   -3 down to -1.81, height -12.54
from  0.5 down to 1.64, height -5.62
from    3 down to 1.64, height -5.62
```

## What to remember

![the walk that almost every model learns by](images/what-to-remember.svg)

*the walk that almost every model learns by*

To sum up. The loss says how bad things are, and we want it as small as possible. Feel the slope, and take a small step against it. Do that again and again, until the ground is flat. The learning rate decides how long the steps are: too small, and you creep; too large, and you jump away. This is how a straight line learns, and it is how the largest language model in the world learns. The loss is different, and there are billions of directions. But the walk is the same.

```text
price 1.00, profit 0.00  the start
price 1.80, profit 51.20
price 2.28, profit 69.63
price 2.57, profit 76.27
price 2.74, profit 78.66
price 2.84, profit 79.52
... after 23 steps: price 3.00, profit 80.00
```

## Everything the demo prints

```text
Which price is the best
  price 1: 80 cups sold, profit  0
  price 2: 60 cups sold, profit 60
  price 3: 40 cups sold, profit 80
  price 4: 20 cups sold, profit 60
  price 5:  0 cups sold, profit  0

The profit upside down
  price 1.5: loss -35, slope -60
  price 3: loss -80, slope 0
  price 4: loss -60, slope 40

One step after another
  price 1.00, profit 0.00  the start
  price 1.80, profit 51.20
  price 2.28, profit 69.63
  price 2.57, profit 76.27
  price 2.74, profit 78.66
  price 2.84, profit 79.52
  ... after 23 steps: price 3.00, profit 80.00

How long should a step be
  far too small       too slow after 1000 steps, first prices 1.01, 1.02, 1.02
  careful             arrived after 23 steps, first prices 1.80, 2.28, 2.57
  just right          arrived after 1 steps, first prices 3.00
  a little too large  arrived after 136 steps, first prices 4.84, 1.31, 4.56
  far too large       ran away after 39 steps, first prices 5.80, -0.92, 8.49

Two valleys
  from   -3 down to -1.81, height -12.54
  from  0.5 down to 1.64, height -5.62
  from    3 down to 1.64, height -5.62
```

[Back to the project](../README.md)
