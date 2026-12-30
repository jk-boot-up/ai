# Embedding Search: the story

**Something warm for a cold evening, you say. No recipe contains these words. Still, every cook knows at once what you mean.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Something warm for a cold evening

![the same thing, in quite different words](images/something-warm-for-a-cold-evening.svg)

*the same thing, in quite different words*

It is raining, you come home, and you say: I would like something warm for a cold evening. Anybody in the kitchen knows what you mean. They will make you a soup. Now you put the same question to a computer. It has eighteen recipes. One of them says, lentils, carrots, leek, simmer. The word warm is not in it, and neither is evening. No one writes into a recipe that it is good for rainy days. So how is a computer supposed to know that these two belong together?

```text
18 recipes, for example lentil pot: lentils carrots leek simmer
the question: something warm for a cold evening
```

## The old way finds nothing

![letters know nothing about winter](images/the-old-way-finds-nothing.svg)

*letters know nothing about winter*

First, we try the old way. The computer compares the words of the question with the words of each recipe, and counts how many they share. The result is zero. Not a single recipe fits. We try seventeen more questions. A treat for my birthday party. Quick, because the kids are hungry. Every time, it is zero. This is not because the computer is slow, or because recipes are missing. It simply looks at letters, and letters know nothing about hunger, or about winter. You know this from shops on the internet. You have to guess the word that the shop uses.

```text
recipes that share a word with it: 0
questions that share a word with any recipe: 0 of 18
```

## Tell me who you go with

![words with the same friends live close together](images/tell-me-who-you-go-with.svg)

*words with the same friends live close together*

So where does a meaning come from? There is an old saying: tell me who you go with, and I will tell you who you are. The same is true of words. Our computer listens to six thousand sentences about food. It counts which words turn up together more often than by chance. Warm is often near broth, and thirsty is often near garden and drink. From these numbers, each word gets a place on a map. Words with the same friends come to live close together. Warm and broth are now neighbours. Warm and ice have nothing to do with each other.

```text
6,000 sentences heard, 110 words, each with 24 numbers
warm and broth: 0.73
warm and ice: 0.00
nearest to thirsty: refreshing, garden, drink
```

## Take whatever lies closest

![one new place, and then compare](images/take-whatever-lies-closest.svg)

*one new place, and then compare*

Now it is easy. A recipe consists of words, and so we take the middle of all their places. That is the place of the recipe. We do the same with the question. Then we look which recipes are closest. Something warm for a cold evening: lentil pot, leek broth, carrot soup. Three soups! Quick, because the kids are hungry: spaghetti and noodles. I am so thirsty: lemonade and juice. The places of the recipes only have to be worked out once. For a new question, one new place is enough, and then we compare.

```text
something warm for a cold evening  -> lentil pot, leek broth, carrot soup
quick because the kids are hungry  -> red spaghetti, garlic noodles, basil sauce
i am so thirsty                    -> lemon ice, mint lemonade, berry juice
```

## Eighteen out of eighteen

![in a tidy kitchen, everything is right](images/eighteen-out-of-eighteen.svg)

*in a tidy kitchen, everything is right*

Was that just luck? We put all eighteen questions to it. Each time, we check whether the first recipe is of the right kind. The search for the same words found nothing at all. The search by meaning gets all eighteen right. That sounds almost too good, and we have to be honest here. Our little kitchen is very tidy, because each word belongs to one kind of dish. In real life, warm can also be a coat, a person, or a colour. That is why real models have read billions of sentences, and look at the whole sentence at once.

```text
by the same words  0 of 18
by meaning         18 of 18
```

## The trap with the small word

![it knows the topic, not the wish](images/the-trap-with-the-small-word.svg)

*it knows the topic, not the wish*

Now a trap. We ask for a cake with chocolate, and get the chocolate cake. Very good. Then we ask for a cake without chocolate. And we get the chocolate cake again! Why? Without is a word that our computer has never met, so it leaves it out. What remains is cake and chocolate. Large models know the word, but even they often stumble here, because the two sentences are about almost the same thing. For somebody with an allergy, that would be dangerous. So a search by meaning tells you what something is about, but not whether you want it or not.

```text
a cake with chocolate      -> chocolate cake
a cake without chocolate   -> chocolate cake
```

## What to remember

![close together means similar](images/what-to-remember.svg)

*close together means similar*

To sum up. People ask in their own words, and a search for letters then finds nothing. Words get their meaning from the company they keep. Those with the same friends live close together on the map. A text gets a place, too, and searching only means taking whatever is closest. But be careful with small words such as without, and with names and numbers. We have built all this by hand, for eighteen recipes. The next step is a finished model that has read far more than we could ever tell it.

```text
6,000 sentences heard, 110 words, each with 24 numbers
warm and broth: 0.73
warm and ice: 0.00
nearest to thirsty: refreshing, garden, drink
```

## Everything the demo prints

```text
A kitchen full of recipes
  18 recipes, for example lentil pot: lentils carrots leek simmer
  the question: something warm for a cold evening

Searching for words
  recipes that share a word with it: 0
  questions that share a word with any recipe: 0 of 18

Words get places
  6,000 sentences heard, 110 words, each with 24 numbers
  warm and broth: 0.73
  warm and ice: 0.00
  nearest to thirsty: refreshing, garden, drink

Searching by meaning
  something warm for a cold evening  -> lentil pot, leek broth, carrot soup
  quick because the kids are hungry  -> red spaghetti, garlic noodles, basil sauce
  i am so thirsty                    -> lemon ice, mint lemonade, berry juice

How often is it right
  by the same words  0 of 18
  by meaning         18 of 18

A small word is overlooked
  a cake with chocolate      -> chocolate cake
  a cake without chocolate   -> chocolate cake
```

[Back to the project](../README.md)
