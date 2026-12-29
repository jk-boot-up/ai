# Random Forest with scikit-learn: the story

**From which grower is this bottle? A hundred trees taste thirteen measurements and vote.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A bottle without a label

![178 bottles, 13 measurements each](images/a-bottle-without-a-label.svg)

*178 bottles, 13 measurements each*

A wine merchant finds some bottles without labels in his cellar. He knows that they come from one of three growers, who live in the same region. But from which one? A laboratory has measured one hundred and seventy-eight bottles for him. For each, there are thirteen numbers: the alcohol, the acid, the strength of the colour, and so on. No single number gives the answer. The strongest wine of one grower may be like the weakest of another. So we need something that looks at many things together.

```text
178 bottles, 13 measurements each, such as alcohol, malic_acid, ash
bottles from each grower: 59, 71, 48
```

## One tree against a hundred

![without choosing any settings](images/one-tree-against-a-hundred.svg)

*without choosing any settings*

First we let one single tree try. It is right with eighty-eight percent of the bottles. Then we plant a hundred trees, in one line of code, and do not choose any settings. Ninety-seven percent! And it is not a lucky draw. We repeat everything with other random numbers, so that each tree sees other bottles. The result stays between ninety-six and ninety-eight percent. The forest is made of chance, and still you can rely on it. A single throw of a die is a surprise, but the average of a hundred throws is not.

```text
one tree   88% right, between 88% and 89% when only the luck changes
100 trees  97% right, between 96% and 98% when only the luck changes
```

## How many trees are enough?

![after a few dozen, nothing much happens](images/how-many-trees-are-enough.svg)

*after a few dozen, nothing much happens*

How many trees do we need? With one, it is eighty-eight percent, with five already ninety-six. After twenty-five, almost nothing happens any more. A hundred trees are neither better nor worse, just a bit steadier. More trees never do harm, they only cost time. So here you do not have to search for the best number. Take a hundred, and be content. The library can grow the trees at the same time, because no tree needs to know anything about the others.

```text
  1 trees: 88%
  5 trees: 96%
 25 trees: 100%
100 trees: 99%
```

## It examines itself

![a small exam is only a rough measure](images/it-examines-itself.svg)

*a small exam is only a rough measure*

The forest can also examine itself. Each bottle was left out by about a third of the trees, and only those may judge it. This free exam says ninety-six percent. On the bottles that we had put aside, it is one hundred. So is it perfect? No! There were only fifty-four bottles in that exam. If one more is wrong, that is two percent less. The free exam used all the others, more than twice as many. A small exam is a rough measure, so do not celebrate too early.

```text
from inside: 96%, on new bottles: 100%
```

## Which measurements matter?

![two measurements do most of the work](images/which-measurements-matter.svg)

*two measurements do most of the work*

Every measurement costs money. Which ones does the merchant really need? We ask with the same trick as before. We mix up one column, on bottles that the forest has not learned from, and watch how much worse it gets. The strength of the colour comes first, with twelve points. Then a substance called proline, with nine. After that, it quickly becomes little. Why so little for the others? Because several of them say something similar. If one is spoiled, another steps in. So a small number does not always mean that a column is useless.

```text
color_intensity              12.0 points worse when mixed up
proline                       9.4 points worse when mixed up
od280/od315_of_diluted_wines  3.3 points worse when mixed up
flavanoids                    3.3 points worse when mixed up
```

## Can we fool it?

![pure chance does not help on new bottles](images/can-we-fool-it.svg)

*pure chance does not help on new bottles*

Now we play a prank. We add two columns that are pure chance: a random number for each bottle, and a coin toss. Does the forest fall for it? The library also has a quick list of what matters, made while the trees were growing. In that list, the random number gets half a percent. That is not much, but it is not nothing. If we mix up the two columns on new bottles, the loss is exactly zero. Remember this trick. If one of your real columns does not matter more than pure chance, you can leave it out.

```text
a column of random numbers gets 0.5% importance, a random yes or no 0.1%
mixed up on new bottles: +0.0 and +0.0 points
```

## What to remember

![the best first try for a table](images/what-to-remember.svg)

*the best first try for a table*

To sum up. A forest from the library is one of the best first tries for any table. You need hardly any settings: a hundred trees, and that is all. It is made of chance, and yet its result is steady. It examines itself with the examples that each tree has not seen. To find out what matters, mix up one column after the other on new examples. And if you want to know whether a column is worth anything, let it compete with pure chance.

```text
one tree   88% right, between 88% and 89% when only the luck changes
100 trees  97% right, between 96% and 98% when only the luck changes
```

## Everything the demo prints

```text
Wines from three growers
  178 bottles, 13 measurements each, such as alcohol, malic_acid, ash
  bottles from each grower: 59, 71, 48

One tree and a forest
  one tree   88% right, between 88% and 89% when only the luck changes
  100 trees  97% right, between 96% and 98% when only the luck changes

How many trees
    1 trees: 88%
    5 trees: 96%
   25 trees: 100%
  100 trees: 99%

The exam for free
  from inside: 96%, on new bottles: 100%

What tells the growers apart
  color_intensity              12.0 points worse when mixed up
  proline                       9.4 points worse when mixed up
  od280/od315_of_diluted_wines  3.3 points worse when mixed up
  flavanoids                    3.3 points worse when mixed up

Two columns of pure chance
  a column of random numbers gets 0.5% importance, a random yes or no 0.1%
  mixed up on new bottles: +0.0 and +0.0 points
```

[Back to the project](../README.md)
