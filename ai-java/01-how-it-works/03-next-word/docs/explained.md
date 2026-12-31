# The Next Word in Java: the story

**A language model guesses the next word, again and again. A tiny one, made of nothing but counting, shows what that means.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Can you finish the sentence?

![what comes next?](images/can-you-finish-the-sentence.svg)

*what comes next?*

Take the cake out of the. What comes next? Oven, of course. You did not have to think about it. You have heard so many sentences that you simply know how they go on. And exactly this is what the famous chat assistants do. They guess the next word, write it down, and guess the next one again. Nothing more! We want to see that in small. Our model reads a hundred and fifty short sentences from a cookbook. Fifty more are put aside. It never gets to see those, because we need them later for an honest test.

```text
take the stew out of a big pot and let it rest for five minutes
serve the sauce with warm bread while it is thick
stir the rice with a big spoon and add sugar
150 sentences to read, and 50 that it never gets to see
```

## Nothing but counting

![chances for the next word](images/nothing-but-counting.svg)

*chances for the next word*

How does it learn? It counts. For every word in the book, it notes which word came next. After the word wooden, there was always a spoon. So it is completely sure: one hundred percent. After the word into, three words are possible. Big, with thirty-seven percent, then thin, then small. And after the word the, almost everything can follow, stew or cake or oven, each with a few percent. That is already a language model. A list of chances for the next word. In Java, it is one map inside another map.

```text
after "the":    stew 9%, cake 9%, oven 9%, pie 9%
after "into":   big 37%, thin 33%, small 30%
after "wooden": spoon 100%
```

## The model starts to write

![always the favourite: round in circles](images/the-model-starts-to-write.svg)

*always the favourite: round in circles*

Now it may write. The easiest way is to always take the most likely word. Listen to this. Stir the stew with a big spoon, and add a big spoon, and add a big spoon, and add a big spoon. It never gets out of there! The favourite leads to the next favourite, and round it goes. So we give chance a little room, and let it also take the second or third best word. Then we get: serve the apples into thin pieces. No longer a circle, but not really sense either. It only looks back at one single word.

```text
always the most likely word: stir the stew with a big spoon and add a big spoon and add a big spoon and add a big spoon and add a big spoon and add a
with a little chance: take the stew out of the bread while it rest for twenty minutes
with a little chance: cook the rice with a little water
with a little chance: serve the apples into thin pieces
```

## A longer memory

![a longer memory makes more sense](images/a-longer-memory.svg)

*a longer memory makes more sense*

What if it looks back further? With one word, it writes: take the oven until it rest for two minutes. With two words: take the omelette out of the oven, and let it rest for five minutes. That sounds almost right. Only, nobody bakes an omelette in the oven here. The model has forgotten what it was about. With four words, the omelette comes out of a small pan, just as it should. The longer the memory, the more sense it makes. So, simply make it longer and longer?

```text
1 word  back: take the oven until it rest for two minutes
2 words back: take the omelette out of the oven and let it rest for five minutes
4 words back: take the omelette out of a small pan and let it rest for twenty minutes
```

## The price of a long memory

![too little memory is bad, and too much as well](images/the-price-of-a-long-memory.svg)

*too little memory is bad, and too much as well*

Now we take the fifty sentences that it has never seen. In how many places is its first guess right? Without looking back, nine percent. With one word, sixty-five, and with two, seventy-one. But with four words, it falls again, and with eight, only fifty-two percent are left. Why? It has never seen exactly these eight words in this order, so it has no idea at all. It has learned the book by heart, and is helpless as soon as something is a little different. This is called overfitting, and it is the most common mistake of all.

```text
0 back: has an idea in 100% of the places, first guess right in  9%,   68 entries
1 back: has an idea in 100% of the places, first guess right in 65%,  148 entries
2 back: has an idea in 100% of the places, first guess right in 71%,  268 entries
4 back: has an idea in  92% of the places, first guess right in 64%,  523 entries
8 back: has an idea in  77% of the places, first guess right in 52%,  817 entries
```

## Warm and cold

![the same model, more or less daring](images/warm-and-cold.svg)

*the same model, more or less daring*

There is one more knob, and you also find it on every large model. It is called temperature. Cold means careful: the favourite is taken more often. Warm means daring: all words get almost the same chance. In our example, the favourite after the word the is stew. Cold, it is taken two hundred times out of a thousand. Normal, about a hundred times. And hot, only seventy-four times. For an invoice you want it cold. For a birthday poem, a little warmer. The model itself has not changed at all. Only the choice has.

```text
warmth 0.2: takes the favourite "stew" in 204 of 1000 cases
warmth 1.0: takes the favourite "stew" in 104 of 1000 cases
warmth 5.0: takes the favourite "stew" in  74 of 1000 cases
```

## What to remember

![guess, write, and guess again](images/what-to-remember.svg)

*guess, write, and guess again*

To sum up. A language model gives every possible next word a chance. One is chosen, written down, and then it starts again. Our model learns by counting. If it always takes the favourite, it goes round in circles. A short memory makes nonsense, and a memory that is too long only knows the book by heart. The large models do the same job, but with a network instead of a list. A network knows that cake and pie are similar. That is why it can also go on with sentences that nobody has ever written.

```text
after "the":    stew 9%, cake 9%, oven 9%, pie 9%
after "into":   big 37%, thin 33%, small 30%
after "wooden": spoon 100%
```

## Everything the demo prints

```text
The cookbook
  take the stew out of a big pot and let it rest for five minutes
  serve the sauce with warm bread while it is thick
  stir the rice with a big spoon and add sugar
  150 sentences to read, and 50 that it never gets to see

Counting
  after "the":    stew 9%, cake 9%, oven 9%, pie 9%
  after "into":   big 37%, thin 33%, small 30%
  after "wooden": spoon 100%

Writing
  always the most likely word: stir the stew with a big spoon and add a big spoon and add a big spoon and add a big spoon and add a big spoon and add a
  with a little chance: take the stew out of the bread while it rest for twenty minutes
  with a little chance: cook the rice with a little water
  with a little chance: serve the apples into thin pieces

Looking further back
  1 word  back: take the oven until it rest for two minutes
  2 words back: take the omelette out of the oven and let it rest for five minutes
  4 words back: take the omelette out of a small pan and let it rest for twenty minutes

The price of a long memory
  0 back: has an idea in 100% of the places, first guess right in  9%,   68 entries
  1 back: has an idea in 100% of the places, first guess right in 65%,  148 entries
  2 back: has an idea in 100% of the places, first guess right in 71%,  268 entries
  4 back: has an idea in  92% of the places, first guess right in 64%,  523 entries
  8 back: has an idea in  77% of the places, first guess right in 52%,  817 entries

Warm and cold
  warmth 0.2: takes the favourite "stew" in 204 of 1000 cases
  warmth 1.0: takes the favourite "stew" in 104 of 1000 cases
  warmth 5.0: takes the favourite "stew" in  74 of 1000 cases
```

[Back to the project](../README.md)
