# Word Embeddings: the story

**You shall know a word by the company it keeps. Then words become points, and you can even calculate with them.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A stranger in a foreign land

![what could a blop be?](images/a-stranger-in-a-foreign-land.svg)

*what could a blop be?*

You come to a country whose language you do not know. Someone says: we feed the blop every morning. A little later: the blop sleeps in the garden. And: my blop is hungry and wants to play. Nobody has explained to you what a blop is. But you already know it must be some kind of animal! You found out from the words around it. Our computer is to learn in just the same way. It gets four thousand simple sentences, and not a single explanation.

```text
4,000 sentences, 88 different words, for example: the girl takes her bag and goes to school
```

## Who are the neighbours?

![dog and cat move in the same circles](images/who-are-the-neighbours.svg)

*dog and cat move in the same circles*

So the computer looks at the neighbours. For every word, it counts what stands within three steps to the left and right. Next to dog there are sleeps, across and runs. Next to cat: across, runs and hungry. Next to bread: cooks, kitchen and she. Do you notice something? Dog and cat have nearly the same neighbours, although they never meet themselves. They do the same things, in the same places. Bread, however, moves in quite different circles.

```text
dog    the 130, in 30, sleeps 30, across 26, runs 26
cat    the 97, across 24, runs 24, and 20, hungry 20
bread  the 52, cooks 31, in 31, kitchen 31, she 31
```

## Often, or surprising?

![rare meetings say more](images/often-or-surprising.svg)

*rare meetings say more*

But the most frequent neighbour of dog is: the. That is worth nothing, because the stands next to everybody. So we ask a better question. Do two words meet more often than you would expect by chance? Dog and the meet one hundred and thirty times, but that is hardly surprising. Dog and feed meet only eighteen times, but that is very surprising, because feed is a rare word. So it counts almost three times as much. We only keep what is surprising, and the rest becomes zero.

```text
dog and the   met  130 times, surprising: 1.02
dog and feed  met   18 times, surprising: 2.69
dog and salt  met    0 times, surprising: 0.00
```

## Words become points

![animals, food and towns, each in their own corner](images/words-become-points.svg)

*animals, food and towns, each in their own corner*

Now each word has a long list with eighty-eight numbers, one for each other word. We press that into only twelve. In doing so, words with similar lists slide to the same place. And then you see it: the animals lie together, the food in another corner, and the towns in one of their own. Closest to dog are cat, horse, rabbit and cow. Within a group, the likeness is zero point nine nine, and between the groups almost zero. No one ever told the computer what an animal is.

```text
88 counts become 12 numbers
dog and cat: 1.00
dog and bread: 0.02
paris and rome: 1.00
closest to dog: cat, horse, rabbit, cow
closest to pizza: cheese, soup, rice, bread
closest to london: rome, paris, berlin, madrid
within a group 0.99, between groups 0.04
```

## Calculating with words

![the same step leads from king to queen](images/calculating-with-words.svg)

*the same step leads from king to queen*

And now something that amazed the whole world. You can calculate with these points! Take the point for woman, and subtract the one for man. What is left is the step from man to woman. Now add this step to king. Where do you arrive? At queen! From king to man, the step is the same as from queen to woman. And man is to woman as boy is to girl. So not only the places have a meaning, but also the directions between them.

```text
man is to woman as king is to queen
king is to man as queen is to woman
man is to woman as boy is to girl
```

## Where this is wrong

![opposites can be neighbours](images/where-this-is-wrong.svg)

*opposites can be neighbours*

Before we get too excited, two warnings. Good and bad also have the same neighbours: the film was good, the film was bad. So they lie close together, although they are opposites. And if people write prejudices, the computer learns them, too. In many collections of text, doctor lay closer to man, and nurse closer to woman. The numbers are only a mirror of the texts. So close together does not mean the same, and not necessarily true. It only means: used in the same way.

```text
man is to woman as king is to queen
king is to man as queen is to woman
man is to woman as boy is to girl
```

## What to remember

![a word becomes a point](images/what-to-remember.svg)

*a word becomes a point*

To sum up. You know a word by its neighbours. Count who stands next to whom, keep what is surprising, and press it into a few numbers. Then every word is a point, and words that are used alike lie close together. Even the directions have a meaning, so that you can calculate with words. Nobody had to explain a single one. In every language model of today, this is still the very first step: a word becomes a point in space.

```text
88 counts become 12 numbers
dog and cat: 1.00
dog and bread: 0.02
paris and rome: 1.00
closest to dog: cat, horse, rabbit, cow
closest to pizza: cheese, soup, rice, bread
closest to london: rome, paris, berlin, madrid
within a group 0.99, between groups 0.04
```

## Everything the demo prints

```text
Many simple sentences
  4,000 sentences, 88 different words, for example: the girl takes her bag and goes to school

Who are the neighbours
  dog    the 130, in 30, sleeps 30, across 26, runs 26
  cat    the 97, across 24, runs 24, and 20, hungry 20
  bread  the 52, cooks 31, in 31, kitchen 31, she 31

Often or surprising
  dog and the   met  130 times, surprising: 1.02
  dog and feed  met   18 times, surprising: 2.69
  dog and salt  met    0 times, surprising: 0.00

A few numbers for each word
  88 counts become 12 numbers
  dog and cat: 1.00
  dog and bread: 0.02
  paris and rome: 1.00
  closest to dog: cat, horse, rabbit, cow
  closest to pizza: cheese, soup, rice, bread
  closest to london: rome, paris, berlin, madrid
  within a group 0.99, between groups 0.04

Calculating with words
  man is to woman as king is to queen
  king is to man as queen is to woman
  man is to woman as boy is to girl
```

[Back to the project](../README.md)
