# Genetic Algorithm: the story

**Twenty things, one rucksack. Let sixty random packings have children, and wait for the good ones.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## What goes into the rucksack?

![too much for one rucksack](images/what-goes-into-the-rucksack.svg)

*too much for one rucksack*

A hiker has twenty things on the floor: a tent, a sleeping bag, water, food, a guitar, and more. Each one has a weight, and a value that says how useful it is. The rucksack holds one hundred units of weight, but everything together weighs more than twice as much. Which things should come along? For each thing, the answer is yes or no. With twenty things, that makes more than a million ways to pack. And with every further thing, the number doubles. So let us ask nature for help.

```text
together they weigh 231, and the rucksack holds 100
ways to pack: 1,048,576
```

## Packings that have children

![each place comes from the mother or from the father](images/packings-that-have-children.svg)

*each place comes from the mother or from the father*

Write each packing as a row of yes and no. One stands for packed, and zero stands for left at home. That is like a tiny piece of hereditary material. Now two packings can have a child. For each thing, the child flips a coin: do I take it from my mother, or from my father? So the child has something of both. And sometimes, very rarely, one yes turns into a no by chance, or the other way round. We begin with sixty packings that are thrown together blindly. Most of them are terrible. That does not matter.

```text
mother 1 1 1 1 0 0 0 0
father 0 0 0 0 1 1 1 1
child  0 1 0 0 1 1 0 1
```

## Generation after generation

![the best rucksack of each generation](images/generation-after-generation.svg)

*the best rucksack of each generation*

Who may have children? We draw three packings by chance, and the best of them becomes a parent. So good ones have many children, and bad ones have few. That is the whole secret. In the beginning, the best rucksack is worth two hundred and twenty-one. After two generations it is worth two hundred and eighty-eight. After five it is worth three hundred and fifteen. Nobody has told the program what a good rucksack looks like. It only knew which of two packings is better.

```text
after  0 generations: value 221
after  1 generations: value 234
after  2 generations: value 288
after  5 generations: value 315
after 10 generations: value 315
after 20 generations: value 315
after 39 generations: value 315
```

## The rucksack at the end

![weight 99, value 315](images/the-rucksack-at-the-end.svg)

*weight 99, value 315*

So what did evolution pack? The tent, the sleeping bag, water, food, a jacket, a torch, the map, the first aid kit and a knife. That sounds sensible, although the program does not know what a tent is. It weighs ninety-nine of one hundred. For such a small task, there is an exact method too, and it says that the best possible value is three hundred and fifteen. So evolution has found the best one. But it could not know that itself. It never knows whether something better exists.

```text
tent, sleeping bag, water, food, jacket, torch, map, first aid, knife
weight 99, value 315; the best there is: 315
```

## Why mistakes are useful

![how often the best rucksack was found](images/why-mistakes-are-useful.svg)

*how often the best rucksack was found*

What are the small changes good for? We try three settings, ten times each. Without any changes, the best rucksack was found in two of ten runs. Why so rarely? If the map happens to be missing in all sixty packings, then no child can ever have it. With a small chance of a change, the best one is found in six of ten runs. And with a very large chance, it was never found, because every good packing is destroyed at once. So a few mistakes are not a fault. They are where new things come from.

```text
chance of a change 0.0 : on average 310.1 in 10 runs, the best was found 2 times
chance of a change 0.05: on average 312.9 in 10 runs, the best was found 6 times
chance of a change 0.5 : on average 287.9 in 10 runs, the best was found 0 times
```

## When should you use it?

![for tasks where you can judge, but not plan](images/when-should-you-use-it.svg)

*for tasks where you can judge, but not plan*

Evolution is a wonderful idea, but it is blind and slow. It throws most of its children away. If you can feel a slope, go downhill, that is far quicker. If there is an exact method, take it. But sometimes all you can do is try something out, and say how good it is. The shape of an antenna, for example, or the layout of a machine. Engineers have let antennas evolve that look like bent paper clips, and work better than anything they had drawn. Nobody would have thought of that shape.

```text
tent, sleeping bag, water, food, jacket, torch, map, first aid, knife
weight 99, value 315; the best there is: 315
```

## What to remember

![many, choose, mix, change](images/what-to-remember.svg)

*many, choose, mix, change*

To sum up. Begin with many random solutions. Say how good each one is. The better ones become parents, and each child takes something from both. Now and then, something changes by chance. Do that for many generations, and good solutions appear, without anybody knowing how they should look. A few small changes are needed, too many destroy everything. It is not the fastest way, and it does not know when it is done. But it works when nothing else does.

```text
after  0 generations: value 221
after  1 generations: value 234
after  2 generations: value 288
after  5 generations: value 315
after 10 generations: value 315
after 20 generations: value 315
after 39 generations: value 315
```

## Everything the demo prints

```text
Twenty things and one rucksack
  together they weigh 231, and the rucksack holds 100
  ways to pack: 1,048,576

Two parents and a child
  mother 1 1 1 1 0 0 0 0
  father 0 0 0 0 1 1 1 1
  child  0 1 0 0 1 1 0 1

Generation after generation
  after  0 generations: value 221
  after  1 generations: value 234
  after  2 generations: value 288
  after  5 generations: value 315
  after 10 generations: value 315
  after 20 generations: value 315
  after 39 generations: value 315

The rucksack at the end
  tent, sleeping bag, water, food, jacket, torch, map, first aid, knife
  weight 99, value 315; the best there is: 315

Without small changes
  chance of a change 0.0 : on average 310.1 in 10 runs, the best was found 2 times
  chance of a change 0.05: on average 312.9 in 10 runs, the best was found 6 times
  chance of a change 0.5 : on average 287.9 in 10 runs, the best was found 0 times
```

[Back to the project](../README.md)
