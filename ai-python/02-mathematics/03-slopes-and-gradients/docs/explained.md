# Slopes and Gradients: the story

**A walker in thick fog feels how steep the ground is, and knows from that alone where the valley lies.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Lost in the fog

![a path that falls and rises again](images/lost-in-the-fog.svg)

*a path that falls and rises again*

You are on a walk in the hills, and thick fog comes down. You cannot see anything, not even your own feet. You want to get down to the valley, where the path is lowest. What can you do? You can feel the ground. If it goes down in front of you, you know which way to go. In this project, the path begins at a height of ten metres, falls to one metre, and rises again. The lowest place is three hundred metres from the village. But in the fog, we do not know that. We only know what we feel under our feet.

```text
height at 0, 1, 2, 3, 4, 5: 10, 5, 2, 1, 2, 5
```

## How steep is it?

![the smaller the step, the better the answer](images/how-steep-is-it.svg)

*the smaller the step, the better the answer*

How do we put a number on steep? We take a step forward, and ask: how much did the height change, and how long was the step? Then we divide. We stand one hundred metres from the village, at a height of five. If we go one whole unit forward, the height falls by three. So it is minus three for one step. But the path bends on the way. With a much smaller step, one tenth, it is minus three point nine. With one hundredth, it is almost exactly minus four. The smaller the step, the closer we come to the true value, which is minus four. This number is called the slope, or, at school, the derivative. It is no magic. It is up divided by along, for a tiny step.

```text
from 1, a step of 1.0  changes the height by -3.0000, which is -3.00 for each step along
from 1, a step of 0.1  changes the height by -0.3900, which is -3.90 for each step along
from 1, a step of 0.01 changes the height by -0.0399, which is -3.99 for each step along
the slope at 1 is -4.00
```

## The slope tells the way

![minus, zero and plus](images/the-slope-tells-the-way.svg)

*minus, zero and plus*

Now listen to what the slope says. At one hundred metres it is minus four. Minus means that it goes down when we walk forward. So the valley is ahead of us. At five hundred metres, the slope is plus four. It goes up when we walk forward, so the valley lies behind us. And at three hundred metres the slope is zero. The ground is flat. We have found the lowest place, without seeing anything! The size of the number helps too: a large slope means that it is steep, and that the valley is still some way off.

```text
at 1: slope -4, downhill is ahead
at 3: slope 0, flat: the lowest place
at 5: slope 4, downhill is behind
```

## More than one direction

![the gradient is 4 and 6; we go against it](images/more-than-one-direction.svg)

*the gradient is 4 and 6; we go against it*

A path only goes forward and back. In open country, you can walk in every direction. So we ask twice: how steep is it towards the east, while we do not move to the north? And how steep towards the north, while we do not move to the east? At our place, the answers are four and six. This list of two slopes is called the gradient. Together they point in the direction in which it goes up the most. We want to go down, so we do the opposite of what the gradient says: a little to the west, and a little more to the south. One small step, and we are down from a height of seven to about three. A model with a million numbers does just the same, only in a million directions.

```text
height 7 at 2 east and 1 north
slope towards the east: 4.0, towards the north: 6.0
a small step against the gradient: height 3.04
the same step towards the south alone: height 4.48
```

## One change drives another

![50 times 2: the slopes are multiplied](images/one-change-drives-another.svg)

*50 times 2: the slopes are multiplied*

There is one more idea, and it is the heart of how networks learn. A car uses two cups of fuel for each kilometre. It drives fifty kilometres in an hour. How much fuel does it use in an hour? Two times fifty, so one hundred cups. You simply multiply. When one thing drives another, and that one drives a third, the slopes are multiplied. This is called the chain rule. A neural network is a long chain of such steps, from the input to the mistake at the end. And with this rule, we can say how the very first number influences the very last one.

```text
fuel for each kilometre 2 cups, kilometres for each hour 50
so fuel for each hour: 100 cups
the square of 3 times x, at 2: 12 times 3 is 36, and measured 36
```

## Good and bad ways to measure

![two measurements for each direction](images/good-and-bad-ways-to-measure.svg)

*two measurements for each direction*

What does measuring cost? For each direction we feel the ground twice, one tiny step to each side. For two directions that is four times. For a thousand directions it is two thousand times. A model with a billion numbers would need two billion measurements for one single step. That is hopeless, and a later project shows the way out. Be careful with the size of the step, too. If it is large, the answer is only roughly right. But if it is far too small, the computer rounds it away, sees no change at all, and says that the slope is zero.

```text
    2 directions:     4 times measured
  100 directions:   200 times measured
1,000 directions: 2,000 times measured
a step of 0.1 is off by 0.10, one of 1e-16 finds 0
```

## What to remember

![feel the ground, and you know the way](images/what-to-remember.svg)

*feel the ground, and you know the way*

To sum up. The slope says how fast something changes when you change something else a tiny bit. Up divided by along. Minus means that it goes down ahead, plus means that it goes up, and zero means flat. With many numbers, there is a slope for each one, and the list is called the gradient. It points uphill, so to get lower, you go the other way. And when one change drives another, you multiply. In the next project, we walk all the way down to the valley.

```text
at 1: slope -4, downhill is ahead
at 3: slope 0, flat: the lowest place
at 5: slope 4, downhill is behind
```

## Everything the demo prints

```text
A path in the fog
  height at 0, 1, 2, 3, 4, 5: 10, 5, 2, 1, 2, 5

One step up, one step along
  from 1, a step of 1.0  changes the height by -3.0000, which is -3.00 for each step along
  from 1, a step of 0.1  changes the height by -0.3900, which is -3.90 for each step along
  from 1, a step of 0.01 changes the height by -0.0399, which is -3.99 for each step along
  the slope at 1 is -4.00

The slope tells the way
  at 1: slope -4, downhill is ahead
  at 3: slope 0, flat: the lowest place
  at 5: slope 4, downhill is behind

A landscape has more than one direction
  height 7 at 2 east and 1 north
  slope towards the east: 4.0, towards the north: 6.0
  a small step against the gradient: height 3.04
  the same step towards the south alone: height 4.48

One change drives another
  fuel for each kilometre 2 cups, kilometres for each hour 50
  so fuel for each hour: 100 cups
  the square of 3 times x, at 2: 12 times 3 is 36, and measured 36

What measuring costs
      2 directions:     4 times measured
    100 directions:   200 times measured
  1,000 directions: 2,000 times measured
  a step of 0.1 is off by 0.10, one of 1e-16 finds 0
```

[Back to the project](../README.md)
