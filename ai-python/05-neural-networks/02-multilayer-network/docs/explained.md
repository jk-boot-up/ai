# Multilayer Network: the story

**One neuron cannot understand a light with two switches. Three neurons in two layers can.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A light with two switches

![exactly one must be up](images/a-light-with-two-switches.svg)

*exactly one must be up*

On a staircase, there is a light with two switches, one at the bottom and one at the top. If both point down, it is dark. If you push one up, the light goes on. If you push the other one up as well, it goes off again. So the light is on when exactly one of them is up. Every child understands that after two minutes. But a single neuron cannot learn it, no matter how long you train it. It can only draw one straight line. What if we take several neurons?

```text
down down  light off
down up    light on
up   down  light on
up   up    light off
```

## Three neurons are enough

![one hard question becomes three easy ones](images/three-neurons-are-enough.svg)

*one hard question becomes three easy ones*

We take three. The first one asks: is at least one switch up? That is easy, a line can do that. The other one asks: are both up? That is easy, too. These two do not talk to the lamp. They pass their answers on to a third neuron. And it says: light on if the first one says yes, but the other one says no. So we have cut a hard question into three easy ones. That is the whole secret of networks. Each neuron does something simple, and builds on what others have already found out.

```text
[0, 0]: at least one 0, both 0: light off
[0, 1]: at least one 1, both 0: light on
[1, 0]: at least one 1, both 0: light on
[1, 1]: at least one 1, both 1: light off
9 numbers in all
```

## The world seen anew

![now a straight line is enough](images/the-world-seen-anew.svg)

*now a straight line is enough*

You can look at it in another way. The two neurons in the middle give the switches a new description. Before, there were four positions of the switches. After the first layer, only three points are left, because the two cases with a single switch up have fallen onto the same spot. And now a straight line can separate them! The middle layer has not solved the puzzle. It has described it in such a way that it becomes easy. Neural networks do exactly that, layer by layer.

```text
four positions of the switches become 3 points: (0, 0), (1, 0), (1, 1)
```

## The little bend

![below zero becomes zero](images/the-little-bend.svg)

*below zero becomes zero*

There is a small detail that everything depends on. After adding up, each neuron bends its result. The most popular bend is very simple: whatever is below zero becomes zero, and everything else stays. Why is that needed? Without the bend, each layer is only stretching and turning. And two turns, one after the other, are again just one turn. You could stack a hundred layers, and it would still be only a straight line. Only the bend makes the layers worth their while.

```text
without  a bend: from 0 to 1 it changes by -37.3, from 1 to 2 by -37.3
with     a bend: from 0 to 1 it changes by -4.4, from 1 to 2 by 1.8
```

## It can follow any curve

![more neurons make finer steps](images/it-can-follow-any-curve.svg)

*more neurons make finer steps*

How much can such a network do? Take the tide at the sea, which rises and falls in the course of a day. Two neurons with a bend together make one step of a staircase. With eight neurons, we get a rough staircase that roughly follows the tide. With thirty-two, you can already recognise the curve. With one hundred and twenty-eight, you hardly see a difference. So with enough neurons, a network can follow any smooth curve that exists. That has been proved. Unfortunately, the proof does not say how to find the weights.

```text
  8 neurons: wrong by 0.107 on average
 32 neurons: wrong by 0.036 on average
128 neurons: wrong by 0.009 on average
```

## All at the same time

![two multiplications for a thousand pictures](images/all-at-the-same-time.svg)

*two multiplications for a thousand pictures*

Is all this adding not terribly slow? No, for a very practical reason. A layer is nothing but a multiplication of two tables, and computers are fantastically good at that. A thousand small pictures go through a network with almost ten thousand weights in only two multiplications. Graphics chips can do thousands of such steps at the same time. They were built for video games, and turned out to be perfect for neurons. Without this lucky chance, today's networks would hardly exist.

```text
1,000 pictures with 64 points go through 9,610 numbers in two multiplications; the answer has the shape (1000, 10)
```

## What to remember

![simple parts that build on each other](images/what-to-remember.svg)

*simple parts that build on each other*

To sum up. A single neuron only draws a straight line. If neurons in a middle layer pass on their answers, others can build on them, and hard questions become easy ones. After each layer, there must be a bend, or all layers together are just one line. With enough neurons, a network can follow any curve. Today, we have set all the weights by hand. With millions of weights, nobody can do that. So how does a network find them by itself? That is the most important question of all.

```text
[0, 0]: at least one 0, both 0: light off
[0, 1]: at least one 1, both 0: light on
[1, 0]: at least one 1, both 0: light on
[1, 1]: at least one 1, both 1: light off
9 numbers in all
```

## Everything the demo prints

```text
A light with two switches
  down down  light off
  down up    light on
  up   down  light on
  up   up    light off

Three neurons
  [0, 0]: at least one 0, both 0: light off
  [0, 1]: at least one 1, both 0: light on
  [1, 0]: at least one 1, both 0: light on
  [1, 1]: at least one 1, both 1: light off
  9 numbers in all

A new view
  four positions of the switches become 3 points: (0, 0), (1, 0), (1, 1)

Without a bend
  without  a bend: from 0 to 1 it changes by -37.3, from 1 to 2 by -37.3
  with     a bend: from 0 to 1 it changes by -4.4, from 1 to 2 by 1.8

Imitate any curve
    8 neurons: wrong by 0.107 on average
   32 neurons: wrong by 0.036 on average
  128 neurons: wrong by 0.009 on average

A thousand at once
  1,000 pictures with 64 points go through 9,610 numbers in two multiplications; the answer has the shape (1000, 10)
```

[Back to the project](../README.md)
