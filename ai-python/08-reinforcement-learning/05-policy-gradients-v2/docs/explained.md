# Policy Gradients with PyTorch: the story

**A boat drifts on a river. It must find the landing stage and stay there, and it must not become too sure too early.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A boat on the river

![only at the stage is there any pay](images/a-boat-on-the-river.svg)

*only at the stage is there any pay*

A boat drifts on a river that is eleven places wide. In the middle, there is a landing stage. The boat should find it and stay there. At every moment it can steer left, steer right, or do nothing. The current pushes it to the right now and then. It gets a point for each moment at the stage. Everywhere else, it gets nothing, not even a hint of whether it is getting warmer. A boat that knows nothing is there for only one point nine of twenty moments, by pure luck.

```text
a boat that knows nothing is at the landing stage for 1.9 of 20 moments
```

## The pay comes late

![the pay shines back on the way there](images/the-pay-comes-late.svg)

*the pay shines back on the way there*

How can it learn, when nothing is paid for most of the time? As with the pole, we count what comes afterwards. The boat steers to the right three times, and gets nothing. Then it is there, and gets two points. If we count backwards, the first step was already worth one point four, for it led there. The closer to the goal, the more it is worth. So the pay for the stage also reaches the steps on the way. You would do the same when somebody tells you: well done, you have found it. You think back on how you came here.

```text
paid       0 0 0 1 1
to come    1.39 1.54 1.71 1.90 1.00
```

## Less and less undecided

![it finds the stage, and makes up its mind](images/less-and-less-undecided.svg)

*it finds the stage, and makes up its mind*

In each round, thirty-two boats set out at the same time. In the first one, they are at the stage for one and a half moments. After ten rounds, it is seven, and after thirty, fourteen of twenty. More is hardly possible, because they start anywhere and first have to get there. There is a second number that is interesting: how undecided is the boat? At first, it is one point one, so all three actions are equally likely. In the end, it is zero. It has made up its mind.

```text
round  1:  1.5 moments at the stage, undecided 1.09
round 10:  7.2 moments at the stage, undecided 0.80
round 30: 14.3 moments at the stage, undecided 0.02
round 60: 14.3 moments at the stage, undecided 0.00
```

## What it has learned

![to the stage from both sides, and then stay](images/what-it-has-learned.svg)

*to the stage from both sides, and then stay*

Its habit is easy to read. To the left of the stage, it steers right, and to the right of it, left. And at the stage itself? It stays. If the current carries it away, it comes back at once. We never told it where the stage is. We did not even tell it that there is one. It simply noticed that good things happen in the middle. At the outer edge, there is a small rest of doubt, two or three percent. It is rarely there, and so it has not had much practice.

```text
place         0    1    2    3    4    5    6    7    8    9   10
left         0%   0%   0%   0%   0%   0% 100% 100% 100% 100%  97%
stay         1%   1%   0%   0%   0% 100%   0%   0%   0%   0%   0%
right       99%  99% 100% 100% 100%   0%   0%   0%   0%   0%   2%
```

## Stay curious for long enough

![a pinch may help, a handful spoils it](images/stay-curious-for-long-enough.svg)

*a pinch may help, a handful spoils it*

A habit has a danger: it reinforces itself. Whatever you do often, you do more and more often, even if there would have been something better. So we can pay a small bonus for being undecided. In our river, a small bonus changes nothing, because the stage is easy to find. With a bonus that is too large, however, the boat never makes up its mind. It drifts around, and gets only four and a half points. So it is like salt in the soup: a pinch can help, and a handful spoils everything.

```text
bonus 0.0 : 14.5 moments at the end
bonus 0.01: 14.5 moments at the end
bonus 1.0 : 4.5 moments at the end
```

## One method, two worlds

![you only say what is good](images/one-method-two-worlds.svg)

*you only say what is good*

Finally, we put the same program onto the cart with the pole. We change nothing but the number of inputs and of actions. In the first round, the pole stands for twenty steps, in the tenth for one hundred and thirty-four, and from the twentieth on, for two hundred. The small habit with four weights needed about twice as long. That is the real beauty of learning by trying. You do not write a solution for the boat, and another one for the pole. You only say what is good, and the rest is found by the program.

```text
round 1: 20, round 10: 134, round 20: 200, round 30: 200
```

## What to remember

![be careful what you wish for](images/what-to-remember.svg)

*be careful what you wish for*

To sum up. With the library, a habit is a network that says how likely each action is. If the pay comes late, let it shine back on the steps that led there. Whatever was better than average becomes more likely. A small bonus for being undecided protects it from settling too early, but too much of it does harm. The same program learns quite different worlds, if you tell it what is good. Be careful what you wish for, though. It will do exactly that, and nothing else.

```text
round  1:  1.5 moments at the stage, undecided 1.09
round 10:  7.2 moments at the stage, undecided 0.80
round 30: 14.3 moments at the stage, undecided 0.02
round 60: 14.3 moments at the stage, undecided 0.00
```

## Everything the demo prints

```text
A boat on the river
  a boat that knows nothing is at the landing stage for 1.9 of 20 moments

The pay comes late
  paid       0 0 0 1 1
  to come    1.39 1.54 1.71 1.90 1.00

It learns
  round  1:  1.5 moments at the stage, undecided 1.09
  round 10:  7.2 moments at the stage, undecided 0.80
  round 30: 14.3 moments at the stage, undecided 0.02
  round 60: 14.3 moments at the stage, undecided 0.00

Its habit
  place         0    1    2    3    4    5    6    7    8    9   10
  left         0%   0%   0%   0%   0%   0% 100% 100% 100% 100%  97%
  stay         1%   1%   0%   0%   0% 100%   0%   0%   0%   0%   0%
  right       99%  99% 100% 100% 100%   0%   0%   0%   0%   0%   2%

Stay curious
  bonus 0.0 : 14.5 moments at the end
  bonus 0.01: 14.5 moments at the end
  bonus 1.0 : 4.5 moments at the end

The pole, once more
  round 1: 20, round 10: 134, round 20: 200, round 30: 200
```

[Back to the project](../README.md)
