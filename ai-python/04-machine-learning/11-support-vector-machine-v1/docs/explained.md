# Support Vector Machine: the story

**Two villages do not like each other. Lay the widest possible street between them.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Two villages

![twenty houses on each side](images/two-villages.svg)

*twenty houses on each side*

There are two villages, one in the west and one in the east. The people there do not like each other very much. So the council has decided to build a street between them. Whoever lives on the left belongs to the western village, and whoever lives on the right to the eastern one. When a new house is built later, a look at the street is enough to say where it belongs. You are the road builder. There are twenty houses on each side, and a gap in between. Where do you lay the street?

```text
20 houses in the west, 20 in the east
```

## Many lines would do

![all three are right, but not equally good](images/many-lines-would-do.svg)

*all three are right, but not equally good*

There is not only one solution. You can draw a steep line, a slanted one, or a rather flat one. All three separate the villages without a single mistake. So are they equally good? Look closer: the flat line passes a house at a distance of only fourteen metres. If somebody builds a new house right beside that one, it may already be on the wrong side. The slanted line keeps thirty-five metres away from every house. A good border does not run close past anybody's door.

```text
a steep   line: all right, nearest house 0.20 away
a slanted line: all right, nearest house 0.35 away
a flat    line: all right, nearest house 0.14 away
```

## The widest street

![as far as possible from both sides](images/the-widest-street.svg)

*as far as possible from both sides*

So we do not look for a line, but for a street, and it should be as wide as possible. Its edges move outwards until they touch the first houses. The computer turns it and moves it, step by step, just like walking downhill. In the end, the street is one hundred and sixteen metres wide. The nearest houses are fifty-eight metres away from the middle, on both sides. That is much better than each of our three lines. If a new house is built a little further out than all the others, it is still on the right side.

```text
width 1.16, so the nearest house is 0.58 away; right for 100% of the houses
```

## Only a few houses decide

![three houses hold the street](images/only-a-few-houses-decide.svg)

*three houses hold the street*

Now comes the surprise. Of the forty houses, only three stand at the edge of the street. We tear down all the others, thirty-seven houses, and calculate again. The street stays exactly where it was! So the houses far behind do not matter at all. The three at the edge hold the street, like posts. In mathematics they are called support vectors, and that is where the name comes from: support vector machine. For new houses, you only need to remember these few.

```text
3 of 40 houses stand at the edge
all other houses are torn down: width 1.16
```

## Somebody builds in the wrong place

![one stubborn house should not decide everything](images/somebody-builds-in-the-wrong-place.svg)

*one stubborn house should not decide everything*

One day, somebody from the western village builds a house right in the gap. What now? If we are very strict, and no house may stand on the street, it has to squeeze through a narrow gap: only thirty-two metres. The whole street is bent to one side because of one stubborn person. If we are a bit more relaxed, two houses may stand on the street, for a price. Then it stays wide, with one hundred and twenty-six metres. How strict should you be? That is a setting, and you find it with exams, as always.

```text
strict 1000: width 0.32, houses on the street 0
strict  100: width 1.26, houses on the street 2
```

## A village inside a ring

![no straight street is possible](images/a-village-inside-a-ring.svg)

*no straight street is possible*

And what if one group lies all around the other? A village in the middle, and farms in a circle around it. Here every straight street fails. The best one is right for only seventy-six percent. So what do we do?

```text
with a straight street: 76% right
after lifting the farms up: 100% right
```

## Lift it up

![the village below, the farms above](images/lift-it-up.svg)

*the village below, the farms above*

We use a trick. Imagine that the map is a cloth. We lift each house up, and the further it is from the middle, the higher it goes. Now the village lies down in the valley, and all the farms are up on a high plateau. And suddenly it is easy. We lay a flat board between them: below is the village, above are the farms. Every single house is on the right side. We have not bent the street. We have looked at the villages from another side.

```text
with a straight street: 76% right
after lifting the farms up: 100% right
```

## What to remember

![wide, relaxed, and held by a few](images/what-to-remember.svg)

*wide, relaxed, and held by a few*

To sum up. Do not take just any line between two groups, take the widest street. Only the few houses at its edge decide where it runs, and all others could be missing. Be a little relaxed, so that one stubborn house does not spoil everything. And if no straight street is possible, add a new number to each point, and lift it up. There, a straight cut is often enough. This idea, that things become simple if you look at them in the right space, will come back in every neural network.

```text
width 1.16, so the nearest house is 0.58 away; right for 100% of the houses
```

## Everything the demo prints

```text
Two villages
  20 houses in the west, 20 in the east

Many lines would do
  a steep   line: all right, nearest house 0.20 away
  a slanted line: all right, nearest house 0.35 away
  a flat    line: all right, nearest house 0.14 away

The widest street
  width 1.16, so the nearest house is 0.58 away; right for 100% of the houses

Only a few houses decide
  3 of 40 houses stand at the edge
  all other houses are torn down: width 1.16

One house too close
  strict 1000: width 0.32, houses on the street 0
  strict  100: width 1.26, houses on the street 2

A village inside a ring
  with a straight street: 76% right
  after lifting the farms up: 100% right
```

[Back to the project](../README.md)
