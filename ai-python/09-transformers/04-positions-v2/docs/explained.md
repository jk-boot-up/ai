# Positions with PyTorch: the story

**Four networks learn to look three places back. Then the rows get longer than ever before. Who can still do it?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Three places back

![who stood three steps back?](images/three-places-back.svg)

*who stood three steps back?*

The task is as simple as a children's game. We read out a row of numbers. At each one, the network has to say which number came three places before. Four, nine, three, zero: now the answer is four. For you, that is a matter of counting on your fingers. But for the network, it is a pure question of places. It does not matter which numbers there are. All that matters is who stands exactly three steps back. If somebody does not know the places, they cannot solve this at all.

```text
numbers  4 9 3 0 3 9 7 3 7 3
answers  . . . 4 9 3 0 3 9 7
```

## Four networks compete

![with places, all of them are perfect](images/four-networks-compete.svg)

*with places, all of them are perfect*

Four networks learn this game, always with rows of twenty-four numbers. The first one knows nothing about places. It gets twenty-seven percent, because it can only guess from what has occurred so far. The second one has a table, in which it learns a row of its own for every place. The third one gets the hands of the clocks. And the fourth one turns its words. All three are right in one hundred percent of the cases! So is it all the same which one you take? You could think so. But the real test is still to come.

```text
none       27% right on rows of 24, as in training
learned   100% right on rows of 24, as in training
clocks    100% right on rows of 24, as in training
turned    100% right on rows of 24, as in training
```

## Suddenly, the rows get longer

![only one of them understood it](images/suddenly-the-rows-get-longer.svg)

*only one of them understood it*

Now we give them longer rows: forty-eight numbers, and then even ninety-six. Nobody has practised that. The learned table collapses at once. It is right in twelve percent of the cases, and that is hardly more than guessing. The clocks reach twenty-three percent. But the network that turns its words still manages ninety-five percent with rows of double the length. With four times the length, it is eighty-three. It has understood what three steps back means, no matter where. The others had only learned their places by heart.

```text
learned  rows of 48:   12%, rows of 96:   11% right in the new part
clocks   rows of 48:   23%, rows of 96:   26% right in the new part
turned   rows of 48:   95%, rows of 96:   83% right in the new part
```

## By heart, or understood?

![a rule works everywhere](images/by-heart-or-understood.svg)

*a rule works everywhere*

Why does the table fail so badly? For the thirtieth place, it has a row of numbers that was never trained. It still contains the pure chance from the beginning. It is like somebody who has learned the seats in a cinema by heart, from one to twenty-four. If you send them to seat thirty, they are lost. Somebody else has learned: go three seats to the left. They can do that in any cinema in the world. So it is worth asking what a network has really learned, and not only whether it is right in the test.

```text
learned  rows of 48:   12%, rows of 96:   11% right in the new part
clocks   rows of 48:   23%, rows of 96:   26% right in the new part
turned   rows of 48:   95%, rows of 96:   83% right in the new part
```

## Why turning works

![the same distance, the same number](images/why-turning-works.svg)

*the same distance, the same number*

If you turn a question and a label, only the difference between the turns remains when they are compared. From place ten to place seven, there are three steps. From place fifty to place forty-seven, too. In both cases, exactly the same number comes out. So the network only has to learn it once, and it is valid everywhere. Then why does it not stay at one hundred percent? In a longer row, there are more others who fit a little, too. Many small shares add up, and disturb the right one.

```text
three places back, from place 10: -4.459; from place 50: -4.459
the clocks repeat every 6.3 places in the fastest pair, and every 5,063 in the slowest; table [24, 64]
```

## What to remember

![the distance is what counts](images/what-to-remember.svg)

*the distance is what counts*

To sum up. There are several ways to tell words their place. A learned table is simple, but it knows nothing about places that were never trained. Clocks stay small, but they did not help here with longer rows. If you turn the words, only the distance counts, and what was learned stays mostly right even in much longer texts. That is why nearly all new language models do it. And always test with what may really happen later. Now we have all the parts: pieces, looks, readers and places. Let us build the brick from them.

```text
learned  rows of 48:   12%, rows of 96:   11% right in the new part
clocks   rows of 48:   23%, rows of 96:   26% right in the new part
turned   rows of 48:   95%, rows of 96:   83% right in the new part
```

## Everything the demo prints

```text
Three places back
  numbers  4 9 3 0 3 9 7 3 7 3
  answers  . . . 4 9 3 0 3 9 7

Four kinds of places
  none       27% right on rows of 24, as in training
  learned   100% right on rows of 24, as in training
  clocks    100% right on rows of 24, as in training
  turned    100% right on rows of 24, as in training

Longer than ever before
  learned  rows of 48:   12%, rows of 96:   11% right in the new part
  clocks   rows of 48:   23%, rows of 96:   26% right in the new part
  turned   rows of 48:   95%, rows of 96:   83% right in the new part

Why turning works
  three places back, from place 10: -4.459; from place 50: -4.459
  the clocks repeat every 6.3 places in the fastest pair, and every 5,063 in the slowest; table [24, 64]
```

[Back to the project](../README.md)
