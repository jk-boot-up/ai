# Convolutional Network with PyTorch: the story

**Shake and turn the digits, and the network learns more from the same examples. Then cover them, and see what it looks at.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Ten lines, and it reads

![ten lines are enough](images/ten-lines-and-it-reads.svg)

*ten lines are enough*

By hand, our network for seeing took quite a bit of work. With the library, it is ten lines: windows, equally loud, bend, smaller, and that several times. There is one new thing at the end. We take the average of each window over the whole sheet. So all that remains is how much of each thing was there, and no longer where. After twenty-five rounds, it reads ninety-eight percent of the new digits, wherever they are. By hand, it was ninety-one. Can we send it into the world like that?

```text
surprise 2.30 -> 0.002; new digits: 98.0% right
```

## What if somebody writes at an angle?

![the same seven, again and again a little different](images/what-if-somebody-writes-at-an-angle.svg)

*the same seven, again and again a little different*

Now somebody comes who writes at an angle. We turn the digits of the exam. You can still read them without any trouble. But our network falls from ninety-eight to fifty-five percent! It has never seen anything like that. The remedy is simple: show it. While it is learning, we turn, stretch and move each digit a little, a bit differently each time. It is still the same digit, but for the network it is a new example. Like this, twelve hundred digits become infinitely many, and it does not cost anything.

```text
learned only as they are  new digits 98.0%, turned ones 54.6%
learned shaken as well    new digits 97.2%, turned ones 84.4%
```

## Does shaking help?

![it helps against what you practise](images/does-shaking-help.svg)

*it helps against what you practise*

The network that has learned with shaken digits now reads eighty-four percent of the turned ones, compared with fifty-five. That is an enormous difference. With normal digits, it has become slightly worse, ninety-seven in place of ninety-eight percent. And with only one hundred and fifty digits to learn from, it helps a little, but not much. So shaking is no magic. It helps against exactly what you shake. So ask yourself: what will really happen outside? Bad light? Then change the brightness. A crooked camera? Then turn it.

```text
learned only as they are  new digits 98.0%, turned ones 54.6%
learned shaken as well    new digits 97.2%, turned ones 84.4%
```

## What does it look at?

![cover it, and see whether the answer suffers](images/what-does-it-look-at.svg)

*cover it, and see whether the answer suffers*

A network says: this is a seven. But why? Maybe it only looks at a speck in the corner. We can find that out. We cover the digit with a small patch, first at the top left, then a bit further, until the patch has been everywhere. Each time, we ask again. If the answer stays the same, that place was not important. If it suddenly gets unsure, it was. With our seven, it looks at the right end of the top bar, and at the middle, where the small crossbar is. That makes sense! These are the places by which you would recognise it, too.

```text
                               . . . . . . . . . . . .
                               . . . . . . . . . . . .
                               . . . . . . . . . . . .
                               . . . . . . . . . . . .
                               . . . . . . . . . . . .
                               . . . . . . . ####. . .
            oo@@@@oo           . . . . . . ######. . .
          oooo::OO::           . . . . . . . . . . . .
          OO::  oo..           . . . . . ########. . .
          ..  ..oo             . . . . . ########. . .
            OO@@@@::           . . . . . . . . . . . .
          ..OOOO::             . . . . . . . . . . . .
            ::::               . . . . . . . . . . . .
            OO..               . . . . . . . . . . . .
```

## Right for the wrong reasons

![the snow was not the wolf](images/right-for-the-wrong-reasons.svg)

*the snow was not the wolf*

Why do we take so much trouble? There is a famous story. A network could tell wolves from huskies very well. Until somebody checked what it was looking at. It was the snow! In nearly all photos of wolves, there had been snow on the ground. The animal did not interest the network at all. In medicine, such a mistake could be terrible. So a good number in the exam is not enough. You should also know whether the network looks at the right place. Trust is good, and covering is better.

```text
                               . . . . . . . . . . . .
                               . . . . . . . . . . . .
                               . . . . . . . . . . . .
                               . . . . . . . . . . . .
                               . . . . . . . . . . . .
                               . . . . . . . ####. . .
            oo@@@@oo           . . . . . . ######. . .
          oooo::OO::           . . . . . . . . . . . .
          OO::  oo..           . . . . . ########. . .
          ..  ..oo             . . . . . ########. . .
            OO@@@@::           . . . . . . . . . . . .
          ..OOOO::             . . . . . . . . . . . .
            ::::               . . . . . . . . . . . .
            OO..               . . . . . . . . . . . .
```

## What to remember

![practise what will really happen](images/what-to-remember.svg)

*practise what will really happen*

To sum up. With the library, a network for seeing is quickly built. If you change the examples a little while learning, by turning, moving and stretching, you get as many new ones as you like. That helps against exactly the things that you practise. But do not change the meaning: a six on its head is a nine. And look at what the network looks at, by covering piece after piece. Only if it is right for the right reasons can you rely on it.

```text
learned only as they are  new digits 98.0%, turned ones 54.6%
learned shaken as well    new digits 97.2%, turned ones 84.4%
```

## Everything the demo prints

```text
The network
  14,474 weights in 3 layers of windows

It learns to read
  surprise 2.30 -> 0.002; new digits: 98.0% right

More examples for free
  learned only as they are  new digits 98.0%, turned ones 54.6%
  learned shaken as well    new digits 97.2%, turned ones 84.4%

Only a few examples
  150 digits, as they are  82.8%
  150 digits, shaken       84.0%

What does it look at
                                 . . . . . . . . . . . .
                                 . . . . . . . . . . . .
                                 . . . . . . . . . . . .
                                 . . . . . . . . . . . .
                                 . . . . . . . . . . . .
                                 . . . . . . . ####. . .
              oo@@@@oo           . . . . . . ######. . .
            oooo::OO::           . . . . . . . . . . . .
            OO::  oo..           . . . . . ########. . .
            ..  ..oo             . . . . . ########. . .
              OO@@@@::           . . . . . . . . . . . .
            ..OOOO::             . . . . . . . . . . . .
              ::::               . . . . . . . . . . . .
              OO..               . . . . . . . . . . . .
```

[Back to the project](../README.md)
