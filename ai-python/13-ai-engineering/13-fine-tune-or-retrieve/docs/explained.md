# Fine Tune or Retrieve: the story

**Explain it, show examples, or train? The same task, solved in three ways, and the smallest one wins. But only until the colours are exchanged.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Trays with colours

![no model can know what blue means here](images/trays-with-colours.svg)

*no model can know what blue means here*

In a post room, there are five trays: blue, red, green, yellow and white. A letter says that two boxes were sent, but only one came. Into which tray does it go? Blue, says everybody who works there. But why blue? Because it has always been like that. No model in the world can know this. We ask a language model without any help, and it is right in three of twenty cases. That is less than by rolling a die. So it needs our knowledge. There are three ways of giving it to it, and we will try them all, with the same twenty letters.

```text
30 letters are already sorted, and 20 new ones have come
Two boxes were sent, only one came. -> blue
asked without any help: 3 of 20 right
```

## Write down the rules

![told in a hurry on the first morning](images/write-down-the-rules.svg)

*told in a hurry on the first morning*

The first way: we write down the rules. Blue for delivery, red for bills, green for returns, and so on. This goes in front of every letter. It takes a minute, and nothing has to be trained. Now the model is right in nine of twenty cases. That is three times as many, but it is not good. A large model would manage much more with these rules. Our small one understands every sentence, but then gets mixed up when it translates the meaning into colours. It is like somebody who has been told the rules in a hurry on the first morning.

```text
blue for delivery, red for bills and payments, green for returns and exchanges, yellow for questions about a product, white for jobs and applications
right: 9 of 20
```

## Look up similar letters

![the knowledge is there, but it is not used well](images/look-up-similar-letters.svg)

*the knowledge is there, but it is not used well*

The second way: we look up how it was done before. There are thirty letters in the archive that somebody has already sorted. A new one says: I want a different size instead. The search finds two that mean something similar: the shoes are too small, and, the colour does not suit me. Both of them went into the green tray. We show these to the model, and then the new letter. Ten of twenty are right, one more than with the rules. The search finds good examples. But our small model still does not make enough of them. So the bottleneck is not the knowledge, but the one who applies it.

```text
I want a different size instead.
  similar: The shoes are too small, I will send them back. -> green
  similar: The colour does not suit me, can I exchange it? -> green
right: 10 of 20
```

## Train a small layer

![a small specialist beats the large all-rounder](images/train-a-small-layer.svg)

*a small specialist beats the large all-rounder*

The third way: we train. But not the whole language model. That would be like sending a professor back to school to learn the colours. We take the finished map of meanings, and put one single small layer on top of it. It has fewer than two thousand numbers, and learns from the thirty letters in less than a second. And now, nineteen of twenty are right! The tiny layer beats the large model by far. Why? It does not have to write anything, or understand any rules. It only has to draw borders on the map, and for that, thirty examples are enough.

```text
1,925 numbers are learned from 30 letters
right: 19 of 20
```

## The colours are exchanged

![it goes on with the old rules, and says nothing](images/the-colours-are-exchanged.svg)

*it goes on with the old rules, and says nothing*

So always train? Wait. On Monday morning, the boss exchanges two colours. From now on, delivery is red, and bills are blue. With the rules, you change one line, and it works as well or as badly as before. With the examples, you put new labels on the old letters. But the trained layer knows nothing about it. It goes on sorting as before, without saying a word, and is only right in eleven cases. It has to be trained again, and then it is back to nineteen. Here, that takes a second. With a large model, it could take days. So the question is also how often something changes.

```text
rules rewritten:      8 of 20
examples relabelled:  10 of 20
the old layer:        11 of 20
trained again:        19 of 20
```

## Compare all three

![each has its price](images/compare-all-three.svg)

*each has its price*

Let us put them side by side. The rules have to be read along with every letter, and so do the examples, up to twenty times as much as the letter itself. The trained layer only reads the letter. With a hundred letters a day, that does not matter. With a million, it decides whether you can afford it. In return, you can change the rules with one sentence, while the layer has to be trained again. And it can only do this one thing. It cannot explain why, and it cannot write a friendly reply. So in practice, people often combine them: the small layer sorts, and the large model writes.

```text
way             right   read for each letter
rules               9                     70
similar letters    10                    141
trained layer      19                      7
```

## What to remember

![first the simple way, and then the next](images/what-to-remember.svg)

*first the simple way, and then the next*

To sum up. Begin with good rules, because that takes a minute. If examples help, look up similar ones. If you have many cases, fixed answers, and rules that hardly change, train something small for it. Facts that change belong in documents, and not into the weights. And measure all of them with the same exam, because the winner is not always the one you expect. With this, you have all the tools for building with models. So far, our programs asked, and the model answered. In the next chapter, the model gets hands, and begins to act by itself.

```text
1,925 numbers are learned from 30 letters
right: 19 of 20
```

## Everything the demo prints

```text
Trays with colours
  30 letters are already sorted, and 20 new ones have come
  Two boxes were sent, only one came. -> blue
  asked without any help: 3 of 20 right

Write down the rules
  blue for delivery, red for bills and payments, green for returns and exchanges, yellow for questions about a product, white for jobs and applications
  right: 9 of 20

Look up similar letters
  I want a different size instead.
    similar: The shoes are too small, I will send them back. -> green
    similar: The colour does not suit me, can I exchange it? -> green
  right: 10 of 20

Train a small layer
  1,925 numbers are learned from 30 letters
  right: 19 of 20

The colours are exchanged
  rules rewritten:      8 of 20
  examples relabelled:  10 of 20
  the old layer:        11 of 20
  trained again:        19 of 20

Compare all three
  way             right   read for each letter
  rules               9                     70
  similar letters    10                    141
  trained layer      19                      7
```

[Back to the project](../README.md)
