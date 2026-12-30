# Automatic Gradients: the story

**Give every number a memory, and it can tell you by itself what would change if it were a little larger.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A lemonade stand

![what should we change?](images/a-lemonade-stand.svg)

*what should we change?*

Two children sell lemonade. A cup costs two, and there are three lemons in each jug. If it is expensive, fewer people come. If it tastes of lemon, more people come. But lemons cost money, too. Today they have earned thirty-five. In the evening, they ask themselves: should we raise the price? Should we use more lemons? For each of the two things, they want to know one simple number. How much more would we earn if it were a little higher? That is exactly the question of a network about each of its weights.

```text
price 2, 3 lemons in a jug: profit 35
```

## A number with a memory

![every number knows where it comes from](images/a-number-with-a-memory.svg)

*every number knows where it comes from*

Now we do something unusual. We build numbers that have a memory. When two of them are multiplied, a new number is made, and it remembers: I was made by multiplying these two. The profit remembers that it is thirty-two guests times one point one for each. The guests remember that they were made from the price and the lemons. So behind the profit, there is a whole family tree. We did not have to draw it. It grew by itself while we were calculating, as if by the way.

```text
the profit was made with '*' from 32.0, 1.1
behind it are 17 numbers
```

## Ask all of them at once

![the slopes run down the family tree](images/ask-all-of-them-at-once.svg)

*the slopes run down the family tree*

And now we say a single word to the profit: back! It asks its two parents, and each of them asks its own. Everybody only knows a tiny rule. Whoever was multiplied says: my slope is the value of the other one. Whoever was added simply passes it on. At the end stand the price and the lemons, and they know their answer. One more on the price brings twenty-one. One more lemon costs five. We try it out with a price of two point zero one, and the profit really rises by about zero point two one.

```text
one more on the price: +21.0; one more lemon: -5.2
tried out: a price of 2.01 changes the profit by +0.209
```

## Used twice

![both ways count, so add them](images/used-twice.svg)

*both ways count, so add them*

There is one thing where nearly everybody makes a mistake. The price is used twice: it keeps people away, and it also raises the gain on each cup. So two answers come back to it, minus eleven and plus thirty-two. They must be added, and that makes twenty-one. If the later one simply overwrote the first, the answer would be wrong. And nobody may answer too early. First, everybody waits until all the shares have arrived. Only then do they pass it on.

```text
x times x plus x at 3: slope 7, because 3 and 3 and 1 come back
```

## Walk uphill

![ask, take a small step, and ask again](images/walk-uphill.svg)

*ask, take a small step, and ask again*

With these slopes, the children can improve their stand. A small step in the direction in which the profit rises, then ask again, and take another step. After ten steps, they earn forty-six. After fifty, almost fifty. In the end, the price is four point one, with six lemons in the jug, and more do not fit in. The profit is fifty-three, one half more than at the start. If a network learns, it does the same thing, only downhill, because its mistake should become smaller.

```text
after   0 steps: price 2.00, lemons 3.00, profit 35.2
after  10 steps: price 3.04, lemons 3.07, profit 46.4
after  50 steps: price 3.58, lemons 4.63, profit 49.8
after 300 steps: price 4.10, lemons 6.00, profit 52.9
```

## A network, for free

![only the way forwards was written down](images/a-network-for-free.svg)

*only the way forwards was written down*

Now the reward for all our work. We build a small network out of these numbers, for the light with two switches. It has thirteen weights. We only write down how the answer is calculated forwards. We do not write a single line about walking back. The numbers do that by themselves! After four hundred rounds, the mistake has fallen from almost four to nearly zero. Behind each round, there are one hundred and sixty-six small numbers, and all of them know what they have to do.

```text
after   0 rounds: mistake 3.782, made of 166 numbers
after  50 rounds: mistake 0.118, made of 166 numbers
after 400 rounds: mistake 0.007, made of 166 numbers
answers: -0.96, +0.96, +0.96, -0.97
```

## What to remember

![say how, and the slopes come for free](images/what-to-remember.svg)

*say how, and the slopes come for free*

To sum up. Every number remembers what it was made from. When the result is there, the slopes run back through this memory. Each kind of sum has its own tiny rule, and together they handle any formula, no matter how large it is. If a number is used twice, its shares are added. From now on, you only have to say how something is calculated forwards. The way back comes for free. All large libraries are built around this idea, only with whole tables in place of single numbers.

```text
one more on the price: +21.0; one more lemon: -5.2
tried out: a price of 2.01 changes the profit by +0.209
```

## Everything the demo prints

```text
A lemonade stand
  price 2, 3 lemons in a jug: profit 35

A number with a memory
  the profit was made with '*' from 32.0, 1.1
  behind it are 17 numbers

Ask all of them at once
  one more on the price: +21.0; one more lemon: -5.2
  tried out: a price of 2.01 changes the profit by +0.209

Walk uphill
  after   0 steps: price 2.00, lemons 3.00, profit 35.2
  after  10 steps: price 3.04, lemons 3.07, profit 46.4
  after  50 steps: price 3.58, lemons 4.63, profit 49.8
  after 300 steps: price 4.10, lemons 6.00, profit 52.9

A number that is used twice
  x times x plus x at 3: slope 7, because 3 and 3 and 1 come back

A network learns with it
  after   0 rounds: mistake 3.782, made of 166 numbers
  after  50 rounds: mistake 0.118, made of 166 numbers
  after 400 rounds: mistake 0.007, made of 166 numbers
  answers: -0.96, +0.96, +0.96, -0.97
```

[Back to the project](../README.md)
