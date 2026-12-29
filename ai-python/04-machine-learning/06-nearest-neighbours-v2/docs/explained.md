# Nearest Neighbours with scikit-learn: the story

**A post office reads handwritten digits by looking for the most similar old ones. And a tree finds them quickly.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Reading postcodes

![64 numbers, from white to black](images/reading-postcodes.svg)

*64 numbers, from white to black*

Imagine a post office. Thousands of letters arrive, and on each one, somebody has written a number by hand. Every person writes a six a little differently. Nobody could write down a rule for what a six looks like. But we have more than twelve hundred old digits for which we know the answer. For the computer, each one is a tiny picture with eight rows and eight columns. That makes sixty-four points, and each point is a number that says how dark it is. So a digit is a list of sixty-four numbers. And lists we can compare.

```text
1,257 known pictures, 540 new ones, 64 points each
...++...
...##...
..+#....
..####..
..####+.
..+#.+#.
..+#+##.
...+##..
this is a 6
```

## Let the library choose

![five neighbours are best](images/let-the-library-choose.svg)

*five neighbours are best*

A new digit arrives. We compare it with all old ones, point by point, and take the nearest. But how many should vote? We do not guess, we let the library find out. It tries one, three, five, nine and twenty-five neighbours, and it holds five exams for each. Five neighbours are best, with ninety-eight point four percent. With twenty-five it gets a little worse, because digits that only look a bit similar begin to join in. All of this happens inside the old digits. The new ones stay in the drawer.

```text
 1 neighbours: 98.3%
 3 neighbours: 98.2%
 5 neighbours: 98.4%
 9 neighbours: 97.9%
25 neighbours: 96.5%
chosen: 5 neighbours, votes: distance
```

## Ten mistakes in five hundred and forty

![a two for a one, a nine for a three](images/ten-mistakes-in-five-hundred-and-forty.svg)

*a two for a one, a nine for a three*

Now the exam, with five hundred and forty digits that it has never seen. It gets ten of them wrong. That is ninety-eight percent, for a method that has learned nothing at all! And the mistakes are easy to understand. A two was taken for a one, a nine for a three, and an eight for a three. With only eight times eight points, people would hesitate too. Whenever you have a model, look at its mistakes. They tell you more than the percentage.

```text
98.1% right on new digits, 10 mistakes in 540
the first mistakes: a 2 taken for a 1, a 9 taken for a 3, a 8 taken for a 3
```

## Do not look at everybody

![a hundred times more points, the same work](images/do-not-look-at-everybody.svg)

*a hundred times more points, the same work*

Comparing with every old digit takes time. Can it go faster? Think of a town map. If you look for the nearest bakery, you do not check bakeries on the other side of town. The library cuts the map into boxes, and then those into smaller boxes. When you ask for neighbours, it opens only the boxes nearby. With one thousand points on the map, it looks at about fifty of them. And with one hundred thousand points, it is still about fifty! The town has become a hundred times larger, and the work has stayed the same.

```text
  1,000 points on a map: about 53 distances for one question
100,000 points on a map: about 50 distances for one question
```

## When everybody is a stranger

![with too many numbers, nobody is near](images/when-everybody-is-a-stranger.svg)

*with too many numbers, nobody is near*

But there is a catch. On a map there are two numbers for each place, and near really means near. The nearest point is a hundred times closer than the farthest one. With a hundred numbers for each thing, the nearest is already two thirds as far away as the farthest. With a thousand, it is almost ninety percent. So all of them are about equally far, and the word neighbour loses its meaning. Imagine that you compare people by a thousand random facts. Then everybody is a stranger. That is why it matters so much which numbers you choose. Good ones make alike things near.

```text
   2 numbers for each thing: the nearest is 1% as far as the farthest
  10 numbers for each thing: the nearest is 23% as far as the farthest
 100 numbers for each thing: the nearest is 68% as far as the farthest
1000 numbers for each thing: the nearest is 89% as far as the farthest
```

## What to remember

![alike things have lists that are close](images/what-to-remember.svg)

*alike things have lists that are close*

To sum up. A picture is a list of numbers, and alike pictures have lists that are close. So nearest neighbours can even read handwriting. Let the library choose how many neighbours to ask, with exams inside the old examples. On a map with few numbers, a tree of boxes finds the nearest ones without looking at all. With very many numbers, everything is about equally far, and near means nothing. So the most important question is not how you search, but by which numbers you compare. We will learn later how a network finds good ones.

```text
 1 neighbours: 98.3%
 3 neighbours: 98.2%
 5 neighbours: 98.4%
 9 neighbours: 97.9%
25 neighbours: 96.5%
chosen: 5 neighbours, votes: distance
```

## Everything the demo prints

```text
Handwritten digits
  1,257 known pictures, 540 new ones, 64 points each
  ...++...
  ...##...
  ..+#....
  ..####..
  ..####+.
  ..+#.+#.
  ..+#+##.
  ...+##..
  this is a 6

How many neighbours
   1 neighbours: 98.3%
   3 neighbours: 98.2%
   5 neighbours: 98.4%
   9 neighbours: 97.9%
  25 neighbours: 96.5%
  chosen: 5 neighbours, votes: distance

The exam
  98.1% right on new digits, 10 mistakes in 540
  the first mistakes: a 2 taken for a 1, a 9 taken for a 3, a 8 taken for a 3

Finding neighbours without looking at all of them
    1,000 points on a map: about 53 distances for one question
  100,000 points on a map: about 50 distances for one question

When everything is far away
     2 numbers for each thing: the nearest is 1% as far as the farthest
    10 numbers for each thing: the nearest is 23% as far as the farthest
   100 numbers for each thing: the nearest is 68% as far as the farthest
  1000 numbers for each thing: the nearest is 89% as far as the farthest
```

[Back to the project](../README.md)
