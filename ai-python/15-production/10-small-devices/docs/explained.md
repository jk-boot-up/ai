# Models for Small Devices: the story

**Two hundred thousand bytes become six hundred. The digits are still read, and hardly any worse. How is that possible?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A file for every device

![like a picture that opens anywhere](images/a-file-for-every-device.svg)

*like a picture that opens anywhere*

Our network reads handwritten digits. It has about fifty thousand weights, and ninety-eight percent of its answers are right. But so far, it only runs with a large library for training. No telephone wants to have that on board. So we pack it. The file only says: multiply by these numbers, cut off what is below zero, multiply again. That is all a finished network needs. There is a common format for it, which telephones, browsers and cars can read, just like a picture that you can open anywhere. We take the exam again with this file. The answers are the same.

```text
50,826 weights, 203.6 KB, 98.0% of the digits are right
the file gives the same answers as before: yes
```

## One byte instead of four

![nobody weighs flour to a thousandth of a gram](images/one-byte-instead-of-four.svg)

*nobody weighs flour to a thousandth of a gram*

Every weight takes up four bytes. With those, you can write down numbers with seven digits. But does anybody need that? If you bake a cake, you do not weigh the flour to a thousandth of a gram. So we round off. Every weight gets only one byte, and that means two hundred and fifty-six possible values. The file shrinks from two hundred and four kilobytes to fifty-five. And the exam? Ninety-seven point eight percent are right, instead of ninety-eight. In five hundred digits, that is a single one more that goes wrong. That is a very good bargain.

```text
54.7 KB instead of 203.6 KB, 97.8% right
```

## A small pupil

![a good teacher says more than right or wrong](images/a-small-pupil.svg)

*a good teacher says more than right or wrong*

We can also build a smaller network from the start. But small ones find it hard to learn. So it gets a teacher: the large network. The teacher does not only say, this is a seven. It says, this is a seven, but it looks a little like a one. That is worth more than the bare answer. With two thousand four hundred weights, the pupil is just as good as its teacher. With six hundred, the teacher makes no difference. But with three hundred, the pupil fails completely on its own, with thirty-one percent. With a teacher, it still manages seventy-nine.

```text
2,410 weights: alone 97.8%, with a teacher 98.0%
  610 weights: alone 95.8%, with a teacher 95.8%
  310 weights: alone 30.6%, with a teacher 79.0%
```

## Both together

![three hundred times less, and it can still read](images/both-together.svg)

*three hundred times less, and it can still read*

Now we do both. We take the pupil with six hundred weights, and round them off as well. Altogether, two hundred and three thousand bytes of weights have become about six hundred. That is three hundred times less! And more than ninety-five percent of the digits are still right. Six hundred bytes, that is shorter than what I have just told you. It fits into a watch, into a toy, or into a letterbox that reads the house number. Many devices around you contain such tiny networks. Your telephone uses one all the time, to listen for its name.

```text
from 203,304 bytes of weights to 610, and 95.4% right
```

## A language model in a telephone

![three gigabytes are free, and not one more](images/a-language-model-in-a-telephone.svg)

*three gigabytes are free, and not one more*

And what about a language model? Suppose three gigabytes are free in the telephone. A small one, with less than two billion weights, would need nearly seven at full precision. It does not fit. With only four bits for each weight, it needs less than one. It fits! But there is a second limit. For every single word, all of the weights have to be fetched from the memory once. So the small one manages at most about sixty words a second, and one with four billion weights twenty-five. With seventy billion, there is no hope. For that, the telephone has to ask a server.

```text
3 GB are free, and 50 GB a second come out of the memory
 1.7 billion weights, 32 bits:  6.8 GB, does not fit
 1.7 billion weights, 16 bits:  3.4 GB, does not fit
 1.7 billion weights,  4 bits:  0.8 GB, fits, at most 59 words a second
   4 billion weights,  4 bits:  2.0 GB, fits, at most 25 words a second
   8 billion weights,  4 bits:  4.0 GB, does not fit
  70 billion weights,  4 bits: 35.0 GB, does not fit
```

## What to remember

![small enough for a pocket](images/what-to-remember.svg)

*small enough for a pocket*

To sum up. Pack a finished network into a common file, and it runs on almost any device. Round the weights off to one byte, or even to half a byte, and hardly anything is lost. Let a small pupil learn from a large teacher. With language models, count twice: does it fit into the memory, and how quickly can it be fetched from there? After each step, take the exam again. With that, you can build a model, look after it, and bring it to people. One question is still open, and it is the most important one. Is it also fair to all of them?

```text
2,410 weights: alone 97.8%, with a teacher 98.0%
  610 weights: alone 95.8%, with a teacher 95.8%
  310 weights: alone 30.6%, with a teacher 79.0%
```

## Everything the demo prints

```text
A file for every device
  50,826 weights, 203.6 KB, 98.0% of the digits are right
  the file gives the same answers as before: yes

One byte instead of four
  54.7 KB instead of 203.6 KB, 97.8% right

A small pupil
  2,410 weights: alone 97.8%, with a teacher 98.0%
    610 weights: alone 95.8%, with a teacher 95.8%
    310 weights: alone 30.6%, with a teacher 79.0%

Both together
  from 203,304 bytes of weights to 610, and 95.4% right

A language model in a telephone
  3 GB are free, and 50 GB a second come out of the memory
   1.7 billion weights, 32 bits:  6.8 GB, does not fit
   1.7 billion weights, 16 bits:  3.4 GB, does not fit
   1.7 billion weights,  4 bits:  0.8 GB, fits, at most 59 words a second
     4 billion weights,  4 bits:  2.0 GB, fits, at most 25 words a second
     8 billion weights,  4 bits:  4.0 GB, does not fit
    70 billion weights,  4 bits: 35.0 GB, does not fit
```

[Back to the project](../README.md)
