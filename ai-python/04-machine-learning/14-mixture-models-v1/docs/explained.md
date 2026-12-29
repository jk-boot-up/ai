# Mixture Models: the story

**Two kinds of feet are hidden in one long list. Two bell curves find each other, by going back and forth.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A pile of feet

![how often each length appears](images/a-pile-of-feet.svg)

*how often each length appears*

A shoe seller has measured four hundred feet, and written the lengths into a long list. Unfortunately, he forgot to note which ones belonged to children and which to adults. On average, the feet are almost twenty-four centimetres long. But what use is that? If he orders only this size, it fits hardly anybody. If we draw how often each length appears, we see a large hill on the right, and a smaller one on the left. There seem to be two kinds of feet, mixed together. Can we take the mixture apart again?

```text
400 feet between 14.7 and 29.7 cm, on average 23.8 cm
the first: 25.7, 25.1, 26.8, 26.1, 19.1, 18.1
```

## The hen and the egg

![two guessed bells](images/the-hen-and-the-egg.svg)

*two guessed bells*

The lengths of one kind usually form a bell curve. So we are looking for two bells. If we knew which feet belong to children, it would be easy: calculate their average and their width, done. And if we knew the two bells, it would be easy to say which foot belongs to whom. But we know neither! It is like the hen and the egg. The way out is surprisingly bold. We simply guess two bells, somewhere, and equally wide. That is certainly wrong, but it is a beginning.

```text
round  0: 50% around 20.5 cm, width 3.3 and 50% around 26.4 cm, width 3.3
round  1: 45% around 21.5 cm, width 3.0 and 55% around 25.7 cm, width 2.2
round  5: 43% around 20.6 cm, width 2.4 and 57% around 26.2 cm, width 1.4
round 20: 35% around 19.8 cm, width 1.6 and 65% around 26.0 cm, width 1.5
round 25: 35% around 19.8 cm, width 1.6 and 65% around 26.0 cm, width 1.5
```

## Back and forth

![after five rounds](images/back-and-forth.svg)

*after five rounds*

Now it goes back and forth. First we ask each foot: how much do you belong to the left bell, and how much to the right one? A foot of twenty centimetres says: mostly to the left. One in the middle says: half and half. Then we let the bells move. Each one takes the average of its feet, and each foot counts as much as it belongs there. Then we ask the feet again. After five rounds, the left bell has moved to twenty point six, and it has become narrower. With every round, the bells explain the list better, never worse.

```text
round  0: 50% around 20.5 cm, width 3.3 and 50% around 26.4 cm, width 3.3
round  1: 45% around 21.5 cm, width 3.0 and 55% around 25.7 cm, width 2.2
round  5: 43% around 20.6 cm, width 2.4 and 57% around 26.2 cm, width 1.4
round 20: 35% around 19.8 cm, width 1.6 and 65% around 26.0 cm, width 1.5
round 25: 35% around 19.8 cm, width 1.6 and 65% around 26.0 cm, width 1.5
```

## The bells have found their places

![children on the left, adults on the right](images/the-bells-have-found-their-places.svg)

*children on the left, adults on the right*

After about twenty rounds, nothing moves any more. The left bell stands at nineteen point eight centimetres, and holds thirty-five percent of the feet. Those are the children. The right one stands at twenty-six, with sixty-five percent. In truth, we had made up these feet with twenty and twenty-six centimetres, and sixty-four percent were adults. The computer never saw that. It has worked it out only from a list of numbers without any note.

```text
round  0: 50% around 20.5 cm, width 3.3 and 50% around 26.4 cm, width 3.3
round  1: 45% around 21.5 cm, width 3.0 and 55% around 25.7 cm, width 2.2
round  5: 43% around 20.6 cm, width 2.4 and 57% around 26.2 cm, width 1.4
round 20: 35% around 19.8 cm, width 1.6 and 65% around 26.0 cm, width 1.5
round 25: 35% around 19.8 cm, width 1.6 and 65% around 26.0 cm, width 1.5
```

## A bit of both

![in the middle, it admits its doubt](images/a-bit-of-both.svg)

*in the middle, it admits its doubt*

And now we can ask about a single foot. Nineteen centimetres: certainly a child. Twenty-seven: certainly an adult. But twenty-two? Eighty-seven percent child. Twenty-three? Sixty-eight percent adult. A foot of this length may really belong to either. k-means would have drawn a hard border, and claimed to know it exactly. This model admits its doubt. And that is useful. If the seller is not sure, he can simply ask.

```text
19 cm: 100% child, 0% adult
22 cm: 87% child, 13% adult
23 cm: 32% child, 68% adult
24 cm: 3% child, 97% adult
27 cm: 0% child, 100% adult
```

## It can make up feet

![who understands the mixture can make new ones](images/it-can-make-up-feet.svg)

*who understands the mixture can make new ones*

There is something else that this model can do. It can make up new feet! We roll a die to choose one of the bells, and then draw a length from it. Out come twenty-six point six, twenty-five point two, twenty point seven. These feet do not exist, but they could. A model that has understood how the data come about can make new ones. Remember this idea. The programs that paint pictures and write texts today work in the same spirit, only on an enormous scale.

```text
made up: 26.6, 25.2, 20.7, 26.5, 20.2
```

## What to remember

![guess, ask, move, and repeat](images/what-to-remember.svg)

*guess, ask, move, and repeat*

To sum up. Sometimes two kinds are hidden in one list, and nobody has written down which is which. A mixture model describes them by several bell curves. It guesses the bells, asks each value where it belongs, moves the bells, and repeats that until nothing changes. The answer is not a hard yes or no, but a share for each kind. And since the model has understood how the values come about, it can even make up new ones.

```text
round  0: 50% around 20.5 cm, width 3.3 and 50% around 26.4 cm, width 3.3
round  1: 45% around 21.5 cm, width 3.0 and 55% around 25.7 cm, width 2.2
round  5: 43% around 20.6 cm, width 2.4 and 57% around 26.2 cm, width 1.4
round 20: 35% around 19.8 cm, width 1.6 and 65% around 26.0 cm, width 1.5
round 25: 35% around 19.8 cm, width 1.6 and 65% around 26.0 cm, width 1.5
```

## Everything the demo prints

```text
Foot lengths
  400 feet between 14.7 and 29.7 cm, on average 23.8 cm
  the first: 25.7, 25.1, 26.8, 26.1, 19.1, 18.1

Back and forth
  round  0: 50% around 20.5 cm, width 3.3 and 50% around 26.4 cm, width 3.3
  round  1: 45% around 21.5 cm, width 3.0 and 55% around 25.7 cm, width 2.2
  round  5: 43% around 20.6 cm, width 2.4 and 57% around 26.2 cm, width 1.4
  round 20: 35% around 19.8 cm, width 1.6 and 65% around 26.0 cm, width 1.5
  round 25: 35% around 19.8 cm, width 1.6 and 65% around 26.0 cm, width 1.5

Who belongs where
  19 cm: 100% child, 0% adult
  22 cm: 87% child, 13% adult
  23 cm: 32% child, 68% adult
  24 cm: 3% child, 97% adult
  27 cm: 0% child, 100% adult

Was it right?
  97% of the feet are put into the right group; 64% are really adults

New feet from the model
  made up: 26.6, 25.2, 20.7, 26.5, 20.2
```

[Back to the project](../README.md)
