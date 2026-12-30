# Quantisation: the story

**Does a weight have to be stored with eight decimal places? If you round it, a model fits into a quarter of the memory.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## How exact does it have to be?

![everybody has to step onto a rung](images/how-exact-does-it-have-to-be.svg)

*everybody has to step onto a rung*

If somebody asks how tall you are, you do not say, one metre, seventy-three point four one eight. You round. Everybody is happy with that. Computers are more thorough. They store each weight of a network with many decimal places. That takes up a lot of room. So let us round, too. Imagine a ladder with fixed rungs. Each number has to step onto the nearest rung, and we only write down which one that is. With eight bits, the ladder has over two hundred and fifty rungs, and you hardly notice any difference. With two bits, there are only three rungs left.

```text
exact      0.82  -0.31   0.07  -1.20   0.55
8 bits     0.82  -0.31   0.07  -1.20   0.55   rungs [87, -33, 7, -127, 58], 0.009 apart
4 bits     0.86  -0.34   0.00  -1.20   0.51   rungs [5, -2, 0, -7, 3], 0.171 apart
2 bits     1.20   0.00   0.00  -1.20   0.00   rungs [1, 0, 0, -1, 0], 1.200 apart
```

## Does the model notice?

![an eighth of the memory, and just as good](images/does-the-model-notice.svg)

*an eighth of the memory, and just as good*

Now we do that with a finished network that reads handwritten digits. In its exact form, it takes up almost thirty-eight thousand bytes, and is right in ninety-eight percent of the cases. With eight bits, it is four times smaller, and just as good. With four bits, it is eight times smaller, and still just as good! Only with three does it lose a little. And with two bits, it falls to eighty-one percent. Isn't that astonishing? We have thrown away seven eighths of the memory, and nothing happened. Many small rounding errors simply cancel each other out.

```text
32 bits: 37,888 bytes, 98.2% right
 8 bits:  9,472 bytes, 98.2% right
 4 bits:  4,736 bytes, 98.2% right
 3 bits:  3,552 bytes, 97.2% right
 2 bits:  2,368 bytes, 80.9% right
```

## One giant in the class photo

![a ladder for each row](images/one-giant-in-the-class-photo.svg)

*a ladder for each row*

But there is a trap. A photographer wants to take a picture of a class, and a giant is standing in the middle. In order to get him into the picture, the photographer has to go so far away that the children become tiny dots. This also happens with numbers. If one row of the table is very large, the rungs move far apart, and all the small numbers land on zero. Then our network falls to eleven percent, and that is guessing. The remedy is simple. Each row gets a ladder of its own. And at once, it is ninety-eight percent again.

```text
one ladder for the whole table  10.7% right with 4 bits
a ladder for each row           98.2% right with 4 bits
exact, it is still 98.2%
```

## Calculate with whole numbers

![simple for the chip, and good for the battery](images/calculate-with-whole-numbers.svg)

*simple for the chip, and good for the battery*

Rounding does not only save room. If the weights are only numbers of rungs, they are whole numbers. And a computer can multiply small whole numbers much more easily than long decimal numbers. So we round the picture as well, multiply everything with whole numbers, and only at the very end do we take into account how far apart the rungs were. The result is right in ninety-eight percent, exactly as before. That is why there are special chips in telephones that can do only this. They need little power, and your phone does not get hot in your pocket.

```text
everything with whole numbers from -127 to 127: 98.2% right
```

## Two in one byte

![socks belong in the shoes](images/two-in-one-byte.svg)

*socks belong in the shoes*

There is one more practical question. The smallest box in the memory of a computer is one byte, and that is eight bits. But our numbers need only four. If each one got a box of its own, half of it would be empty. So we put two into each box, one on the left and one on the right. Eight thousand numbers fit into four thousand bytes. When we need them, we take them out again, and nothing has been lost. It is like packing a suitcase. If you put the socks into the shoes, there is suddenly room for much more.

```text
8,192 numbers in 4,096 bytes, and nothing is lost: True
```

## What to remember

![a diet for models](images/what-to-remember.svg)

*a diet for models*

To sum up. The weights of a model do not have to be exact. If each of them steps onto the nearest rung of a ladder, eight or four bits are enough. Each row should have a ladder of its own, so that one giant does not spoil everything. And whole numbers are quicker to calculate with. For a model with seven billion weights, this means three and a half gigabytes in place of fourteen. Suddenly, it fits into an ordinary computer. Our network could only read digits, though. Does a language model survive such a diet as well?

```text
7 billion weights   16 bits:    14 GB, 8 bits:    7 GB, 4 bits:   3.5 GB
70 billion weights  16 bits:   140 GB, 8 bits:   70 GB, 4 bits:  35.0 GB
```

## Everything the demo prints

```text
A ladder for numbers
  exact      0.82  -0.31   0.07  -1.20   0.55
  8 bits     0.82  -0.31   0.07  -1.20   0.55   rungs [87, -33, 7, -127, 58], 0.009 apart
  4 bits     0.86  -0.34   0.00  -1.20   0.51   rungs [5, -2, 0, -7, 3], 0.171 apart
  2 bits     1.20   0.00   0.00  -1.20   0.00   rungs [1, 0, 0, -1, 0], 1.200 apart

A model on the ladder
  32 bits: 37,888 bytes, 98.2% right
   8 bits:  9,472 bytes, 98.2% right
   4 bits:  4,736 bytes, 98.2% right
   3 bits:  3,552 bytes, 97.2% right
   2 bits:  2,368 bytes, 80.9% right

One row spoils everything
  one ladder for the whole table  10.7% right with 4 bits
  a ladder for each row           98.2% right with 4 bits
  exact, it is still 98.2%

Calculate with whole numbers
  everything with whole numbers from -127 to 127: 98.2% right

Two in one byte
  8,192 numbers in 4,096 bytes, and nothing is lost: True

Large models
  7 billion weights   16 bits:    14 GB, 8 bits:    7 GB, 4 bits:   3.5 GB
  70 billion weights  16 bits:   140 GB, 8 bits:   70 GB, 4 bits:  35.0 GB
```

[Back to the project](../README.md)
