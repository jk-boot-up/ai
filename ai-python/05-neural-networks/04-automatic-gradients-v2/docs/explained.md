# Automatic Gradients with PyTorch: the story

**The same numbers with a memory, but now a thousand lemonade stands answer at once.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The same stand, a new engine

![the same slopes as in our own engine](images/the-same-stand-a-new-engine.svg)

*the same slopes as in our own engine*

The lemonade stand is back. We have built our own small engine, in which every number remembers where it comes from. That was good for understanding. But for a real network, it would be much too slow, because each single number carries its own backpack. Now we take a library that many researchers use every day. We write down the same formula, and ask the same question. The answers are the same, too: one more on the price brings twenty-one, and one more lemon costs five. So there is no magic inside.

```text
one more on the price: +21.0; one more lemon: -5.2
```

## It remembers as well

![from the result back to the beginning](images/it-remembers-as-well.svg)

*from the result back to the beginning*

You can look into the memory of the result. The profit says: I come from a multiplication. Before that, there was an addition, and before that a subtraction, and right at the beginning stands the price. It is the same family tree as before. The difference is that at each place there can be a whole table, with a thousand or a million numbers. The library remembers only one single step for all of them. So the memory stays small, and the work can be done in one go.

```text
Mul <- Add <- Sub <- RsubBackward1 <- Mul <- AccumulateGrad ...
```

## A thousand stands at once

![at the top of the hill, the slope is zero](images/a-thousand-stands-at-once.svg)

*at the top of the hill, the slope is zero*

Now it gets impressive. A thousand stands try a thousand different prices, from one to six. We ask only once, and get a thousand slopes back. As long as the slope is above zero, it is worth raising the price. At three point zero five, it is exactly zero, and from there on the profit falls. So the best price lies there, if there are three lemons in the jug. You have just found the top of a hill, without drawing the hill. The slope alone has told you.

```text
1,000 slopes in one walk back; the profit rises up to a price of 3.05, and then it falls
```

## Two traps

![clear the slopes before each round](images/two-traps.svg)

*clear the slopes before each round*

There are two traps, and nearly everybody falls into them. The first one: if you ask for the slope three times, you get eighteen in place of six. The library adds up everything that comes back, and nobody has cleared the table in between. So before each round, wipe it clean. The other trap: sometimes a result has no memory, because somebody switched it off, to save space. Then nothing can come back, and the network does not learn. If a network does not learn at all, look at these two things first.

```text
asked three times without clearing: 18 in place of 6
without a memory, nothing can come back: False
```

## The slope of the slope

![speed, and how hard you press the pedal](images/the-slope-of-the-slope.svg)

*speed, and how hard you press the pedal*

The library can even ask about the slope itself. Take a number to the power of three, at the place three. The slope is twenty-seven. And how quickly does this slope grow? By eighteen for each step. In a car, that would be the speed, and how hard you press the pedal. Most networks do not need this. But sometimes it is useful to know whether the ground below you is bent or flat, and a few clever methods use it for larger steps. It is good to know that it works.

```text
x to the power of three at 3: slope 27, and this slope grows by 18
```

## A rule of our own

![round on the way there, pretend on the way back](images/a-rule-of-our-own.svg)

*round on the way there, pretend on the way back*

Finally, we teach the library something. Suppose that a number has to be rounded, perhaps to save space. Two point three becomes two. But rounding is like a staircase: flat everywhere, and so the slope is zero. The blame would get stuck there, and everything before it would never learn. So we write our own rule. On the way forwards, we round. On the way back, we simply pretend that nothing happened, and pass the slope on. That is a little white lie. But it works, and large models are made smaller in this way.

```text
2.3 is rounded, so the result is 10, but the slope 5 still comes back
```

## What to remember

![forwards by you, backwards by the library](images/what-to-remember.svg)

*forwards by you, backwards by the library*

To sum up. A library with automatic gradients does the same as our own small engine: it remembers how everything was calculated, and walks back. But it does so with whole tables, and that makes it fast. You only write down the way forwards. Clear the slopes before each round, and make sure that the memory is switched on while you are learning. If something has no useful slope, you can write a rule of your own. With this tool, we can now build networks as large as we like.

```text
1,000 slopes in one walk back; the profit rises up to a price of 3.05, and then it falls
```

## Everything the demo prints

```text
The same answers
  one more on the price: +21.0; one more lemon: -5.2

What it remembers
  Mul <- Add <- Sub <- RsubBackward1 <- Mul <- AccumulateGrad ...

A thousand stands at once
  1,000 slopes in one walk back; the profit rises up to a price of 3.05, and then it falls

Walk uphill
  after 300 steps: price 4.10, lemons 6.00, profit 52.9

Two traps
  asked three times without clearing: 18 in place of 6
  without a memory, nothing can come back: False

The slope of the slope
  x to the power of three at 3: slope 27, and this slope grows by 18

A rule of our own
  2.3 is rounded, so the result is 10, but the slope 5 still comes back
```

[Back to the project](../README.md)
