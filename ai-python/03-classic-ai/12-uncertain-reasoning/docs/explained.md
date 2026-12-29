# Uncertain Reasoning: the story

**The grass is wet in the morning. Did it rain, or was the sprinkler on? A look at the street helps.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Wet grass in the morning

![the arrows go from the cause to the effect](images/wet-grass-in-the-morning.svg)

*the arrows go from the cause to the effect*

You get up, and the grass in the garden is wet. Did it rain at night? Or was the sprinkler on? You were asleep, so you did not see it. Let us draw what causes what. Rain makes the grass wet, and it makes the street wet. The sprinkler makes the grass wet too, but not the street. And when it rains, the sprinkler almost never runs. These are four things with a few arrows. For each one, we write down how often it happens. It rains in two of ten nights, for example. More is not needed.

```text
rain       happens in 20% of all nights
sprinkler  depends on rain
wet grass  depends on rain and sprinkler
wet street depends on rain
9 numbers describe everything, in place of 15
```

## From the effect back to the cause

![after a look at the grass](images/from-the-effect-back-to-the-cause.svg)

*after a look at the grass*

Before you look outside, rain has a chance of twenty percent. Now you see the wet grass. How likely is rain now? The arrows go from the rain to the grass, but our thoughts go backwards. The computer imagines every possible night: with and without rain, with and without the sprinkler. It throws away all nights in which the grass stays dry. Among the others, it counts. The answer is thirty-eight percent for rain, and sixty-two for the sprinkler. So rain has become likelier, but the sprinkler is still the better guess.

```text
rain before looking outside:    20%
rain, now that the grass is wet: 38%
sprinkler, with wet grass:       62%
```

## A look at the street

![one look, and it is nearly certain](images/a-look-at-the-street.svg)

*one look, and it is nearly certain*

Can you find out more without going to the neighbours? Yes, look at the street! The sprinkler does not reach it. If the street is wet as well, then it was rain, with ninety-two percent. If the street is dry, rain falls to three percent, and it was almost certainly the sprinkler. One single look has decided it. A good doctor works in the same way. Not every test is useful. The best one is the one that would look different for each of the possible causes.

```text
the street is wet too: rain 92%, sprinkler 9%
the street is dry:     rain 3%, sprinkler 97%
```

## Case closed

![one reason is enough](images/case-closed.svg)

*one reason is enough*

Now something very human. The grass is wet, so you suspect rain. Then your sister says: I forgot to turn off the sprinkler last night. What do you think about the rain now? You drop the idea at once. The computer does the same: rain falls from thirty-eight percent to less than one. But wait. The sprinkler does not stop the rain! It is only that the wet grass now has a good reason, and does not need another one. This is called explaining away. Logic with yes and no cannot do that.

```text
wet grass, and we know that the sprinkler was on: rain 0.7%
```

## It works in both directions

![it rained: what else is true?](images/it-works-in-both-directions.svg)

*it rained: what else is true?*

The same drawing answers questions in the other direction. You hear on the radio that it will rain tonight. Should you put the shoes inside? The grass will be wet with ninety percent, and the street with ninety-five. So one small net can look forwards, from the cause to the effect, and backwards, from the effect to the cause. And it is small. For four things there are sixteen possible nights, but we needed only nine numbers. With forty things, that is the difference between a sheet of paper and a mountain.

```text
it rained: the grass is wet with 90%, the street with 95%
```

## Or simply play it

![make up nights, and keep the ones that fit](images/or-simply-play-it.svg)

*make up nights, and keep the ones that fit*

If the calculation gets too large, there is an old friend that helps: play it. Make up fifty thousand nights by throwing dice. Did it rain? Was the sprinkler on? Is the grass wet? Then keep only the nights with wet grass. That leaves about twenty-three thousand. In thirty-nine percent of them it rained. The exact answer was thirty-eight. Close enough! It only gets hard when you have seen something very rare. Then almost no made-up night fits, and you have to play for a very long time.

```text
50,000 made-up nights, 23,348 of them with wet grass: rain in 39%
```

## What to remember

![from what you see to what you cannot see](images/what-to-remember.svg)

*from what you see to what you cannot see*

To sum up. Draw what causes what, and write down how likely each thing is, given its causes. Then you can ask in every direction: what will happen, and what was the reason? What you see changes how likely everything else is. The best question is the one whose answer differs for each cause. And when one cause is found, the others become less likely. With this project, the time of rules written by hand comes to an end. From now on, the computer learns from examples.

```text
rain before looking outside:    20%
rain, now that the grass is wet: 38%
sprinkler, with wet grass:       62%
```

## Everything the demo prints

```text
What causes what
  rain       happens in 20% of all nights
  sprinkler  depends on rain
  wet grass  depends on rain and sprinkler
  wet street depends on rain
  9 numbers describe everything, in place of 15

The grass is wet
  rain before looking outside:    20%
  rain, now that the grass is wet: 38%
  sprinkler, with wet grass:       62%

A look at the street
  the street is wet too: rain 92%, sprinkler 9%
  the street is dry:     rain 3%, sprinkler 97%

One cause explains the other away
  wet grass, and we know that the sprinkler was on: rain 0.7%

From the cause to the effect
  it rained: the grass is wet with 90%, the street with 95%

Trying it out
  50,000 made-up nights, 23,348 of them with wet grass: rain in 39%
```

[Back to the project](../README.md)
