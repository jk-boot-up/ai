# Training on Many Machines: the story

**The large models learn on thousands of machines at the same time. How do you share such work, so that in the end, everybody has the same result?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Too much for one

![many hands, but who does what?](images/too-much-for-one.svg)

*many hands, but who does what?*

You want to pick the apples in a huge orchard. Alone, you would still be there at Christmas. So you ask three friends to help. Now you have to agree on who does what, and how you bring everything together at the end. It is just the same with large models. One machine would need many years for them. We play it through with something small: a network with about five thousand weights, and five hundred and twelve examples. One worker could easily manage that alone. That is exactly why it is good for practising. We know what has to come out, and can check whether the four have worked properly.

```text
512 examples, and a model with 5,184 weights
```

## Everybody takes some of the examples

![four copies, and different examples](images/everybody-takes-some-of-the-examples.svg)

*four copies, and different examples*

The first way: everybody gets a copy of the whole model, but only a quarter of the examples. Each one works out in which direction the weights should change, as seen from their own examples. That gives four opinions. They are added up, and divided by four. Then all of them change their weights in the same way, and all four copies stay the same. We compare that with one worker who has done everything alone. The result is the same, except for tiny rounding differences. So it is not a trick that is only roughly right. It is the same calculation, only shared out.

```text
4 workers with 128 examples each
the same result as alone: yes
```

## The boss, or a ring?

![in the circle, nobody is overloaded](images/the-boss-or-a-ring.svg)

*in the circle, nobody is overloaded*

How do you add up four opinions? The obvious way is that everybody sends theirs to the boss, who adds them up, and sends the result back. With four, that works. With sixteen, it all piles up on the desk of the boss, more than a hundred and fifty thousand numbers. The others are waiting. So the workers sit down in a circle. Each one cuts their pile into pieces, and only ever hands one piece to the neighbour. After a few rounds, everybody has the complete sum. And now nobody carries more than ten thousand numbers, no matter how many are sitting in the circle.

```text
workers   through a boss   in a ring
      4           31,104       7,776
      8           72,576       9,072
     16          155,520       9,720
so many numbers travel over the busiest desk
```

## An assembly line

![everybody has only one part of the model](images/an-assembly-line.svg)

*everybody has only one part of the model*

But what if the model is so large that it does not even fit into one machine? Then a copy for everybody is no use. So we share out the model itself. Each worker gets one layer, as on an assembly line. The first one does their part, and passes the half-finished work on to the next one. At the end, it goes back along the line. Again, the result is the same as alone. But one hundred and thirty-one thousand numbers have travelled, much more than before. And while the last one is working, the first one has nothing to do. So in practice, the next examples follow right behind.

```text
3 workers, each with one layer, the largest has 4,096 of 5,184 weights
the same result as alone: yes
131,072 numbers travel, the half-finished work
```

## Twice as many, twice as fast?

![the work gets smaller, the talking does not](images/twice-as-many-twice-as-fast.svg)

*the work gets smaller, the talking does not*

If four workers are good, then sixty-four must be great! We work it out. With two, it is one point seven times as fast. With four, two and a half times. With eight, a little more than three times. And with sixty-four, not even five times! What happened? The work gets smaller with every worker. But the talking does not. In the end, everybody spends most of the time handing round pieces. You know that from meetings. That is why the connection between the machines is just as important as the machines themselves, and often just as expensive.

```text
workers   seconds for a step   times as fast
      1                 1.00             1.0
      2                 0.60             1.7
      4                 0.40             2.5
      8                 0.30             3.3
     64                 0.21             4.7
```

## What to remember

![share the work, and keep the talking short](images/what-to-remember.svg)

*share the work, and keep the talking short*

To sum up. There are two ways of sharing. Either everybody has the whole model and some of the examples, or everybody has a part of the model. Both give the same result as one machine alone. The opinions are best added up in a ring, because then nobody is overloaded. If the model is too large for one machine, an assembly line helps, but then a lot of half-finished work has to travel. And more machines only help as long as they do not spend all their time talking. In the next version, real programs run side by side, and a library does the talking for them.

```text
workers   through a boss   in a ring
      4           31,104       7,776
      8           72,576       9,072
     16          155,520       9,720
so many numbers travel over the busiest desk
```

## Everything the demo prints

```text
Too much for one
  512 examples, and a model with 5,184 weights

Everybody takes a part of the examples
  4 workers with 128 examples each
  the same result as alone: yes

Who carries the most
  workers   through a boss   in a ring
        4           31,104       7,776
        8           72,576       9,072
       16          155,520       9,720
  so many numbers travel over the busiest desk

An assembly line
  3 workers, each with one layer, the largest has 4,096 of 5,184 weights
  the same result as alone: yes
  131,072 numbers travel, the half-finished work

Twice as many, twice as fast
  workers   seconds for a step   times as fast
        1                 1.00             1.0
        2                 0.60             1.7
        4                 0.40             2.5
        8                 0.30             3.3
       64                 0.21             4.7
```

[Back to the project](../README.md)
