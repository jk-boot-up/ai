# Value Iteration: the story

**Goal, hole and slippery ground. How much is each square worth? The good news spreads from neighbour to neighbour.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A robot on slippery ground

![the goal and the hole are close together](images/a-robot-on-slippery-ground.svg)

*the goal and the hole are close together*

A robot stands at the bottom left. At the bottom right is its goal, and above it there is a hole. In the middle stands a wall. The robot can go up, down, left and right. But the ground is slippery! In eight of ten steps, it goes where it wants to. In the others, it slides to the side. Each step costs a little energy. The goal brings one point, and the hole costs one. What should the robot do on each square, so that it gets as much as possible in the end?

```text
. . . .
. # # .
. . . O
S . . G
it wants to go right: 80% to (3, 1), 10% to (2, 0), 10% to (3, 0)
```

## What is a square worth?

![a square is as good as its best way out](images/what-is-a-square-worth.svg)

*a square is as good as its best way out*

The robot cannot only look at the next step. A square can look harmless, and still lead to disaster. So each square gets a number that says how good it is to stand here, all things considered. The goal is worth one, and the hole minus one. And the others? A square is worth what the best step from it brings: the worth of the square where you arrive, minus the cost of the step. What lies further in the future counts a little less. And because of the slipping, we take the average.

```text
after 1 round: the start is worth -0.02, the square before the goal 0.74
after 2 rounds: the start is worth -0.04, the square before the goal 0.81
after 4 rounds: the start is worth 0.50, the square before the goal 0.87
after 39 rounds nothing changes any more:
 0.52  0.47  0.41  0.36
 0.59  ####  ####  0.31
 0.65  0.71  0.67 -1.00
 0.72  0.80  0.89  1.00
```

## The good news spreads

![after one round, and after four](images/the-good-news-spreads.svg)

*after one round, and after four*

But the neighbours do not know their worth either! No problem. We begin with zero everywhere, and only the goal and the hole know theirs. Then everybody asks their neighbours, and writes down a new number. After one round, only the square next to the goal has heard something: zero point seven four. After four rounds, the news has reached the start: zero point five. That is how a rumour spreads. After thirty-nine rounds, nothing changes any more. Now every square knows what it is worth.

```text
after 1 round: the start is worth -0.02, the square before the goal 0.74
after 2 rounds: the start is worth -0.04, the square before the goal 0.81
after 4 rounds: the start is worth 0.50, the square before the goal 0.87
after 39 rounds nothing changes any more:
 0.52  0.47  0.41  0.36
 0.59  ####  ####  0.31
 0.65  0.71  0.67 -1.00
 0.72  0.80  0.89  1.00
```

## Now it is easy

![beside the hole, it goes the other way](images/now-it-is-easy.svg)

*beside the hole, it goes the other way*

If you know these numbers, the plan is easy. On each square, take the step that promises the most. At the bottom, it always goes right, towards the goal. At the top, it goes left, all the way round the wall, and not past the hole. Look at the square just above the goal's neighbour. The hole is beside it. You would think that it should go down at once. But the robot goes left! If it went down, it could slip to the right, straight into the hole. It takes a detour, because it knows that it is not perfect.

```text
v < < <
v # # ^
v v < O
> > > G
```

## Dry or slippery?

![care comes out of the numbers](images/dry-or-slippery.svg)

*care comes out of the numbers*

If the ground is completely dry, it does something else. Beside the hole, it now goes straight down, because nothing can happen. As soon as it can slip, it goes left. Nobody told it to be careful. The care comes out of the numbers by itself, because it counts in what may go wrong. In all our tests, it arrived in one hundred percent of a thousand walks, even if it slips in six of ten steps. With its plan, there is not a single place from which it could fall into the hole.

```text
slides in   0% of the steps: before the goal it goes right, beside the hole down ; 100.0% arrive
slides in  20% of the steps: before the goal it goes right, beside the hole left ; 100.0% arrive
slides in  60% of the steps: before the goal it goes right, beside the hole left ; 100.0% arrive
```

## The other way round

![judge the plan, improve it, and again](images/the-other-way-round.svg)

*judge the plan, improve it, and again*

There is another way that is just as good. Begin with any plan, even a foolish one: always go up. Work out how much each square is worth with this plan. Then ask at each square: is there a better step? If so, change the plan. And again, until nothing gets better. After seven rounds, the very same plan came out. This to and fro, how good is my plan, and how do I make it better, runs through this whole chapter. Even the largest programs that play games do nothing else.

```text
improving a plan takes only 7 rounds; the same plan: True
```

## What to remember

![the worth of every square](images/what-to-remember.svg)

*the worth of every square*

To sum up. If one step leads to the next, you need to know what a place is worth, and not only what it brings right now. A place is worth as much as the best way out of it. These numbers spread from the goal to all the others, from neighbour to neighbour. Then the best plan is simple: always take the most promising step. That only works if you know all the rules, though. What does somebody do who has no map, and does not know what will happen? They have to try it out.

```text
v < < <
v # # ^
v v < O
> > > G
```

## Everything the demo prints

```text
The world of the robot
  . . . .
  . # # .
  . . . O
  S . . G
  it wants to go right: 80% to (3, 1), 10% to (2, 0), 10% to (3, 0)

The good news spreads
  after 1 round: the start is worth -0.02, the square before the goal 0.74
  after 2 rounds: the start is worth -0.04, the square before the goal 0.81
  after 4 rounds: the start is worth 0.50, the square before the goal 0.87
  after 39 rounds nothing changes any more:
   0.52  0.47  0.41  0.36
   0.59  ####  ####  0.31
   0.65  0.71  0.67 -1.00
   0.72  0.80  0.89  1.00

Follow the best neighbour
  v < < <
  v # # ^
  v v < O
  > > > G

A thousand walks
  reaches the goal in 100.0% of the walks, after 4.6 steps

How slippery is it
  slides in   0% of the steps: before the goal it goes right, beside the hole down ; 100.0% arrive
  slides in  20% of the steps: before the goal it goes right, beside the hole left ; 100.0% arrive
  slides in  60% of the steps: before the goal it goes right, beside the hole left ; 100.0% arrive

The other way round
  improving a plan takes only 7 rounds; the same plan: True
```

[Back to the project](../README.md)
