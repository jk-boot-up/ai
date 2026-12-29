# Principal Components: the story

**Turn the lamp until the shadow shows as much as possible. Then a few numbers say almost everything.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A teapot and its shadow

![sixty leaves, two numbers each](images/a-teapot-and-its-shadow.svg)

*sixty leaves, two numbers each*

Hold a teapot in front of a lamp. On the wall, you see its shadow. If the lamp shines from above, the shadow is a round blob, and nobody recognises the teapot. If it shines from the side, you see the handle and the spout, and you know at once what it is. The shadow is always flat. But one shadow tells you far more than another. Now to something simpler: sixty leaves. For each, we have measured the length and the width. Those are two numbers. Could one number do, if we choose the right shadow?

```text
60 leaves, such as 8.1 cm long and 4.5 cm wide
```

## Turn the lamp

![the further apart, the more you see](images/turn-the-lamp.svg)

*the further apart, the more you see*

A shadow on a line is easy to make: each leaf falls straight onto the line. Now we turn the line, and look at how far apart the shadows are. If we only look at the length, their spread is four point six. If we only look at the width, it is one point three. Straight across, all of them fall almost onto the same place, and the spread is nearly zero. We would no longer see any difference between the leaves. That is the round blob. Good shadows are spread out as far as possible.

```text
only the length  spread 4.61
only the width   spread 1.27
half and half    spread 5.16
across           spread 0.16
the best one     spread 5.72, direction 0.89 length and 0.45 width
```

## The best direction

![each leaf falls onto the best line](images/the-best-direction.svg)

*each leaf falls onto the best line*

The best direction lies right along the cloud, a bit slanted. Its spread is five point seven, more than for the length alone. It is made of two parts of length, and one part of width. What does it mean? It is simply the size of the leaf. Long leaves are also wide. Nobody has measured the size, and there is no column with this name. The computer has discovered it. This direction is called the first principal component.

```text
only the length  spread 4.61
only the width   spread 1.27
half and half    spread 5.16
across           spread 0.16
the best one     spread 5.72, direction 0.89 length and 0.45 width
```

## One number is enough

![from two numbers to one, and back](images/one-number-is-enough.svg)

*from two numbers to one, and back*

Now we write down only one number for each leaf: its place on this line. The first leaf gets almost zero, so it is of average size. Can we calculate back? From this one number, we get a length of eight point three, and a width of four point one centimetres. In truth, it was eight point one and four point five. That is close! The single number holds ninety-seven percent of all the differences. What is lost are the small whims: one leaf is a little narrower, and another a little wider.

```text
the first leaf becomes +0.09, and back again 8.3 by 4.1 cm
this one number holds 97.2% of the differences
```

## Five marks, two gifts

![two directions tell 94 percent](images/five-marks-two-gifts.svg)

*two directions tell 94 percent*

With two columns, that is a nice game. With more, it becomes powerful. Two hundred pupils have marks in algebra, geometry, physics, poetry and history. Five numbers each. Nobody can draw that. But the first direction already holds fifty-eight percent of all the differences, and the second thirty-six. Together, that is ninety-four percent. The other three are hardly worth mentioning. So five marks really tell only two things.

```text
direction A: 58.4%, together 58.4%
direction B: 36.0%, together 94.4%
direction C:  2.4%, together 96.7%
direction D:  1.8%, together 98.5%
direction E:  1.5%, together 100.0%
```

## What do they mean?

![the names come from us](images/what-do-they-mean.svg)

*the names come from us*

Which two things? In the first direction, all five subjects have the same sign. Whoever is far ahead there is good at everything. In the second one, poetry and history pull one way, and the three subjects with numbers pull the other way. So it tells whether somebody is more a friend of words or of numbers. The computer has not given them these names. That was us. It only found out in which directions the pupils differ. The meaning is something that we have to find, and sometimes there is none.

```text
A: algebra +0.53, geometry +0.52, physics +0.52, poetry +0.30, history +0.31
B: algebra -0.27, geometry -0.25, physics -0.23, poetry +0.66, history +0.62
```

## What to remember

![a good shadow says almost everything](images/what-to-remember.svg)

*a good shadow says almost everything*

To sum up. Data with many columns are like a teapot, and you can look at their shadow. Turn the lamp until the shadow is spread out as far as possible. That is the first principal component. Then look for the next best direction, at right angles to it. Often a few of them are enough, because many columns say almost the same. You can draw them, store them, and even calculate back. Bring all columns to the same scale first, and be careful when you give the directions a name.

```text
only the length  spread 4.61
only the width   spread 1.27
half and half    spread 5.16
across           spread 0.16
the best one     spread 5.72, direction 0.89 length and 0.45 width
```

## Everything the demo prints

```text
Leaves in two numbers
  60 leaves, such as 8.1 cm long and 4.5 cm wide

Turn the lamp
  only the length  spread 4.61
  only the width   spread 1.27
  half and half    spread 5.16
  across           spread 0.16
  the best one     spread 5.72, direction 0.89 length and 0.45 width

One number in place of two
  the first leaf becomes +0.09, and back again 8.3 by 4.1 cm
  this one number holds 97.2% of the differences

Five marks
  direction A: 58.4%, together 58.4%
  direction B: 36.0%, together 94.4%
  direction C:  2.4%, together 96.7%
  direction D:  1.8%, together 98.5%
  direction E:  1.5%, together 100.0%

What the directions mean
  A: algebra +0.53, geometry +0.52, physics +0.52, poetry +0.30, history +0.31
  B: algebra -0.27, geometry -0.25, physics -0.23, poetry +0.66, history +0.62

Back from two numbers to five marks
  a pupil: [55, 59, 51, 75, 61] becomes [54, 55, 56, 68, 68]
  on average 2.4 points wrong
```

[Back to the project](../README.md)
