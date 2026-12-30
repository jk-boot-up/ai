# Splitting Documents: the story

**Before a computer can search a manual, it has to be cut into pieces. If you cut in the wrong place, the answer falls apart.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A manual

![only one piece is read](images/a-manual.svg)

*only one piece is read*

The orange lamp on your coffee machine is on. You have to remove the limescale. How long does it take? The answer is somewhere in the manual. You leaf through it, look at the headings, and find the right page. For a computer, we prepare that. We cut the manual into pieces, and for each question, it fetches the piece that fits best. Only this one piece is read to give an answer. Our manual is short, with nine headings and about three hundred words. A real one has a hundred pages. And now everything depends on where we cut.

```text
9 headings, 305 words
the question: how long does removing limescale take?
```

## Scissors with closed eyes

![snip, right through the answer](images/scissors-with-closed-eyes.svg)

*snip, right through the answer*

The simplest way is to close your eyes and cut. After every two hundred letters, snip. That is quickly programmed, and many people do it like this. We ask how long it takes to remove the limescale. The search even finds the right place. But the piece begins in the middle of a word, and it ends with: this ta. This takes, it should say, and then thirty minutes. The scissors went right through the answer! Of our twelve questions, only six get a complete answer. The search was good. It was the scissors that were bad.

```text
8 pieces of 200 letters
the piece it finds: ...g limescale The orange lamp lights up when there is too much limescale. Mix one bag of powder with a litre of water and pour it into the tank. Press the round button for five seconds to start. This ta...
complete answers: 6 of 12
```

## A little overlap

![like tiles on a roof](images/a-little-overlap.svg)

*like tiles on a roof*

There is a popular trick. The pieces overlap a little, like tiles on a roof. The last eighty letters of a piece are also the first eighty letters of the next one. If the scissors go through a sentence, there is a good chance that it is whole in the neighbour. That does help. Now eight of the twelve answers are complete. But we have more pieces, thirteen in place of eight, and so more to store and to search. And it is only luck. A longer answer can still be cut in two. We have made the damage smaller, but we have not removed the cause.

```text
80 letters are in both neighbours: 13 pieces, complete answers: 8 of 12
```

## Whole sentences are not enough

![the heading and its text are separated](images/whole-sentences-are-not-enough.svg)

*the heading and its text are separated*

So we open our eyes, and only cut between two sentences. No sentence is torn any more. That must be better! But only six answers are complete, as few as in the beginning. Why? The piece it finds tells us about the milk pipe. Wipe it with a damp cloth, never use a needle. And at the very end stands the heading, removing limescale. The text that belongs to this heading is in the next piece! There it only says that it takes thirty minutes. But what takes thirty minutes? A sentence on its own often does not know what it is talking about.

```text
10 pieces, complete answers: 6 of 12
the piece it finds: Wipe the pipe with a damp cloth right after use. If dried milk is blocking it, put it into warm water for 10 minutes. Never use a needle. # Removing limescale
```

## One topic, one piece

![cut where the writer has cut](images/one-topic-one-piece.svg)

*cut where the writer has cut*

Whoever wrote the manual has already done the work for us. They have used headings. So we cut exactly there. One topic, one piece. The heading always stays with its text. If a section is too long, we divide it between two sentences, and write the heading over each part again. It is like a letter with several pages, with your name on each of them. Now the piece says: removing limescale, and everything about it, including the thirty minutes. All twelve answers are complete. We have not improved the search at all, only the scissors.

```text
9 pieces, complete answers: 12 of 12
the piece it finds: Removing limescale: The orange lamp lights up when there is too much limescale. Mix one bag of powder with a litre of water and pour it into the tank. Press the round button for five seconds to start. This takes 30 minutes, and you must not switch the machine off during this time.
```

## How large may a piece be?

![as small as possible, as large as necessary](images/how-large-may-a-piece-be.svg)

*as small as possible, as large as necessary*

How large should a piece be? We try it. With a hundred letters, the pieces are tiny. The model has little to read, but only nine answers are complete. With two hundred, all twelve are complete, and the model reads thirty words for each question. With four hundred, they are just as good, but there is more to read. And if we do not cut at all? Then every answer is in there as well, but it reads three hundred words each time. With a manual of a hundred pages, that would be expensive. So take the smallest size at which the answers are still complete.

```text
letters   pieces   complete   words to read
    100       26          9              14
    200       10         12              30
    400        9         12              38
    all        1         12             305
```

## What to remember

![a good piece can stand alone](images/what-to-remember.svg)

*a good piece can stand alone*

To sum up. Before searching, a document is cut into pieces. Scissors with closed eyes tear answers apart. An overlap helps a little, and whole sentences alone are not enough, because they lose their heading. The best place to cut is where the topic changes, and each piece should say by itself what it is about. Read a few of your pieces yourself. If you do not understand them, nobody will. Here, we have written the scissors ourselves. In practice, there are finished ones, and they can also deal with tables and programs.

```text
9 pieces, complete answers: 12 of 12
the piece it finds: Removing limescale: The orange lamp lights up when there is too much limescale. Mix one bag of powder with a litre of water and pour it into the tank. Press the round button for five seconds to start. This takes 30 minutes, and you must not switch the machine off during this time.
```

## Everything the demo prints

```text
A manual
  9 headings, 305 words
  the question: how long does removing limescale take?

Scissors with closed eyes
  8 pieces of 200 letters
  the piece it finds: ...g limescale The orange lamp lights up when there is too much limescale. Mix one bag of powder with a litre of water and pour it into the tank. Press the round button for five seconds to start. This ta...
  complete answers: 6 of 12

A little overlap
  80 letters are in both neighbours: 13 pieces, complete answers: 8 of 12

Whole sentences
  10 pieces, complete answers: 6 of 12
  the piece it finds: Wipe the pipe with a damp cloth right after use. If dried milk is blocking it, put it into warm water for 10 minutes. Never use a needle. # Removing limescale

One topic, one piece
  9 pieces, complete answers: 12 of 12
  the piece it finds: Removing limescale: The orange lamp lights up when there is too much limescale. Mix one bag of powder with a litre of water and pour it into the tank. Press the round button for five seconds to start. This takes 30 minutes, and you must not switch the machine off during this time.

How large
  letters   pieces   complete   words to read
      100       26          9              14
      200       10         12              30
      400        9         12              38
      all        1         12             305
```

[Back to the project](../README.md)
