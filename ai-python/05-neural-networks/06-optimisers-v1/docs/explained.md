# Optimisers: the story

**Four hikers go down the same valley in the fog. One zigzags, one rolls like a ball, and one is called Adam.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A valley in the fog

![steep across, and almost flat along](images/a-valley-in-the-fog.svg)

*steep across, and almost flat along*

Four hikers stand high up in a long, narrow valley. It is foggy, and they cannot see anything. They only feel with their feet how steep the ground is, and in which direction it goes down. The valley is nasty. Across it is terribly steep, but along the valley, where the hut is, it goes down only a little. A network that learns is in exactly this position. It knows the slope at the place where it stands, and nothing else. How do you get to the bottom quickly?

```text
the start is 65.5 high; it is fifty times steeper across than along
```

## How large is a step?

![each step lands higher than the last one](images/how-large-is-a-step.svg)

*each step lands higher than the last one*

The first hiker always goes where it is steepest. The steeper it is, the larger his step. But how large exactly? If his steps are tiny, he is still far up after two hundred of them. If they are just right, he gets to the bottom. And if they are only a little larger, a disaster happens. He steps across the valley, and lands higher up on the other side. There it is even steeper, so the next step is even larger. After a few steps, he has flown out of the valley. If you ever see a loss that explodes, this is why.

```text
0.001: after 200 steps 27.1425 high
0.035: after 200 steps 0.0000 high
0.041: after 200 steps far up on the other side, it flew out
```

## A rolling ball

![zigzag, or rolling on](images/a-rolling-ball.svg)

*zigzag, or rolling on*

The first hiker zigzags. He always runs across the valley, because it is steepest there, and hardly gets on towards the hut. After one hundred and seventeen steps, he is there. The second one has an idea: he behaves like a rolling ball. The slope does not decide where he goes, it only changes his speed. Across the valley, it goes left, then right, and that cancels out. But along the valley, it is always the same direction, so he gets faster and faster. He needs only seventy-nine steps.

```text
plain steps     after 20 steps   9.740 high, at the bottom after 117 steps
a rolling ball  after 20 steps   6.884 high, at the bottom after 79 steps
own step sizes  after 20 steps   4.063 high, never quite at the bottom
Adam            after 20 steps   6.943 high, at the bottom after 75 steps
```

## Own step sizes

![careful where it is steep, bold where it is flat](images/own-step-sizes.svg)

*careful where it is steep, bold where it is flat*

The third hiker sees it in another way. Why should he take equally large steps in both directions? Across, it is fifty, and along, it is only nine. So he remembers for each direction how steep it usually is there, and divides by that. Where it is steep, he takes careful steps, and where it is flat, bold ones. Adam does the same. His first step goes zero point three along the valley, and just as far across. The plain hiker would have jumped almost two across. A network has millions of directions, and each gets its own step size.

```text
the slope is -9 along and 50 across
plain steps  moves by +0.31 along and -1.75 across
Adam         moves by +0.30 along and -0.30 across
```

## Adam does both

![Adam rolls, and measures his steps](images/adam-does-both.svg)

*Adam rolls, and measures his steps*

The fourth hiker is called Adam, and he has combined both ideas. He rolls like a ball, and he has his own step size for each direction. He is down after seventy-five steps, the quickest of all four. The hiker with only his own step sizes gets close very fast, but then he keeps dancing around the hut, because his steps never become smaller. Adam also forgives you if the step size is not chosen perfectly. That is why most networks today are trained with him.

```text
plain steps     after 20 steps   9.740 high, at the bottom after 117 steps
a rolling ball  after 20 steps   6.884 high, at the bottom after 79 steps
own step sizes  after 20 steps   4.063 high, never quite at the bottom
Adam            after 20 steps   6.943 high, at the bottom after 75 steps
```

## The slope is not exact

![large steps first, small ones at the end](images/the-slope-is-not-exact.svg)

*large steps first, small ones at the end*

In reality, it is even worse. The hikers do not know the exact slope. They only ask a few people for the way, because asking everybody would take too long. So each answer is a little wrong. With large steps, you never arrive like that, you keep stumbling around high above the ground. With small steps, it gets better, but it takes a long time. The best way is a plan: begin with large steps, and make them smaller and smaller. Then you are quick at first, and careful at the end.

```text
large steps all the time: 11.762 high at the end
small steps all the time: 0.270 high at the end
smaller and smaller steps: 0.036 high at the end
```

## What to remember

![three ways to the same hut](images/what-to-remember.svg)

*three ways to the same hut*

To sum up. The slope tells you where it goes down, and the optimiser decides how to walk. If the steps are too small, it takes for ever, and if they are too large, everything explodes. A rolling ball does not zigzag so much. Own step sizes help when some directions are steep and others flat. Adam does both, and is a good first choice. And make the steps smaller and smaller towards the end. If a network does not learn, the step size is the first thing that you should try.

```text
plain steps     after 20 steps   9.740 high, at the bottom after 117 steps
a rolling ball  after 20 steps   6.884 high, at the bottom after 79 steps
own step sizes  after 20 steps   4.063 high, never quite at the bottom
Adam            after 20 steps   6.943 high, at the bottom after 75 steps
```

## Everything the demo prints

```text
A long and narrow valley
  the start is 65.5 high; it is fifty times steeper across than along

The size of a plain step
  0.001: after 200 steps 27.1425 high
  0.035: after 200 steps 0.0000 high
  0.041: after 200 steps far up on the other side, it flew out

Four hikers
  plain steps     after 20 steps   9.740 high, at the bottom after 117 steps
  a rolling ball  after 20 steps   6.884 high, at the bottom after 79 steps
  own step sizes  after 20 steps   4.063 high, never quite at the bottom
  Adam            after 20 steps   6.943 high, at the bottom after 75 steps

The first step
  the slope is -9 along and 50 across
  plain steps  moves by +0.31 along and -1.75 across
  Adam         moves by +0.30 along and -0.30 across

In the fog
  large steps all the time: 11.762 high at the end
  small steps all the time: 0.270 high at the end
  smaller and smaller steps: 0.036 high at the end
```

[Back to the project](../README.md)
