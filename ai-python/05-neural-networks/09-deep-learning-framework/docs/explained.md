# Deep Learning Framework: the story

**Tables with many dimensions, written more or less exactly, on any chip. And building blocks for networks of any size.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## An album of photos

![one photo: three colours, four rows, five columns](images/an-album-of-photos.svg)

*one photo: three colours, four rows, five columns*

Imagine a photo album. There are two photos in it. Each photo has three colours: red, green and blue. Each colour is a table of four rows and five columns. So how many numbers is that? Two times three times four times five, one hundred and twenty. Such a table with many dimensions is called a tensor. It sounds dangerous, but it is only a box with drawers, and more drawers in each of them. Everything in deep learning is such a box: photos, sentences, sounds, and the weights as well.

```text
2 photos, 3 colours, 4 rows, 5 columns: 120 numbers
the first photo: [3, 4, 5]; the average of each colour: [2, 3]
```

## The same numbers, seen differently

![two views, one memory](images/the-same-numbers-seen-differently.svg)

*two views, one memory*

You can look at the same box in different ways. As an album with two photos, or as two long rows with sixty numbers each. Nothing is copied for that, it is just another way of looking. This makes it very quick. But there is a trap. If we change the first number in the long row, it has changed in the album as well. It is one and the same number in memory! If you want your own, you have to ask for a copy explicitly. A surprising number of strange mistakes come from here.

```text
as two long rows: [2, 60]; change one number there, and the album says 99
the same numbers in memory: True; after a copy: False
```

## Tables that stretch

![three prices times two kinds of days](images/tables-that-stretch.svg)

*three prices times two kinds of days*

Here is something that you will see all the time. There are three prices, for a child, a student and an adult. And two kinds of days: on normal days you pay the full price, on Wednesdays half of it. How much is it for everybody on every day? You simply write: prices times days. The library stretches both of them until they fit, and gives you a table with six prices. You need no loop. It is short, it is fast, and with a little practice, you can read it at once.

```text
3 prices times 2 kinds of days: [[2.0, 1.0], [3.0, 1.5], [5.0, 2.5]]
```

## How exactly do you write?

![rougher numbers need less room](images/how-exactly-do-you-write.svg)

*rougher numbers need less room*

How exactly do you write a number down? One third, with seven digits after the point, or with three? Exact numbers need more room. A million weights take four megabytes at normal precision, two with half, and one with a quarter. For a small network, that does not matter. But large models have many billions of weights. Then precision decides whether the model fits into your computer at all. The good news is that networks are quite tolerant. They hardly notice if their weights are a bit rough.

```text
very exact  8 MB for a million weights
normal      4 MB for a million weights
half        2 MB for a million weights
a quarter   1 MB for a million weights
one third, normal: 0.3333333; half: 0.3332520
```

## Building blocks

![larger means more bricks, not other ones](images/building-blocks.svg)

*larger means more bricks, not other ones*

Networks are built like houses made of toy bricks. We make a brick of our own: weigh, bend, weigh, and add what came in at the start. Then we put several of them in a row, with an entrance in front, and an answer at the end. The library finds all the weights by itself, no matter how deep inside they are. Here, there are twelve tables with two thousand three hundred weights. For a much larger network, you change only one number: how many bricks there are. The largest models in the world are built in exactly this way.

```text
enter: 144, blocks: 2,144, answer: 34
12 tables of weights, 2,322 weights
```

## A chip for games

![a few professors, or thousands of children](images/a-chip-for-games.svg)

*a few professors, or thousands of children*

And now to the graphics chip. The processor of your computer is like a few professors: they are very clever, but there are only a few of them. A graphics chip is like thousands of school children, each of whom can only do simple sums. It was built to colour millions of points on a screen at once. But networks also consist of nothing but simple sums! You move the network and the data over there, with one word for each, and the training is the same. Our test gives the same result on both chips.

```text
on the processor:  surprise 0.73 at first, 0.00 at the end
on the best chip:  surprise 0.73 at first, 0.00 at the end
```

## What to remember

![look at the shapes first](images/what-to-remember.svg)

*look at the shapes first*

To sum up. A tensor is a table with any number of dimensions, and its shape tells you what is in it. If something goes wrong, look at the shapes first. Different views share the same numbers, unless you make a copy. Rougher numbers save memory. Networks are built from bricks, and the library finds all the weights in them. And if you have a graphics chip, move the network and the data there, always both. If you have none, just go on, for everything in this course also runs without one.

```text
2 photos, 3 colours, 4 rows, 5 columns: 120 numbers
the first photo: [3, 4, 5]; the average of each colour: [2, 3]
```

## Everything the demo prints

```text
An album of photos
  2 photos, 3 colours, 4 rows, 5 columns: 120 numbers
  the first photo: [3, 4, 5]; the average of each colour: [2, 3]

Look at it differently
  as two long rows: [2, 60]; change one number there, and the album says 99
  the same numbers in memory: True; after a copy: False

Tables that stretch
  3 prices times 2 kinds of days: [[2.0, 1.0], [3.0, 1.5], [5.0, 2.5]]

How exactly do you write
  very exact  8 MB for a million weights
  normal      4 MB for a million weights
  half        2 MB for a million weights
  a quarter   1 MB for a million weights
  one third, normal: 0.3333333; half: 0.3332520

Building blocks
  enter: 144, blocks: 2,144, answer: 34
  12 tables of weights, 2,322 weights

The same training on another chip
  on the processor:  surprise 0.73 at first, 0.00 at the end
  on the best chip:  surprise 0.73 at first, 0.00 at the end
```

[Back to the project](../README.md)
