# Embedding Search with LangChain4j: the story

**The cookbook gets a store for its map. Now a wish can have real conditions, and nobody gets beef who asked for a dinner without meat.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A shelf for the map

![the same search, with a ready part](images/a-shelf-for-the-map.svg)

*the same search, with a ready part*

Our cookbook already understands wishes. Seafood finds the trout. We wrote that by hand, with a loop and a formula. Now we take a ready part from a library. It is called an embedding store. Think of a shelf. On it stand all the recipes, each one with its place on the map of meanings. You bring a wish, and get back the nearest ones. The results are the same as before: the curry for India, the cake for the birthday. So far, we have only saved some typing. But the shelf can do something that our loop could not.

```text
something spicy from India               Vegetable curry 0.79, Tomato salad 0.72
a dessert for a birthday                 Chocolate cake 0.79, Pancakes 0.72
seafood                                  Grilled trout 0.77, Beef stew 0.70
```

## A note on every recipe

![facts are strict, meaning is a feeling](images/a-note-on-every-recipe.svg)

*facts are strict, meaning is a feeling*

We stick a small note on each recipe. How many minutes does it take? Is there meat in it? These are facts, and nothing that has to be felt. A wish can now have a condition. Something spicy from India finds the vegetable curry, which takes thirty-five minutes. But if it has to be ready in half an hour, the curry is out. No matter how well it fits! Then the tomato salad comes first. That is not very Indian, but it is on the table in ten minutes. The store first looks at the notes, and only then at the map.

```text
something spicy from India               Vegetable curry 0.79, Tomato salad 0.72
... ready in half an hour                Tomato salad 0.72, Iced melon 0.67
dinner without meat                      Beef stew 0.77, Grilled trout 0.69
... with a real condition                Lentil soup 0.67, Tomato salad 0.67
```

## Without really means without

![the condition decides what is allowed](images/without-really-means-without.svg)

*the condition decides what is allowed*

Do you remember the embarrassing moment? Dinner without meat found a beef stew. The map hears the word meat, and overlooks the word without. No better wording helps against that, and no bigger map either. But a note does. We ask for dinner, and set the condition: meat, no. Now the lentil soup comes first, and the beef stew does not even take part. It cannot slip in, however near it is on the map. This is an important division of labour. The map suggests something, and the condition decides what is allowed.

```text
something spicy from India               Vegetable curry 0.79, Tomato salad 0.72
... ready in half an hour                Tomato salad 0.72, Iced melon 0.67
dinner without meat                      Beef stew 0.77, Grilled trout 0.69
... with a real condition                Lentil soup 0.67, Tomato salad 0.67
```

## It is allowed to say nothing

![find the limit with your own texts](images/it-is-allowed-to-say-nothing.svg)

*find the limit with your own texts*

Somebody wants to repair a bicycle again. Without a limit, they are given a chocolate cake. So we tell the store: only show me what fits well enough. Then the bicycle gets an honest answer, namely nothing. And seafood still gets its trout. But be careful with the numbers. This library counts in a different way from our loop. Here, a half already means: nothing in common. The bicycle has zero point five four, and that sounds like quite a lot. It is not. So find your limit by trying it with your own texts, and never copy it from somewhere else.

```text
repair a bicycle, from 0.0               Chocolate cake 0.54
seafood, from 0.0                        Grilled trout 0.77
repair a bicycle, from 0.6               nothing
seafood, from 0.6                        Grilled trout 0.77
```

## Saved for tomorrow

![do the work once, and keep it](images/saved-for-tomorrow.svg)

*do the work once, and keep it*

Putting texts on the map costs time. With eight recipes, nobody notices. With fifty thousand, you do not want to do it again at each start. So the store can be saved in a file, with texts, places and notes. Our eight recipes need thirty-nine kilobytes. The next day, the program reads the file, and is ready at once. Only the wish has to be put on the map. But remember one thing. The file belongs to the model that made it. If you change the model, the map is a different one, and you have to begin again.

```text
8 recipes in 39 kilobytes
seafood, from the saved book             Grilled trout 0.77
```

## And if there are more?

![begin small, and exchange it when you must](images/and-if-there-are-more.svg)

*begin small, and exchange it when you must*

How far does this shelf reach? It stands in the memory of your program, and it compares each wish with every single recipe. For some thousands of texts, that is wonderful. Nothing has to be installed, and it is fast. With millions, it is too slow and too big. Then you take a real database. The nice thing is that databases stand behind the same Java interface. So you exchange the shelf, and your search stays as it is. Begin small, and change when it is really necessary. Many projects never get that far.

```text
something spicy from India               Vegetable curry 0.79, Tomato salad 0.72
a dessert for a birthday                 Chocolate cake 0.79, Pancakes 0.72
seafood                                  Grilled trout 0.77, Beef stew 0.70
```

## What to remember

![strict where it matters, generous with words](images/what-to-remember.svg)

*strict where it matters, generous with words*

To sum up. An embedding store keeps texts, their places on the map, and facts about them. The map finds what is meant. A filter makes sure that conditions are kept, and it does that strictly. So never write without into a wish, make a condition out of it. Set a limit, so that the program may also find nothing, and look for it with your own texts. Save the result, and do the work only once. And start with the small shelf in memory. A database can come later, behind the same interface.

```text
something spicy from India               Vegetable curry 0.79, Tomato salad 0.72
... ready in half an hour                Tomato salad 0.72, Iced melon 0.67
dinner without meat                      Beef stew 0.77, Grilled trout 0.69
... with a real condition                Lentil soup 0.67, Tomato salad 0.67
```

## Everything the demo prints

```text
The same wishes
  something spicy from India               Vegetable curry 0.79, Tomato salad 0.72
  a dessert for a birthday                 Chocolate cake 0.79, Pancakes 0.72
  seafood                                  Grilled trout 0.77, Beef stew 0.70

Wishes with a condition
  something spicy from India               Vegetable curry 0.79, Tomato salad 0.72
  ... ready in half an hour                Tomato salad 0.72, Iced melon 0.67
  dinner without meat                      Beef stew 0.77, Grilled trout 0.69
  ... with a real condition                Lentil soup 0.67, Tomato salad 0.67

Nothing fits
  repair a bicycle, from 0.0               Chocolate cake 0.54
  seafood, from 0.0                        Grilled trout 0.77
  repair a bicycle, from 0.6               nothing
  seafood, from 0.6                        Grilled trout 0.77

Saved for tomorrow
  8 recipes in 39 kilobytes
  seafood, from the saved book             Grilled trout 0.77
```

[Back to the project](../README.md)
