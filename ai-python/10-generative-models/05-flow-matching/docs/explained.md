# Flow Matching: the story

**Why take detours? Draw a straight line from the noise to the picture, and learn only the direction.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Why take detours?

![simply go straight](images/why-take-detours.svg)

*simply go straight*

The way through the fog works well, but it is rather roundabout. There are shares, and levels, and at each step, fog is taken away and some of it put back. Then somebody asked a wonderfully naive question. Why don't we simply go straight? On one side, there is noise. On the other side, there is a picture. Between two points, you can always draw a straight line. If you walk along it, the noise slowly turns into the picture. All you need to know is: in which direction?

```text
the error falls from 1.77 to 0.47; it stays above zero, for many lines cross at each place
```

## Stand on the line, and ask

![the average of all directions](images/stand-on-the-line-and-ask.svg)

*the average of all directions*

The training could hardly be simpler. Take some noise, and take a real digit. Draw the line between them, and stand anywhere on it. Now ask the network: where does it go from here? The right answer is the picture minus the noise, and that is a plain subtraction. The error falls from one point eight to about a half, and stays there. That is no failure. At every place, many lines cross, one going to a three, and another one to an eight. The network cannot know which is meant. So it learns the average direction, and that is exactly what we need.

```text
the error falls from 1.77 to 0.47; it stays above zero, for many lines cross at each place
```

## On the way

![ask for the direction, and take a step](images/on-the-way.svg)

*ask for the direction, and take a step*

Now we go. We begin with noise, and ask for the direction. We take a small step, and ask again. After a third of the way, it is still flickering. After two thirds, a digit shows through. At the end, it is there. It feels like the way through the fog, but it is simpler. We never put any fog back, and never throw any dice on the way. Everything is decided by the noise at the beginning. If you start twice with the same noise, you get the same digit twice. And if you change it a little, the digit changes a little.

```text
..######  ##..OO     oo####  ##..::     ::####::OO  ..       ####::::
  ......  ##::##     ..::::..OO..oo     ::oooo::oo  ..     ::OOoo::..
::##  oo##..##OO   ..oo..::OO..oo::     oo..::OO......     ::..::oo
::##  ::    oo##   ..##  oo..  ::oo     oo  oo..  ....     ..  oo::
##  OOOO    ::oo   OO  ooOO    ..::   ::  ..OO      ..         ##
ooooOOOOOO  ##     ::::oooooo  oo     ....::OO::  ..         ::OO
::  ::::##OO  ::   ..  ::oo##oo  ..       ooooOOoo           ##OOOOoo
....##..oo######     ..##oooo##OOOO     ..##OOOO##OO::       ########OO
```

## How many steps?

![two steps are nearly enough](images/how-many-steps.svg)

*two steps are nearly enough*

How often do we have to ask? With one single giant step, nothing comes out, zero percent. But with only two steps, it is seventy-five percent! With ten, it is eighty-two. The way through the fog reached about sixty, with the same digits and an equally large network. So it is not only simpler, but better as well. The reason is that the ways are nearly straight. On average, they are only six percent longer than a straight line. On a nearly straight road, you can take long steps, without getting off it.

```text
 1 step :   0% clear,  0 different digits
 2 steps:  75% clear, 10 different digits
 5 steps:  80% clear, 10 different digits
10 steps:  82% clear, 10 different digits
30 steps:  81% clear, 10 different digits
the way is 1.06 times as long as a straight line
```

## Make the way even straighter

![on a straight road, one step is enough](images/make-the-way-even-straighter.svg)

*on a straight road, one step is enough*

Can we do it in one step? The ways still have small bends, because so many lines crossed in the training. Here is a clever trick. We let the finished network walk four thousand times, and write down where it started, and where it arrived. Then it learns once more, with exactly these pairs. Now no lines cross any more, and the ways become perfectly straight. And with one single step, sixty-four percent are clear, in place of none! It costs a little quality, though, because it learns from its own pictures, with all their mistakes.

```text
learned again from its own ways: 1.00 times as long
 1 step :  64% clear, 10 different digits
 2 steps:  68% clear, 10 different digits
 5 steps:  72% clear, 10 different digits
```

## There and back

![every picture has its own noise](images/there-and-back.svg)

*every picture has its own noise*

Because nothing is random on the way, you can also walk it backwards. We take a finished digit, and go back step by step, until only noise is left. And it is the very same noise that we started with! So every digit has its own noise, and every noise has its own digit. That is useful. If you want to change a real photo, you first walk back to its noise. Then you set off again, with a slightly different wish. The picture stays nearly the same, and only the hair has suddenly become red.

```text
from the digit back to the noise, the start is found again with 100% likeness
```

## What to remember

![the straight way is the best](images/what-to-remember.svg)

*the straight way is the best*

To sum up. Draw a straight line from the noise to a picture, stand on it, and learn the direction. To paint, begin with noise, ask for the direction, take a step, and ask again. That is simpler than the fog, and a few steps are enough. If you learn once more from your own ways, they become so straight that a single step will do. And you can walk back, too. That is why most new painting machines do it like this. But so far, they paint whatever they like. How do you tell them what you would like to have?

```text
the error falls from 1.77 to 0.47; it stays above zero, for many lines cross at each place
```

## Everything the demo prints

```text
Only the direction
  the error falls from 1.77 to 0.47; it stays above zero, for many lines cross at each place

On the way
  ..######  ##..OO     oo####  ##..::     ::####::OO  ..       ####::::
    ......  ##::##     ..::::..OO..oo     ::oooo::oo  ..     ::OOoo::..
  ::##  oo##..##OO   ..oo..::OO..oo::     oo..::OO......     ::..::oo
  ::##  ::    oo##   ..##  oo..  ::oo     oo  oo..  ....     ..  oo::
  ##  OOOO    ::oo   OO  ooOO    ..::   ::  ..OO      ..         ##
  ooooOOOOOO  ##     ::::oooooo  oo     ....::OO::  ..         ::OO
  ::  ::::##OO  ::   ..  ::oo##oo  ..       ooooOOoo           ##OOOOoo
  ....##..oo######     ..##oooo##OOOO     ..##OOOO##OO::       ########OO

How many steps
   1 step :   0% clear,  0 different digits
   2 steps:  75% clear, 10 different digits
   5 steps:  80% clear, 10 different digits
  10 steps:  82% clear, 10 different digits
  30 steps:  81% clear, 10 different digits
  the way is 1.06 times as long as a straight line

Make the way straight
  learned again from its own ways: 1.00 times as long
   1 step :  64% clear, 10 different digits
   2 steps:  68% clear, 10 different digits
   5 steps:  72% clear, 10 different digits

There and back
  from the digit back to the noise, the start is found again with 100% likeness
```

[Back to the project](../README.md)
