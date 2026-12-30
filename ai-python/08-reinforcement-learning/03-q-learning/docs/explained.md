# Q-Learning: the story

**A taxi driver without a map. After a thousand rides, they know the town, although nobody ever explained it.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The first day at work

![no map, and nobody explains anything](images/the-first-day-at-work.svg)

*no map, and nobody explains anything*

A taxi driver has their first day at work, in a town of five times five squares. They have no map. They do not know where the walls are. They do not even know that you first have to pick up a guest and then set them down. There are six things they can do: drive in four directions, pick up, and set down. Every step costs one. A mistake with the guest costs ten. Arriving brings twenty. And nobody says a word about how to do it. Could you learn like that?

```text
500 situations and 6 actions: a table with 3,000 numbers, all of them zero
the taxi is at row 2, column 2; the guest waits at place 3 and wants to go to place 2
```

## A table for everything

![three thousand zeros](images/a-table-for-everything.svg)

*three thousand zeros*

The driver takes a large table. For each situation, there is a row: where am I, where is the guest, and where do they want to go? That makes five hundred. In each row, there are six numbers, one for each action: how good is that here? At the beginning, all three thousand numbers are zero. If they were right, driving would be child's play: find your row, and do what has the largest number. So the whole question is only how the right numbers get into the table.

```text
500 situations and 6 actions: a table with 3,000 numbers, all of them zero
the taxi is at row 2, column 2; the guest waits at place 3 and wants to go to place 2
```

## A little surprise

![move the number towards the surprise](images/a-little-surprise.svg)

*move the number towards the surprise*

The driver tries something: set down a guest. But there is nobody in the taxi! That costs ten. They had expected zero, so the surprise is minus ten. They move the number half of the way: from zero to minus five. That was one lesson. After every step, it goes like this. What did I get, and what is the best that I can hope for from where I am now? Compare it with what I believed before. The difference is the surprise. Move your number a little in this direction.

```text
sets down a guest who is not there: -10; surprise -10, so the number becomes -5
```

## Day after day

![first it gets worse, then very good](images/day-after-day.svg)

*first it gets worse, then very good*

At first, things go terribly wrong. After a hundred rides, the taxi is even worse than at the start, because it now tries many things that cost ten. After five hundred, it earns minus twenty-eight on average. After a thousand, it is just above zero. After three thousand, it is seven point six, and a ride takes thirteen steps. Then it drives like an old hand. The knowledge has crept backwards: first it knew the last step before the goal, then the one before that, and so on, until the start of the ride.

```text
after     0 rides: earns  -200.0, 200.0 steps for each ride
after   100 rides: earns  -305.7, 198.1 steps for each ride
after   500 rides: earns   -28.5,  40.5 steps for each ride
after 1,000 rides: earns     3.5,  17.1 steps for each ride
after 3,000 rides: earns     7.6,  13.4 steps for each ride
```

## A ride with the driver

![it knows what to do, but not why](images/a-ride-with-the-driver.svg)

*it knows what to do, but not why*

We get in. South, pick up the guest, north, west, north, west, west, north, west, north, set down. No detour, no mistake. It drives neatly around all the walls. Yet it has never seen a map, and it could not draw you one. It cannot explain anything either. It just knows, on every square, what to do now. You may know this from your own way to work. Your feet find it by themselves, but it is hard to describe it to a stranger.

```text
south, pick up, north, west, north, west, west, north, west, north, set down
```

## How curious should it be?

![trying a lot is expensive, but you learn more](images/how-curious-should-it-be.svg)

*trying a lot is expensive, but you learn more*

And how much should it try things out? We give each of them only six hundred rides. Somebody without any curiosity is still at minus twenty in the exam. With a little curiosity, it is minus seventeen. And if they do something random in eight of ten steps, they lose terribly while learning, almost three hundred and fifty for each ride. But in the exam, they are the best, because they have seen every corner. So it depends. If learning costs nothing, try a lot. If real guests are sitting in the taxi, be careful.

```text
  0% at random: earned   -47.9 for each ride while learning,   -19.8 in the exam
 10% at random: earned   -61.8 for each ride while learning,   -17.1 in the exam
 80% at random: earned  -348.7 for each ride while learning,     2.1 in the exam
```

## What to remember

![try, be surprised, correct](images/what-to-remember.svg)

*try, be surprised, correct*

To sum up. If you do not know the rules, you can still learn. Keep a number for each action in each situation. After every step, compare: what happened, and what did I expect? Move the number a little towards the surprise. In this way, the knowledge creeps from the goal back to the start. You need curiosity, or you only know the first way. This works wonderfully as long as the table is small enough. But what if no situation ever comes twice? Then we need a network in place of the table.

```text
sets down a guest who is not there: -10; surprise -10, so the number becomes -5
```

## Everything the demo prints

```text
A taxi without a map
  500 situations and 6 actions: a table with 3,000 numbers, all of them zero
  the taxi is at row 2, column 2; the guest waits at place 3 and wants to go to place 2

One lesson
  sets down a guest who is not there: -10; surprise -10, so the number becomes -5

Day after day
  after     0 rides: earns  -200.0, 200.0 steps for each ride
  after   100 rides: earns  -305.7, 198.1 steps for each ride
  after   500 rides: earns   -28.5,  40.5 steps for each ride
  after 1,000 rides: earns     3.5,  17.1 steps for each ride
  after 3,000 rides: earns     7.6,  13.4 steps for each ride

A ride, step by step
  south, pick up, north, west, north, west, west, north, west, north, set down

How curious should it be
    0% at random: earned   -47.9 for each ride while learning,   -19.8 in the exam
   10% at random: earned   -61.8 for each ride while learning,   -17.1 in the exam
   80% at random: earned  -348.7 for each ride while learning,     2.1 in the exam
```

[Back to the project](../README.md)
