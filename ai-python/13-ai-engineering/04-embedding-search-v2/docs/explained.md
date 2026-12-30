# Embedding Search: the story

**A finished model has read far more than we could ever tell it. It knows that a cold calls for tea. Or does it?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A finished map

![somebody else has already drawn the map](images/a-finished-map.svg)

*somebody else has already drawn the map*

In the version by hand, we told the computer six thousand sentences about food, and it drew a map from them. It was a very small world. Now we take a finished model. It has learned from a huge number of pairs of texts that belong together, for example questions and their answers. We give it twelve recipes, and it gives each of them a place on its map. Each place consists of three hundred and eighty-four numbers. That is about as much as a page of text. The model itself is tiny, smaller than ten photos from your telephone, and it runs on every laptop.

```text
12 recipes, each with 384 numbers, 1,536 bytes for one of them
```

## Bank and bank

![the neighbours decide what a word means](images/bank-and-bank.svg)

*the neighbours decide what a word means*

What can it do that ours could not? It reads whole sentences. Take the word bank. You can sit on the bank of a river, or you can take your money to a bank. In our own map, this word would have had one single place. We compare three sentences. She sat on the bank of the river. They were fishing at the water's edge. The bank raised its interest rates. The first two do not share any important word, and still, they are closer to each other than the two with the same word. The model does not look at the word. It looks at what is meant.

```text
bank of a river, and the water's edge: 0.36
bank of a river, and the bank with money: 0.27
```

## Hungry people

![a rough feeling, and never been hungry](images/hungry-people.svg)

*a rough feeling, and never been hungry*

Now the hungry people come. One of them likes it really spicy. The model suggests the fish curry, although the recipe only talks about chillies and ginger. Very good! The next one has a cold, and wants something that warms them up. The first suggestion is scrambled eggs. Hm. Then lemonade with ice, and only in third place the peppermint tea. Somebody has just got up, and wants to eat something. Fish curry, says the model, and lemonade. And only then the porridge. So it is not magic. It has a rough feeling for what fits, but it has never been hungry.

```text
I have a cold and want something that warms me up
  scrambled eggs 0.40, lemonade 0.40, peppermint tea 0.39
I like it really spicy
  fish curry 0.35, peppermint tea 0.35, tomato salad 0.32
what can I eat right after getting up
  fish curry 0.40, lemonade 0.39, oat porridge 0.33
```

## How often is it right?

![near the top, but not always first](images/how-often-is-it-right.svg)

*near the top, but not always first*

We count. Twelve people ask, and in seven cases, the very first suggestion fits. That is a little more than half. Disappointing? Now we look at the first three suggestions, and not only at the first. Something fitting is among them for all twelve! This is typical of a search by meaning. The right thing is nearly always near the top, but often not at the very top. So do not show people only one result. Or let somebody take a second, closer look at the first few. That is such a good idea that it gets a project of its own.

```text
something fitting among the first 1: 7 of 12
something fitting among the first 3: 12 of 12
  I have a cold and want something that warms me up: scrambled eggs
  a sweet surprise for a birthday party: lemonade
  what can I eat right after getting up: fish curry
  my stomach hurts, what should I drink: lemonade
  a dish for vegans with lots of protein: fish curry
```

## The small word again

![still the chocolate cake](images/the-small-word-again.svg)

*still the chocolate cake*

Do you remember the trap? A cake with chocolate, and a cake without chocolate. Our own map did not know the word without at all. This model knows it. Does that help? For the cake without chocolate, it still suggests the chocolate cake. It is a little less sure, but nothing else comes even close. For the model, both questions are nearly the same, because both are about chocolate and cake. So this is not a childhood disease that goes away with a better model. A map shows what something is about. Whether you want it or not cannot be shown on a map.

```text
a cake with chocolate     -> chocolate cake 0.75, scrambled eggs 0.28
a cake without chocolate  -> chocolate cake 0.66, scrambled eggs 0.30
how alike are these two questions: 0.88
```

## Far away from everything

![something is always the nearest](images/far-away-from-everything.svg)

*something is always the nearest*

What happens if somebody asks something quite different? How do I change a tyre? We only have recipes. But the search always finds something, because something is always the nearest. It suggests porridge. Fortunately, there is a warning sign. The number is very low, zero point one four. For a dessert with fruit, it was zero point five one, and the apple tart was right. So if all the numbers are low, it is better to say: I have nothing for that. Where the limit lies, you have to try out, because every model has its own scale.

```text
a dessert with fruit      -> apple tart, 0.51
how do I change a tyre    -> oat porridge, 0.14
```

## What to remember

![a good map, but not a perfect one](images/what-to-remember.svg)

*a good map, but not a perfect one*

To sum up. A finished model has a map that is far richer than ours. It looks at the whole sentence, and not at single words. It finds fitting things without having to be trained first. But the best result is not always in the first place, so look at the first few. It stumbles over small words such as without. And it always finds something, even if nothing fits, so watch the number. With twelve recipes, we simply compared all of them. With a million, that takes too long, and there is a trick for it that comes next.

```text
bank of a river, and the water's edge: 0.36
bank of a river, and the bank with money: 0.27
```

## Everything the demo prints

```text
A finished map
  12 recipes, each with 384 numbers, 1,536 bytes for one of them

Words in a sentence
  bank of a river, and the water's edge: 0.36
  bank of a river, and the bank with money: 0.27

Hungry people
  I have a cold and want something that warms me up
    scrambled eggs 0.40, lemonade 0.40, peppermint tea 0.39
  I like it really spicy
    fish curry 0.35, peppermint tea 0.35, tomato salad 0.32
  what can I eat right after getting up
    fish curry 0.40, lemonade 0.39, oat porridge 0.33

How often is it right
  something fitting among the first 1: 7 of 12
  something fitting among the first 3: 12 of 12
    I have a cold and want something that warms me up: scrambled eggs
    a sweet surprise for a birthday party: lemonade
    what can I eat right after getting up: fish curry
    my stomach hurts, what should I drink: lemonade
    a dish for vegans with lots of protein: fish curry

The small word again
  a cake with chocolate     -> chocolate cake 0.75, scrambled eggs 0.28
  a cake without chocolate  -> chocolate cake 0.66, scrambled eggs 0.30
  how alike are these two questions: 0.88

Far away from everything
  a dessert with fruit      -> apple tart, 0.51
  how do I change a tyre    -> oat porridge, 0.14
```

[Back to the project](../README.md)
