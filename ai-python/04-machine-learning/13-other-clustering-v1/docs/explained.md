# Clustering by Crowds and Family Trees: the story

**Look down on a lake at night. Each chain of lights is a village, and a lonely light is just a farm.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Lights at night

![a bow, a round village, and some farms](images/lights-at-night.svg)

*a bow, a round village, and some farms*

You stand on a mountain at night, and look down on a lake. Below you are one hundred and forty-five lights. You notice at once that there is a long village that follows the shore, like a bow. Inside the bow, there is a second one, round, at the harbour. And a few lonely lights are farms. How did you see that? Not by a middle point. The middle of the long village lies in the water, where nobody lives! So k-means would get into trouble here. You have done something else. Your eye wandered from light to light.

```text
145 lights: a village along the shore, one at the harbour, and some lonely farms
```

## Follow the crowd

![two villages, and five that stay alone](images/follow-the-crowd.svg)

*two villages, and five that stay alone*

That is how we do it now. Take any light, and look around it, as far as you can throw a stone. Are there enough other lights? If there are at least four, counting your own, you are in a village. Then go to each of these neighbours, and do the same there. So you wander from light to light, and all the lights that you reach belong to the same village. When it does not go any further, the village is complete. Then you look for the next light that has not been visited. This finds the bow with ninety lights, and the harbour with fifty.

```text
reach 0.7, a crowd is 4: groups of [90, 50], alone 5
the light at (3.7, 1.6) has 8 lights within its reach, itself included
```

## It is all right to be alone

![nobody told it how many villages there are](images/it-is-all-right-to-be-alone.svg)

*nobody told it how many villages there are*

And the farms? If you stand at a farm and look around, there is nobody. A farm is no crowd, and no crowd is near. So it stays alone, and that is a fine answer. Five lights belong to nobody. This is a great advantage of the method. k-means would have forced each farm into one of the villages, and the farm would have pulled the middle towards it. And we did not have to say how many villages there are, either. Often the lonely ones are even the most interesting: a strange payment, or a broken sensor.

```text
reach 0.7, a crowd is 4: groups of [90, 50], alone 5
the light at (3.7, 1.6) has 8 lights within its reach, itself included
```

## How far do you look?

![the reach decides](images/how-far-do-you-look.svg)

*the reach decides*

But one thing has to be chosen: how far you look around. If you look only one step, you hardly find any neighbours. Then the village breaks into nine pieces, and more than half of all the lights think that they are alone. If you look very far, across the bay, both villages and all the farms become one. In between lies the right reach. A good hint is to measure how far away the fourth nearest neighbour is for most lights. Look a bit further than that.

```text
reach 0.25: 9 groups, 76 alone
reach 0.7 : 2 groups, 5 alone
reach 3.0 : 1 groups, 0 alone
```

## A family tree of cities

![always join the two nearest groups](images/a-family-tree-of-cities.svg)

*always join the two nearest groups*

There is another way that needs no reach at all. We take seven Swiss cities. In the beginning, each is a group of its own. Then we join the two that are nearest: Zurich and Lucerne, forty kilometres. Then the next nearest: Geneva and Lausanne, with fifty-two. Then Bern joins Zurich and Lucerne. So the groups grow, until all of them are together. Lugano comes last, because it lies on the other side of the Alps. In the end, we have a family tree, and it tells us who is closely related to whom.

```text
 40 km: Zurich  with  Lucerne
 52 km: Geneva  with  Lausanne
 66 km: Bern  with  Zurich + Lucerne
 69 km: Basel  with  Bern + Zurich + Lucerne
 79 km: Geneva + Lausanne  with  Basel + Bern + Zurich + Lucerne
126 km: Lugano  with  Geneva + Lausanne + Basel + Bern + Zurich + Lucerne
```

## Cut it where you like

![one tree, many answers](images/cut-it-where-you-like.svg)

*one tree, many answers*

How many groups are there now? You decide, by cutting the tree at some height. If you allow only ways up to fifty kilometres, almost every city stays alone. At seventy, there are three groups: the north, the west at Lake Geneva, and Lugano. At one hundred, only Lugano is still by itself. The tree does not have to be calculated again for that. It holds all the answers at once, from everybody alone to everybody together.

```text
at  50 km: Bern | Basel | Zurich, Lucerne | Geneva | Lausanne | Lugano
at  70 km: Bern, Basel, Zurich, Lucerne | Geneva, Lausanne | Lugano
at 100 km: Bern, Basel, Zurich, Lucerne, Geneva, Lausanne | Lugano
```

## What to remember

![a group is a chain of neighbours](images/what-to-remember.svg)

*a group is a chain of neighbours*

To sum up. Groups do not have to be round. If you follow the crowd from neighbour to neighbour, you find villages of any shape. You do not have to say how many there are, and whoever has no neighbours may stay alone. You only choose how far to look. A family tree joins the two nearest groups again and again, and you cut it at the height that suits you. So first ask what a group means for you. Being near to a middle, or being connected with each other?

```text
reach 0.7, a crowd is 4: groups of [90, 50], alone 5
the light at (3.7, 1.6) has 8 lights within its reach, itself included
```

## Everything the demo prints

```text
Lights at night
  145 lights: a village along the shore, one at the harbour, and some lonely farms

Follow the crowd
  reach 0.7, a crowd is 4: groups of [90, 50], alone 5
  the light at (3.7, 1.6) has 8 lights within its reach, itself included

Too short, too far
  reach 0.25: 9 groups, 76 alone
  reach 0.7 : 2 groups, 5 alone
  reach 3.0 : 1 groups, 0 alone

A family tree of cities
   40 km: Zurich  with  Lucerne
   52 km: Geneva  with  Lausanne
   66 km: Bern  with  Zurich + Lucerne
   69 km: Basel  with  Bern + Zurich + Lucerne
   79 km: Geneva + Lausanne  with  Basel + Bern + Zurich + Lucerne
  126 km: Lugano  with  Geneva + Lausanne + Basel + Bern + Zurich + Lucerne

Cut the tree
  at  50 km: Bern | Basel | Zurich, Lucerne | Geneva | Lausanne | Lugano
  at  70 km: Bern, Basel, Zurich, Lucerne | Geneva, Lausanne | Lugano
  at 100 km: Bern, Basel, Zurich, Lucerne, Geneva, Lausanne | Lugano
```

[Back to the project](../README.md)
