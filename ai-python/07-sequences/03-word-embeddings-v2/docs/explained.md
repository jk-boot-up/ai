# Word Embeddings with PyTorch: the story

**Every word starts at a random place. Then it moves towards its neighbours and away from strangers.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A place for every word

![look up the row of a word](images/a-place-for-every-word.svg)

*look up the row of a word*

We have eighty words, and each of them gets sixteen numbers: its place in space. At first, these places are random. In the program, that is a simple table, and you look up the row of a word. In many books, you will read something complicated about a list full of zeros with a single one, by which you multiply. Do not be frightened. It comes out exactly the same, and in truth everybody just takes the row. The numbers in it are weights like all the others, so they can be learned.

```text
80 words, 16 numbers each: a table with 1,280 weights
taking row 18 is the same as multiplying with a table of zeros and a single one: True
```

## Guess the neighbours

![pull friends closer, push strangers away](images/guess-the-neighbours.svg)

*pull friends closer, push strangers away*

How do the words find their proper places? With a little game. We take a word from a sentence, and one of its neighbours. The two should be close together, so both are pulled towards each other a bit. Then we draw five random strangers. They are pushed away. That happens with each of the seventy thousand meetings in our sentences. Pull friends closer, push strangers away. You know this from the suggestions for new friends at school. It is the very same idea.

```text
71,082 meetings of two words; example: i like red more than white
before learning: 10% of the nearest words are from the same group
closest to dog: morning, dress, in, cat
surprise 2.64 -> 1.36
after learning: 100% of the nearest words are from the same group
closest to dog: cow, rabbit, cat, horse
closest to pizza: bread, soup, rice, cheese
closest to rome: madrid, london, paris, berlin
closest to green: black, blue, red, yellow
```

## They find each other

![words with the same friends end up together](images/they-find-each-other.svg)

*words with the same friends end up together*

Before learning, there is a complete mess. Closest to dog lie morning, dress and in. Only ten percent of the nearest words belong to the same group. After three rounds, everything is tidy. Closest to dog are cow, rabbit, cat and horse. Closest to Rome are Madrid, London, Paris and Berlin. And closest to green, black, blue, red and yellow. One hundred percent! Dog and cow never had to be in the same sentence for that. They just have the same friends, and so they ended up in the same place.

```text
71,082 meetings of two words; example: i like red more than white
before learning: 10% of the nearest words are from the same group
closest to dog: morning, dress, in, cat
surprise 2.64 -> 1.36
after learning: 100% of the nearest words are from the same group
closest to dog: cow, rabbit, cat, horse
closest to pizza: bread, soup, rice, cheese
closest to rome: madrid, london, paris, berlin
closest to green: black, blue, red, yellow
```

## How much room do they need?

![more directions, more room for meaning](images/how-much-room-do-they-need.svg)

*more directions, more room for meaning*

How many numbers does a word need? With two, you could draw it on paper. But there is not enough room, and only half of it is tidy. With four numbers, it is eighty-one percent. With sixteen, everything is in its place. Think of a small room: you cannot keep the cooking, the travelling and the colours apart if there are only two walls. The more words and meanings there are, the more directions are needed. Large language models take several thousand numbers for every word.

```text
 2 numbers for each word: 48% tidy
 4 numbers for each word: 81% tidy
16 numbers for each word: 100% tidy
```

## Only three sentences

![the others show it the way](images/only-three-sentences.svg)

*the others show it the way*

How often must you hear a word before you understand it? We leave the word rabbit in only three sentences. That is really very little. And yet, it lands in the right place: next to cow, dog, cat and horse. Because the other words already know their places, three hints are enough. If you hear: we feed the rabbit every morning, then you know which corner it belongs in. In real texts, with tens of thousands of words, it is not that easy. But the principle holds.

```text
only three sentences with rabbit; closest: cow, dog, cat, horse
```

## What to remember

![each word finds its place](images/what-to-remember.svg)

*each word finds its place*

To sum up. Every word gets a place in space, a row in a table. At first, the places are random. Then neighbours are pulled together, and random strangers are pushed apart. After a while, words that are used alike lie together. If there are too few numbers, it gets too crowded, so take enough of them. From here on, we no longer feed our networks with counts, but with points. Now they have to learn to read words one after another, in the right order.

```text
71,082 meetings of two words; example: i like red more than white
before learning: 10% of the nearest words are from the same group
closest to dog: morning, dress, in, cat
surprise 2.64 -> 1.36
after learning: 100% of the nearest words are from the same group
closest to dog: cow, rabbit, cat, horse
closest to pizza: bread, soup, rice, cheese
closest to rome: madrid, london, paris, berlin
closest to green: black, blue, red, yellow
```

## Everything the demo prints

```text
A table to look things up
  80 words, 16 numbers each: a table with 1,280 weights
  taking row 18 is the same as multiplying with a table of zeros and a single one: True

Guess the neighbours
  71,082 meetings of two words; example: i like red more than white
  before learning: 10% of the nearest words are from the same group
  closest to dog: morning, dress, in, cat
  surprise 2.64 -> 1.36
  after learning: 100% of the nearest words are from the same group
  closest to dog: cow, rabbit, cat, horse
  closest to pizza: bread, soup, rice, cheese
  closest to rome: madrid, london, paris, berlin
  closest to green: black, blue, red, yellow

How many numbers
   2 numbers for each word: 48% tidy
   4 numbers for each word: 81% tidy
  16 numbers for each word: 100% tidy

A word with few sentences
  only three sentences with rabbit; closest: cow, dog, cat, horse
```

[Back to the project](../README.md)
