# A-Star Search: the story

**The shortest drive between two towns. A good guess of the rest of the way saves most of the search.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## From Ash to Elm

![ten towns, and roads of different lengths](images/from-ash-to-elm.svg)

*ten towns, and roads of different lengths*

You sit in a car in the small town of Ash, and you want to drive to Elm. Elm lies in the east. There are ten towns on the map, and from Ash there are four roads: to Birch, to Fir, to Hazel and to Juniper. The roads have different lengths. So the way with the fewest towns is not always the shortest one. We need a search that counts kilometres, not steps. How does a navigation system do that?

```text
the map has 10 towns; from Ash there are roads to Birch, Fir, Hazel, Juniper
```

## The nearest town first

![the right way, but every town was looked at](images/the-nearest-town-first.svg)

*the right way, but every town was looked at*

The first idea is this. Always go on from the town that is nearest to the start. The nearest one is Hazel, with seventeen kilometres, then Birch and Juniper with nineteen, then Fir with twenty. This is the method of Dijkstra, and it is honest: when it reaches Elm, the way is certainly the shortest, fifty-nine kilometres. But listen to what it does on the way. Hazel lies in the west. Juniper lies in the west too. Elm lies in the east! It looks at all ten towns, also at those that lie in the wrong direction. A person would never do that.

```text
the way: Ash - Birch - Cedar - Elm, 59 km
looked at 10 towns: Ash, Hazel, Birch, Juniper, Fir, Ivy, Kelp, Cedar, Gorse, Elm
```

## How far is it still?

![driven so far, plus the crow&#x27;s flight](images/how-far-is-it-still.svg)

*driven so far, plus the crow's flight*

What does a person do? A person has a feeling for the direction. So we add a guess: how far is it from here to Elm, as the crow flies? For each town, we add two numbers: the kilometres that we have driven, and the guess of the rest. For Birch, that is nineteen plus thirty-five, so fifty-four. For Hazel, it is seventeen plus sixty-two, so seventy-nine. Hazel is a little nearer to the start, but it lies on the wrong side. Now we always go on from the town with the smallest sum. That is Birch.

```text
Birch    driven 19, as the crow flies 35, together 54
Fir      driven 20, as the crow flies 41, together 61
Hazel    driven 17, as the crow flies 62, together 79
Juniper  driven 19, as the crow flies 69, together 88
```

## Straight towards the goal

![only four towns were looked at](images/straight-towards-the-goal.svg)

*only four towns were looked at*

With the guess, the search runs towards the goal as if something pulled it there. From Ash to Birch, from Birch to Cedar, from Cedar to Elm. It finds the same way, with the same fifty-nine kilometres. But it looked at only four towns, not ten. The towns in the west were never touched. This search is called A star. It is just the nearest town first, with one small addition: the guess of the rest.

```text
the way: Ash - Birch - Cedar - Elm, 59 km
looked at 4 towns: Ash, Birch, Cedar, Elm
```

## When the guess lies

![a guess that was too high: 71 km](images/when-the-guess-lies.svg)

*a guess that was too high: 71 km*

Can we guess whatever we like? No. Let somebody spread a rumour: near Birch there are terrible road works, it takes ninety kilometres from there. That is not true, but our search believes it. It avoids Birch, drives through Fir and Gorse, and arrives after seventy-one kilometres. That is twelve more than needed. So there is one rule: the guess must never be too high. If it is too low, we only search a little more. The crow's flight is safe, because no road is shorter than a straight line.

```text
somebody claims that there are road works near Birch: Ash - Fir - Gorse - Elm, 71 km
```

## On a large map

![crossings that were looked at](images/on-a-large-map.svg)

*crossings that were looked at*

With ten towns, it hardly matters. So take a town with three thousand six hundred crossings, with streets like a chessboard, and a goal twenty-five blocks away. Without a guess, the search spreads in all directions, and looks at almost thirteen hundred crossings. With the guess, it looks at twenty-six: just the ones on the way. This is why your telephone finds a way through a whole country in a moment. And figures in computer games walk around walls in the same way.

```text
3,600 crossings, 25 blocks to go: looked at 1,293 without a guess, 26 with a guess
```

## What to remember

![a little knowledge saves a lot of searching](images/what-to-remember.svg)

*a little knowledge saves a lot of searching*

To sum up. When steps have different lengths, go on from the town with the shortest drive so far, not from the oldest one. That finds the shortest way, but it searches in all directions. Add a guess of how far it still is, and the search is pulled towards the goal. The guess must never be too high, or you may miss the best way. The better the guess, the less you have to search. A little knowledge about the problem saves a lot of work, and that is true for all of AI.

```text
Birch    driven 19, as the crow flies 35, together 54
Fir      driven 20, as the crow flies 41, together 61
Hazel    driven 17, as the crow flies 62, together 79
Juniper  driven 19, as the crow flies 69, together 88
```

## Everything the demo prints

```text
From Ash to Elm
  the map has 10 towns; from Ash there are roads to Birch, Fir, Hazel, Juniper

The nearest town first
  the way: Ash - Birch - Cedar - Elm, 59 km
  looked at 10 towns: Ash, Hazel, Birch, Juniper, Fir, Ivy, Kelp, Cedar, Gorse, Elm

A guess of the rest
  Birch    driven 19, as the crow flies 35, together 54
  Fir      driven 20, as the crow flies 41, together 61
  Hazel    driven 17, as the crow flies 62, together 79
  Juniper  driven 19, as the crow flies 69, together 88

Towards the goal
  the way: Ash - Birch - Cedar - Elm, 59 km
  looked at 4 towns: Ash, Birch, Cedar, Elm

A guess that is too high
  somebody claims that there are road works near Birch: Ash - Fir - Gorse - Elm, 71 km

A large map
  3,600 crossings, 25 blocks to go: looked at 1,293 without a guess, 26 with a guess
```

[Back to the project](../README.md)
