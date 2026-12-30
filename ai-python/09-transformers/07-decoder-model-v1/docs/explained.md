# Decoder Model: the story

**Always guess the next word, write it down, and guess again. From this alone, short stories appear.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A book of short stories

![remember who it was, and what was lost](images/a-book-of-short-stories.svg)

*remember who it was, and what was lost*

Ben had a red drum. One day Ben lost the drum. A neighbour found it near the lake. Ben took the drum home and was happy. Four hundred such stories are in our book. The child, the colour, the toy, the helper and the place change every time. It sounds childishly simple. But something is hidden in it. Whoever wants to write such a story has to remember who it is about, and what was lost. If it began with a drum, then no ball can be found at the end. Can a machine learn that only by reading?

```text
ben had a red drum . one day ben lost the drum . a neighbour found it near the lake . ben took the drum home and was happy .
400 stories, 47 different words
```

## At first, only babble

![the plan is right, but the numbers are not](images/at-first-only-babble.svg)

*the plan is right, but the numbers are not*

We take two of our bricks, and put them on top of each other. Words and places go in at the bottom. At the top, there are points for each of the forty-seven words: how well would you fit next? That makes about thirty thousand weights, and at the beginning they are all pure chance. We let it write anyway. Mia bed tiny one doll Ida home. That is not a story. That is word soup! But remember this moment. The same machine, with the same plan, will write something sensible in a few seconds. Only the numbers inside will change.

```text
29,504 weights, all of them by chance
mia bed tom policeman doll ida home mia postman ball ...
```

## Always guess the next word

![some surprise always remains](images/always-guess-the-next-word.svg)

*some surprise always remains*

How does it learn? With the simplest exercise in the world. We cover up the rest of a story, and ask: what comes next? If it is surprised by the true word, all the weights are moved a little, so that it is less surprised next time. At the beginning, the surprise is four. After fifty steps, less than a half. After a hundred, a quarter, and then it hardly gets any better. Why not down to zero? Because nobody can know who will find the toy. The rest of the surprise is the freedom of the storyteller.

```text
after   1 steps: surprise 3.81
after  50 steps: surprise 0.42
after 100 steps: surprise 0.24
after 300 steps: surprise 0.24
```

## It writes!

![word by word, a story appears](images/it-writes.svg)

*word by word, a story appears*

And now the great moment. We give it a single word: Mia. It guesses the next one, writes it down, reads everything again, and guesses the next. Mia had a red ball. One day Mia lost the ball. A neighbour found it under the bed. Mia took the ball home and was happy. It is a complete little story, with a beginning and an end! Nothing else happens in a large language model, either. It never plans the whole answer. It always asks only one question: which word fits best next?

```text
mia had a red ball . one day mia lost the ball . a neighbour found it under the bed . mia took the ball home and was happy .
ben had a yellow kite . one day ben lost the kite . the baker found it under the bed . ben took the kite home and was happy .
```

## Did it only learn by heart?

![it makes up stories of its own](images/did-it-only-learn-by-heart.svg)

*it makes up stories of its own*

Perhaps it simply repeats stories from the book? We check that. We let it write a hundred of them. Ninety-three make sense from beginning to end: the child stays the same, and so does the toy. And eighty-eight of the hundred were not in the book. So it has made up new ones! It has not learned the stories by heart, but how such a story goes. And the other seven? There, it has mixed something up, and a ball suddenly becomes a car. It does not notice that itself. To the model, everything is only more or less likely.

```text
93 of 100 stories make sense, and 88 of 100 were not in the book
```

## How sure is it?

![it looks back, and finds the boat](images/how-sure-is-it.svg)

*it looks back, and finds the boat*

We look into its head. Tom had a. What comes now? It gives blue, green and red a little more than twenty percent each. It is not sure, and it cannot be. Then we go on: Tom had a blue boat. One day Tom lost the. And now it says boat, with ninety-nine percent! It has looked back, found the boat, and knows that it must be mentioned again. That is exactly what looking at other words is for. Where there is freedom, it leaves things open. Where something is certain, it is certain.

```text
tom had a ... blue 23%, green 22%, red 22%
tom had a blue boat . one day tom lost the ... boat 99%, ball 0%, kite 0%
tom had a blue boat . one day tom ... lost 100%, a 0%, day 0%
```

## What to remember

![always only the next word](images/what-to-remember.svg)

*always only the next word*

To sum up. A language model does only one thing: it guesses the next word. You train it by showing it texts, and asking again and again what comes next. Whoever wants to guess well has to remember who it is about, and how such a story goes. When it writes, it reads its own words again and again, and adds one each time. It writes what is likely, and not what is true. You have just built a real language model by hand. Now we let the library help us, and the stories become longer.

```text
after   1 steps: surprise 3.81
after  50 steps: surprise 0.42
after 100 steps: surprise 0.24
after 300 steps: surprise 0.24
```

## Everything the demo prints

```text
A book of short stories
  ben had a red drum . one day ben lost the drum . a neighbour found it near the lake . ben took the drum home and was happy .
  400 stories, 47 different words

Before the training
  29,504 weights, all of them by chance
  mia bed tom policeman doll ida home mia postman ball ...

Always guess the next word
  after   1 steps: surprise 3.81
  after  50 steps: surprise 0.42
  after 100 steps: surprise 0.24
  after 300 steps: surprise 0.24

It writes
  mia had a red ball . one day mia lost the ball . a neighbour found it under the bed . mia took the ball home and was happy .
  ben had a yellow kite . one day ben lost the kite . the baker found it under the bed . ben took the kite home and was happy .

Does it make sense
  93 of 100 stories make sense, and 88 of 100 were not in the book

How sure is it
  tom had a ... blue 23%, green 22%, red 22%
  tom had a blue boat . one day tom lost the ... boat 99%, ball 0%, kite 0%
  tom had a blue boat . one day tom ... lost 100%, a 0%, day 0%
```

[Back to the project](../README.md)
