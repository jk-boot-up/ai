# Deep Q-Network: the story

**Balance a pole on a cart. No situation ever comes twice, so a network takes the place of the table.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Balance a broomstick

![left or right, fifty times a second](images/balance-a-broomstick.svg)

*left or right, fifty times a second*

Have you ever balanced a broomstick on your hand? You do not think about it. If it leans to the right, your hand goes to the right. Now a cart should learn that. On it stands a pole, and it can only be pushed to the left or to the right. Fifty times every second it has to decide. If you push at random, the pole falls after twenty steps. If you always push against the side it leans to, it stands for forty-one. The goal is two hundred. It only gets one point for every step in which it is still standing.

```text
pushed at random, it stands for 20 steps
always against the side it leans to, 41 steps; at most 200 are possible
```

## No situation comes twice

![what is similar gets a similar answer](images/no-situation-comes-twice.svg)

*what is similar gets a similar answer*

The taxi had five hundred situations. How many are there here? The place of the cart, its speed, the angle of the pole, and how fast it is falling. All of them are exact numbers. There are infinitely many situations, and none ever comes back in just the same way. A table is no use. But if the pole leans a little more to the right than before, the right thing to do is nearly the same! A network can do exactly that: it carries over what it knows to similar situations. Four numbers go in. Out comes how good each push is.

```text
the state [-0.041, -0.026, 0.03, 0.008] has never been there exactly like this
4,610 weights answer for all states
```

## A memory to practise from

![practise with old and new experiences](images/a-memory-to-practise-from.svg)

*practise with old and new experiences*

Simply putting in a network does not work, though. Two things go wrong. The first: the network learns from what is happening right now. One hundred similar moments come in a row, and it forgets everything it knew before. So we give it a memory. Every experience goes in there: the situation, the push, and what happened. When practising, it draws a colourful handful from it, old and new, good and bad. It is like looking at an old photo album, to keep the memories alive.

```text
no memory     9, 9, 9
no calm copy  9, 9, 9
```

## A calm copy

![without the tricks, it falls apart](images/a-calm-copy.svg)

*without the tricks, it falls apart*

The other problem is even trickier. The network should learn: one point, plus the best hope afterwards. But this hope comes from the network itself! So it is chasing its own tail. If it changes its mind, its goal changes at the same time. That builds up, and everything falls apart. The solution is a calm copy of the network, which only follows slowly. It provides the goals. Without the memory or without the calm copy, our pole falls after nine steps, and it stays that way even after a long practice.

```text
no memory     9, 9, 9
no calm copy  9, 9, 9
```

## It practises

![for a long time nothing, and then a jump](images/it-practises.svg)

*for a long time nothing, and then a jump*

Now with both tricks. Sixteen poles practise at the same time. After four thousand pushes, it still looks hopeless: nine steps, even worse than by chance. It has only just begun to have an opinion, and it is the wrong one. After eight thousand pushes, suddenly, two hundred! That is less than three minutes of real time. This jump is typical. For a long time nothing seems to happen, and then everything clicks at once. Whoever gave up at the first mark would have missed it.

```text
after  4,000 pushes: 9 steps
after  8,000 pushes: 200 steps
after 12,000 pushes: 200 steps
after 16,000 pushes: 200 steps
after 20,000 pushes: 200 steps
after 24,000 pushes: 200 steps
```

## What does it think?

![the cart has to get under the pole](images/what-does-it-think.svg)

*the cart has to get under the pole*

We ask it what it expects. If the pole stands upright, both pushes are worth fourteen. If it leans to the right, it is a little less, and pushing right is slightly better. If it is falling fast to the right, only three or five are left. It knows: this will hardly go well any more. But right is still the better push, because the cart has to get under the pole. It is just what your hand would do. We did not teach it any physics. It let the pole fall many hundreds of times, and drew its own conclusions.

```text
upright             push left 14, push right 14
leans to the right  push left 12, push right 13
falling fast        push left 3, push right 5
```

## What to remember

![a network, a memory, and a calm copy](images/what-to-remember.svg)

*a network, a memory, and a calm copy*

To sum up. If no situation ever comes twice, a network takes the place of the table. It guesses how good each action is, and carries this over to similar situations. So that it does not fall apart, it needs two tricks. It practises with a colourful handful from its memory. And a calm copy of itself provides the goals. With exactly this method, a computer learned forty-nine old video games, only from the moving picture and the points. In many of them, it was better than a human.

```text
the state [-0.041, -0.026, 0.03, 0.008] has never been there exactly like this
4,610 weights answer for all states
```

## Everything the demo prints

```text
A pole on a cart
  pushed at random, it stands for 20 steps
  always against the side it leans to, 41 steps; at most 200 are possible

A network in place of a table
  the state [-0.041, -0.026, 0.03, 0.008] has never been there exactly like this
  4,610 weights answer for all states

It practises
  after  4,000 pushes: 9 steps
  after  8,000 pushes: 200 steps
  after 12,000 pushes: 200 steps
  after 16,000 pushes: 200 steps
  after 20,000 pushes: 200 steps
  after 24,000 pushes: 200 steps

Without the two tricks
  no memory     9, 9, 9
  no calm copy  9, 9, 9

What does it think
  upright             push left 14, push right 14
  leans to the right  push left 12, push right 13
  falling fast        push left 3, push right 5
```

[Back to the project](../README.md)
