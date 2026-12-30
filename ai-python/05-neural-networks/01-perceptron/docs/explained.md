# Perceptron: the story

**One neuron says yes or no. It learns only when it is wrong, and there is a puzzle that it can never solve.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Shall we go for a walk?

![five of the eight days](images/shall-we-go-for-a-walk.svg)

*five of the eight days*

You want to know whether to go for a walk today. Three things matter to you. Is the sun shining? Does a friend come along? And are you tired? Over eight days, you wrote down what you did. With sun and a friend, you always went, even when you were tired. Without either of them, you stayed at home. You never thought about a rule. But there is one behind it, and a tiny machine is going to find it. This machine is a single artificial neuron, the smallest part of every modern network.

```text
sunny, a friend comes along        walk
sunny                              walk
a friend comes along               walk
nothing of it                      home
sunny, a friend comes along, tired walk
sunny, tired                       home
a friend comes along, tired        home
tired                              home
```

## A neuron weighs

![two, plus one, minus two: above zero, so walk](images/a-neuron-weighs.svg)

*two, plus one, minus two: above zero, so walk*

What does a neuron do? It gives each question a weight. Sun gets plus two, because it is important to you. A friend gets plus one. Being tired gets minus two, because it speaks against it. Now a day comes with all three. Two plus one, minus two, makes plus one. That is above zero, so the answer is yes: go for a walk. If the sum is zero or less, you stay at home. There is nothing more to it. Weigh, add, and decide. The whole knowledge of the neuron lies in its weights.

```text
sunny, a friend comes along, tired: +2 +1 -2 and the bias +0 make +1: walk
```

## Learning from a mistake

![only what was there gets changed](images/learning-from-a-mistake.svg)

*only what was there gets changed*

But where do the weights come from? In the beginning, all of them are zero, and the neuron always says no. The first day is sunny, and a friend comes along. The neuron says: stay at home. Wrong! You went for a walk. So we push the weights a little in the right direction. Everything that was there on this day gets one more: the sun, the friend, and also the general mood, which is called the bias. Being tired was not part of it, so it stays as it is. If the answer is right, we change nothing at all.

```text
sunny, and a friend comes along: it said home, but the truth is walk; now weights +1, +1, +0, bias +1
```

## Round by round

![after four rounds, everything is right](images/round-by-round.svg)

*after four rounds, everything is right*

Now we show it the eight days, one after another. In the first round, it makes three mistakes. We begin again from the front. In the next round, there are two, then one, and then none. The neuron has understood you! It has learned: sun plus two, friend plus one, tired minus two. Nobody told it that. For such a neuron, there is a wonderful promise, and it is proved. If a solution exists at all, then it will surely find one.

```text
round 1: 3 mistakes
round 2: 2 mistakes
round 3: 1 mistake
round 4: 0 mistakes
weights +2, +1, -2, bias +0
```

## What it can learn

![a neuron draws one straight line](images/what-it-can-learn.svg)

*a neuron draws one straight line*

If there are only two questions, you can draw what a neuron does. Each day is a point, and the neuron draws a straight line. On one side it says yes, and on the other no. Take the rule that one of both is enough. The line separates one corner from the other three. That works. Or the rule that both are needed. Then the line runs in front of the last corner. That works, too. Learning means nothing more than turning and moving this line until it is in the right place.

```text
one of both is enough  learned after 4 rounds
both are needed        learned after 6 rounds
one, but not both      never learned: still 4 mistakes after 100 rounds
```

## The puzzle

![no straight line can separate them](images/the-puzzle.svg)

*no straight line can separate them*

And now a rule that sounds harmless. One of both, but not both. You know it from a light with two switches: every switch turns it on or off. The neuron learns and learns. After a hundred rounds, it still makes four mistakes, and it will never stop. Take a pencil and try it. The two green corners lie across from each other, and so do the two red ones. No straight line in the world can separate them! When this became known in the nineteen sixties, many people lost faith in such machines.

```text
one of both is enough  learned after 4 rounds
both are needed        learned after 6 rounds
one, but not both      never learned: still 4 mistakes after 100 rounds
```

## What to remember

![weigh, add up, decide](images/what-to-remember.svg)

*weigh, add up, decide*

To sum up. A neuron weighs its inputs, adds them up, and says yes if the sum is above zero. It learns only from mistakes: whatever was there is pushed a little towards the truth. If a straight line can divide yes from no, it will surely find one. If not, it goes round in circles for ever. One neuron alone is not very clever. But what if several of them work together? Then the puzzle with the two switches suddenly becomes easy.

```text
sunny, a friend comes along, tired: +2 +1 -2 and the bias +0 make +1: walk
```

## Everything the demo prints

```text
Eight days
  sunny, a friend comes along        walk
  sunny                              walk
  a friend comes along               walk
  nothing of it                      home
  sunny, a friend comes along, tired walk
  sunny, tired                       home
  a friend comes along, tired        home
  tired                              home

A neuron that knows nothing
  weights +0, +0, +0, bias +0: right on 4 of 8 days

The first mistake
  sunny, and a friend comes along: it said home, but the truth is walk; now weights +1, +1, +0, bias +1

Round by round
  round 1: 3 mistakes
  round 2: 2 mistakes
  round 3: 1 mistake
  round 4: 0 mistakes
  weights +2, +1, -2, bias +0

A decision
  sunny, a friend comes along, tired: +2 +1 -2 and the bias +0 make +1: walk

The puzzle
  one of both is enough  learned after 4 rounds
  both are needed        learned after 6 rounds
  one, but not both      never learned: still 4 mistakes after 100 rounds
```

[Back to the project](../README.md)
