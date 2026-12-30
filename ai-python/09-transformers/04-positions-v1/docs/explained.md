# Positions: the story

**The dog bites the man, or the man bites the dog? The same words, but in another order. So every word needs a place.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Who bites whom?

![the same words, but not the same story](images/who-bites-whom.svg)

*the same words, but not the same story*

The dog bites the man. That is annoying. The man bites the dog. That would be in the newspaper! The two sentences have exactly the same words, only in another order. For us, it makes a huge difference. But when the word bites looks around in both sentences, it sees the same: a dog, a man, and the word the, twice. We have checked it, and exactly the same numbers come out. So for our method, a sentence is only a bag full of words. We have to tell each word where it stands.

```text
the dog bites the man
the man bites the dog
without places, bites sees the same in both: True
```

## Why not just count?

![the place would drown out the word](images/why-not-just-count.svg)

*the place would drown out the word*

The first idea is obvious. The first word gets a one, the second a two, and so on. We simply add this number to the word. For a short sentence, that works. But the thousandth word would get a thousand! The meaning of a word consists of small numbers, mostly around zero or one. A thousand would drown them out, like a brass band next to somebody who is whispering. And in a text that is longer than all those before, there would be numbers that the network has never seen. So we need something that stays small.

```text
1, 2, 3 ... 1,000: the numbers get so large that they drown out the words
```

## The hands of many clocks

![fast hands and slow hands](images/the-hands-of-many-clocks.svg)

*fast hands and slow hands*

How do you show a large number with small means? A clock does it every day! The second hand turns quickly, the minute hand slowly, and the hour hand very slowly. No hand ever gets longer, and still every moment of the day looks different. We do exactly the same. Every place in the text gets the hands of several clocks. One turns fast, and the others more and more slowly. All numbers stay between minus one and one. And among a hundred places, no two look the same.

```text
place            0      1      2     10     50
fast          0.00   0.84   0.91  -0.54  -0.26
slower        0.00   0.31   0.59  -0.02  -0.10
slow          0.00   0.06   0.11   0.53   0.32
no number is larger than 1, and no two places are the same: True
how alike: neighbours 7.3, five apart 3.8, forty apart -0.1
```

## Neighbours look alike

![what is close together looks alike](images/neighbours-look-alike.svg)

*what is close together looks alike*

The clocks have another nice property. Five minutes past three and six minutes past three look almost the same. Neighbouring places are alike in just the same way. In our example, neighbours have seven point three points in common. Five places apart, it is three point eight. Forty places apart, there is nothing left. So the network can see not only that two words stand at different places. It also gets a feeling for whether they are near to each other or far apart. And for language, that is important.

```text
place            0      1      2     10     50
fast          0.00   0.84   0.91  -0.54  -0.26
slower        0.00   0.31   0.59  -0.02  -0.10
slow          0.00   0.06   0.11   0.53   0.32
no number is larger than 1, and no two places are the same: True
how alike: neighbours 7.3, five apart 3.8, forty apart -0.1
```

## Turn the words themselves

![only the distance counts](images/turn-the-words-themselves.svg)

*only the distance counts*

There is an even more elegant idea. We do not add anything to the word. We turn the word itself, like the hand of a clock. The first one stays as it is, the next one is turned a little, and the one after that a little more. If two words are compared, only the difference between their turns counts. Whether they stand at the beginning of the book or fifty places later, it comes out the same. We have checked that. With the added clocks, it is not so. And no word gets longer or shorter by being turned.

```text
a turned word stays equally long: True
clocks  the looks are the same if the sentence stands fifty places later: False
turned  the looks are the same if the sentence stands fifty places later: True
the word the (first) and the word the (fourth): 1.5 without places, 0.4 turned; with itself 1.5
```

## What to remember

![a word and its place belong together](images/what-to-remember.svg)

*a word and its place belong together*

To sum up. Self-attention does not know the order of the words, so every word has to learn its place. Simply counting makes the numbers too large. The hands of several clocks stay small, and still show each place clearly. If we add them, bites sees something different in both sentences, and the dog and the man are no longer mixed up. It is even more elegant to turn the words themselves, because then only the distance counts. Nearly all new language models do that. What is the use of it? We will test it on longer texts.

```text
with clocks, bites sees the same in both: False
```

## Everything the demo prints

```text
Who bites whom
  the dog bites the man
  the man bites the dog
  without places, bites sees the same in both: True

Just number the places
  1, 2, 3 ... 1,000: the numbers get so large that they drown out the words

The hands of many clocks
  place            0      1      2     10     50
  fast          0.00   0.84   0.91  -0.54  -0.26
  slower        0.00   0.31   0.59  -0.02  -0.10
  slow          0.00   0.06   0.11   0.53   0.32
  no number is larger than 1, and no two places are the same: True
  how alike: neighbours 7.3, five apart 3.8, forty apart -0.1

Now it can tell
  with clocks, bites sees the same in both: False

Turn the words themselves
  a turned word stays equally long: True
  clocks  the looks are the same if the sentence stands fifty places later: False
  turned  the looks are the same if the sentence stands fifty places later: True
  the word the (first) and the word the (fourth): 1.5 without places, 0.4 turned; with itself 1.5
```

[Back to the project](../README.md)
