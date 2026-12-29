# Support Vector Machine with scikit-learn: the story

**The river is bent, and so must be the street. Nearness to a few important houses does the trick.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The river is bent

![a bent street between two bent villages](images/the-river-is-bent.svg)

*a bent street between two bent villages*

The road builder has a new job. This time, the two villages lie along a bent river, and they reach into each other, like two hands that want to shake. A straight street is right for ninety percent of the new houses. That sounds good, but every tenth family would be registered in the wrong village. A bent street gets ninety-seven percent. In the last story, we lifted the houses up to make a straight cut possible. But which height should we take here? Nobody knows.

```text
a straight street  90% right for new houses
a bent street      97% right for new houses
```

## Ask only how near

![nearness fades like the light of a lamp](images/ask-only-how-near.svg)

*nearness fades like the light of a lamp*

Here is the brilliant idea. We do not calculate any height at all. We only ask: how near is one house to another? The same place gets a one. Half a kilometre away, it is still zero point seven eight. One kilometre away, zero point three seven. And two kilometres away, almost nothing. So nearness fades, like the light of a lamp. A setting called gamma says how quickly. With a small gamma, the lamp shines across the whole country. With a large one, it only lights up its own front garden.

```text
0 apart: nearness 1.00, 1.00, 1.00
0.5 apart: nearness 0.98, 0.78, 0.08
1 apart: nearness 0.90, 0.37, 0.00
2 apart: nearness 0.67, 0.02, 0.00
for a gamma of 0.1, 1 and 10
```

## Lamps along the river

![37 of 200 houses get a lamp](images/lamps-along-the-river.svg)

*37 of 200 houses get a lamp*

Now the model puts a lamp on each important house. The houses of one village shine blue, and those of the other shine yellow. In a new place, we look at which colour is stronger. That is the whole calculation. And again, not every house is needed. Of two hundred houses, only thirty-seven get a lamp, and most of these stand along the river, where it matters. We have added up the light by hand, and the result is exactly the same as in the library.

```text
37 of 200 houses, and a weight for each
adding up the nearness by hand gives the same answer: True
```

## The kernel trick

![a huge space, and nobody has to go there](images/the-kernel-trick.svg)

*a huge space, and nobody has to go there*

Why does this work? It can be proved that this nearness is the same as lifting all the houses into a space with endlessly many dimensions, and laying a straight street there. Nobody can calculate endlessly many numbers. But nobody has to! For the street, we only need to know how near the houses are to each other, and that is one small formula. This is called the kernel trick. It is like comparing two books by asking how much they have in common, without ever listing everything that is in them.

```text
37 of 200 houses, and a weight for each
adding up the nearness by hand gives the same answer: True
```

## How far should a lamp shine?

![learning by heart, in a new costume](images/how-far-should-a-lamp-shine.svg)

*learning by heart, in a new costume*

Now everything depends on how far the lamps shine. If they shine too far, all the light mixes, and the street becomes almost straight. Eighty-six percent. If they shine only as far as the front garden, every house has its own little island of light. Then the known houses are one hundred percent right. But a new house stands in the dark, and it is right in only sixty-six percent of the cases. You also notice it because the model has to remember all two hundred houses. In between, it is ninety-seven percent.

```text
gamma  0.01: known houses 91%, new houses 86%, remembers 132
gamma     1: known houses 98%, new houses 97%, remembers 37
gamma  1000: known houses 100%, new houses 66%, remembers 200
```

## Let the library search

![twenty pairs, and the best one wins](images/let-the-library-search.svg)

*twenty pairs, and the best one wins*

There are two settings: how far the lamps shine, and how strict we are. They depend on each other, so we must search for them together. We take four values for one, and five for the other, always in steps of ten. That makes twenty pairs, with five exams each. For two hundred houses, this takes a moment. For a hundred thousand, it would take days, because every house has to be compared with every other one. So this method is wonderful for small tables, and hopeless for giant ones.

```text
20 settings with five exams each: C 1, gamma 1, new houses 97%
```

## What to remember

![nearness to a few important houses](images/what-to-remember.svg)

*nearness to a few important houses*

To sum up. If the border is bent, do not search for clever new columns. Only ask how near things are to each other. The model puts lamps on a few important houses, and looks at whose light is stronger. That is the same as a straight street in an endlessly high space, without ever going there. How far the lamps shine decides between too stiff and too nervous, so search for it with exams. And remember: it is a fine tool for small tables, but far too slow for giant ones.

```text
a straight street  90% right for new houses
a bent street      97% right for new houses
```

## Everything the demo prints

```text
Two villages along a bent river
  a straight street  90% right for new houses
  a bent street      97% right for new houses

How near is near
  0 apart: nearness 1.00, 1.00, 1.00
  0.5 apart: nearness 0.98, 0.78, 0.08
  1 apart: nearness 0.90, 0.37, 0.00
  2 apart: nearness 0.67, 0.02, 0.00
  for a gamma of 0.1, 1 and 10

What the model remembers
  37 of 200 houses, and a weight for each
  adding up the nearness by hand gives the same answer: True

Too stiff, too nervous
  gamma  0.01: known houses 91%, new houses 86%, remembers 132
  gamma     1: known houses 98%, new houses 97%, remembers 37
  gamma  1000: known houses 100%, new houses 66%, remembers 200

Let the library search
  20 settings with five exams each: C 1, gamma 1, new houses 97%
```

[Back to the project](../README.md)
