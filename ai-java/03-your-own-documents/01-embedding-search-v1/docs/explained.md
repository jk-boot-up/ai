# Embedding Search: the story

**Somebody wants seafood, and the cookbook only knows a trout. A map of meanings brings the two together, with one call and a little arithmetic.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The cookbook does not understand

![it compares letters, and not meanings](images/the-cookbook-does-not-understand.svg)

*it compares letters, and not meanings*

You have a small cookbook as an app. Somebody types: seafood. And the app says, nothing found. But there is a grilled trout in it! Only, the word seafood does not appear in the recipe. The search compares letters, and it does not know that a trout lives in the water. A dessert for a birthday finds nothing either, in spite of the chocolate cake. And something spicy from India? There it finds pancakes, because they come golden from the pan. The little word from was enough. We need a search that knows what is meant.

```text
something spicy from India               Grilled trout, Pancakes, Vegetable curry
a dessert for a birthday                 nothing
seafood                                  nothing
it is so hot today                       nothing
```

## A map of meanings

![what belongs together lies close together](images/a-map-of-meanings.svg)

*what belongs together lies close together*

Imagine a huge map. It does not show cities, but meanings. Soup lies near stew and salad, and a bicycle is far away. Every text has its place on this map. A small model knows it. It has read very many sentences, and has learned which ones belong together. We send it a text, and it sends back the place. On a normal map, two numbers would be enough. Here, there are three hundred and eighty-four. Nobody can imagine that, but Java does not mind. For Java, it is simply an array of numbers.

```text
soup is a list of 384 numbers: -0.112, -0.000, 0.007 ...
soup and stew     0.47
soup and salad    0.56
soup and bicycle  0.20
```

## Do they point the same way?

![one small loop](images/do-they-point-the-same-way.svg)

*one small loop*

How do we measure whether two texts are near? Imagine that you are standing in the middle of the map, and point at both places, one with each hand. If your arms point the same way, the texts mean something similar. If they stand at a right angle, they have nothing to do with each other. This is called cosine similarity. In Java, it is a small loop. Multiply the numbers in pairs, add everything up, and divide by the lengths. One means the same direction, and zero means a stranger. You could have written that in your first week with Java.

```text
soup is a list of 384 numbers: -0.112, -0.000, 0.007 ...
soup and stew     0.47
soup and salad    0.56
soup and bicycle  0.20
```

## Seafood finds the trout

![other words, and still the right dish](images/seafood-finds-the-trout.svg)

*other words, and still the right dish*

Now we put it together. At the start, all eight recipes are put on the map, in a single call. That has to be done only once. When a wish comes in, only the wish needs a place. Then Java compares it with all the recipes, and sorts them. And look: seafood finds the grilled trout. The birthday gets the chocolate cake. Something spicy from India finds the vegetable curry, though the word India is not in it. And on a hot day, the iced melon comes first. Not one of these recipes contains the words of the wish.

```text
something spicy from India               Vegetable curry 0.58, Tomato salad 0.43
a dessert for a birthday                 Chocolate cake 0.59, Pancakes 0.44
seafood                                  Grilled trout 0.54, Beef stew 0.41
it is so hot today                       Iced melon 0.24, Lentil soup 0.20
```

## Iced melon in winter

![near does not mean suitable](images/iced-melon-in-winter.svg)

*near does not mean suitable*

Before you fall in love with it, let us try to trip it up. Something for a freezing winter evening. The answer is: iced melon! Freezing and frozen lie close together. A person would long for a hot soup. The next one is worse. Dinner without meat brings a beef stew. The map notices that this is about meat, and overlooks the little word without. For somebody who eats no meat, that is annoying. With an allergy, it would be dangerous. So the map shows what a text is about, and not what you want or do not want.

```text
something for a freezing winter evening  Iced melon 0.43
dinner without meat                      Beef stew 0.55
repair a bicycle                         Chocolate cake 0.07
```

## There is always a nearest one

![the nearest one may still be far away](images/there-is-always-a-nearest-one.svg)

*the nearest one may still be far away*

And what happens if somebody wants to repair a bicycle? The cookbook suggests a chocolate cake. That is a nice idea, but no help. The search always finds something, because one recipe is always the nearest. Here, the number gives it away. It is only zero point zero seven, almost nothing. The trout had more than half. So look at the number as well, and say, I have nothing for that. But be careful with fixed limits. The iced melon on the hot day only had zero point two four, and it was exactly right.

```text
something for a freezing winter evening  Iced melon 0.43
dinner without meat                      Beef stew 0.55
repair a bicycle                         Chocolate cake 0.07
```

## What to remember

![compare meanings, not letters](images/what-to-remember.svg)

*compare meanings, not letters*

To sum up. A small model gives every text a place on a map of meanings. What means something similar lies close together. Java compares the directions with one short loop. Put your texts on the map once, and then only each new question. So people find what they mean, even with other words. But the map does not understand, without, and not, and there is always a nearest one. For names, for numbers and for strict conditions, use ordinary code. Together, they are strong. And that is exactly what we do next, with a library.

```text
something spicy from India               Vegetable curry 0.58, Tomato salad 0.43
a dessert for a birthday                 Chocolate cake 0.59, Pancakes 0.44
seafood                                  Grilled trout 0.54, Beef stew 0.41
it is so hot today                       Iced melon 0.24, Lentil soup 0.20
```

## Everything the demo prints

```text
Searching for words
  something spicy from India               Grilled trout, Pancakes, Vegetable curry
  a dessert for a birthday                 nothing
  seafood                                  nothing
  it is so hot today                       nothing

A place on the map
  soup is a list of 384 numbers: -0.112, -0.000, 0.007 ...
  soup and stew     0.47
  soup and salad    0.56
  soup and bicycle  0.20

Searching for meaning
  something spicy from India               Vegetable curry 0.58, Tomato salad 0.43
  a dessert for a birthday                 Chocolate cake 0.59, Pancakes 0.44
  seafood                                  Grilled trout 0.54, Beef stew 0.41
  it is so hot today                       Iced melon 0.24, Lentil soup 0.20

What the map does not understand
  something for a freezing winter evening  Iced melon 0.43
  dinner without meat                      Beef stew 0.55
  repair a bicycle                         Chocolate cake 0.07
```

[Back to the project](../README.md)
