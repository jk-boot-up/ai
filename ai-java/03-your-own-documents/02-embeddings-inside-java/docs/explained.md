# Embeddings inside Java: the story

**The search by meaning works on a boat, without internet, without a key and without a second program. The model is simply in a jar.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A cookbook on a boat

![one program instead of two](images/a-cookbook-on-a-boat.svg)

*one program instead of two*

A friend is sailing across the sea, and would like to take your cookbook along. There is no internet out there. And a second program, only for the search, is something that nobody wants to look after on a boat. Until now, our map of meanings came from such a second program. Do we really need it? The model behind it is small. It has forty-five megabytes, about as much as ten photos. So why not put it straight into the Java program? That works, and it is easier than you would think.

```text
soup is a list of 384 numbers: -0.112, -0.000, 0.007 ...
```

## A dependency like any other

![the model has only moved house](images/a-dependency-like-any-other.svg)

*the model has only moved house*

You add a line to your build file, as for any other library. Then you write: new model. That is all. No address, no key, no waiting for somebody else. Inside the library is the trained model, as a file. And with it comes a runtime, a small machine that can calculate such files. The format is called Onyx, and many languages understand it. We ask for the place of soup. It has the same three hundred and eighty-four numbers as before. No wonder, because it is the same model. It has only moved house.

```text
soup is a list of 384 numbers: -0.112, -0.000, 0.007 ...
```

## The cookbook notices nothing

![the search does not ask where the model lives](images/the-cookbook-notices-nothing.svg)

*the search does not ask where the model lives*

And the cookbook? It does not notice any of this. It only knows a Java interface that says: give me the place of this text. Whether the answer comes from a file, from the program next door, or from the other end of the world is all the same to it. The results are equal, down to the last digit that we print. The curry for India, the trout for seafood, the iced melon for a hot day. That is why interfaces are worth so much with AI. You can begin at home, and move later, or the other way round.

```text
something spicy from India       Vegetable curry 0.58, Tomato salad 0.43
a dessert for a birthday         Chocolate cake 0.59, Pancakes 0.44
seafood                          Grilled trout 0.54, Beef stew 0.41
it is so hot today               Iced melon 0.24, Lentil soup 0.20
```

## Many guests at once

![one model for everybody](images/many-guests-at-once.svg)

*one model for everybody*

In the harbour, forty guests come on board, and all of them want something. Do they need forty models? No, one is enough. It only reads its numbers, and never changes them. So many threads can use it at the same time. We test that. Forty wishes, one after another, and then all at once. The places on the map are the same. Only one thing you should never do: make a new model for each wish. Loading it takes much longer than calculating. Make it once at the start, and share it with everybody.

```text
40 wishes, one after another and all at once: the same places
```

## It only speaks English

![it does not complain, it only guesses](images/it-only-speaks-english.svg)

*it does not complain, it only guesses*

A Spanish sailor types the word for fish and seafood, in Spanish. And gets a tomato salad. A German one gets pancakes. What happened? The numbers show it: zero point one three, and zero point zero seven. That is practically nothing. The model has only guessed. It learned from English sentences, and other languages are mostly noise to it. It does not complain, and that is the dangerous thing. So if your users speak several languages, take a model that has learned several. And test it in every one of them.

```text
seafood                          Grilled trout 0.54
pescado y marisco                Tomato salad 0.13
Fisch und Meeresfrüchte          Pancakes 0.07
```

## What does it cost?

![a little more weight, a lot less trouble](images/what-does-it-cost.svg)

*a little more weight, a lot less trouble*

Nothing is free, and this has a price as well. Your program becomes about one hundred and seventy megabytes bigger, mostly because of the runtime. When it runs, it takes about six hundred megabytes of memory, and it needs a moment to load the model. And it calculates with the processor, so for millions of texts, a graphics card would be faster. On the other hand, you save a lot. No second program, no network, no bill, and nobody else ever sees the texts. For tests, too, it is wonderful. They simply run, on every computer, and always give the same result.

```text
soup is a list of 384 numbers: -0.112, -0.000, 0.007 ...
```

## What to remember

![the shortest way is into your own program](images/what-to-remember.svg)

*the shortest way is into your own program*

To sum up. Small models can live inside a Java program. You add a library, make the model once, and share it with all threads. There is no address, no key, and no second program. The search stays the same, because it only knows an interface. In return, your program becomes larger. And look at the language. This model knows English, and only guesses with others. Large language models remain outside, because they are too big. But for the map of meanings, the shortest way is often the best one: straight into your own program.

```text
something spicy from India       Vegetable curry 0.58, Tomato salad 0.43
a dessert for a birthday         Chocolate cake 0.59, Pancakes 0.44
seafood                          Grilled trout 0.54, Beef stew 0.41
it is so hot today               Iced melon 0.24, Lentil soup 0.20
```

## Everything the demo prints

```text
A model inside a jar
  soup is a list of 384 numbers: -0.112, -0.000, 0.007 ...

The same search
  something spicy from India       Vegetable curry 0.58, Tomato salad 0.43
  a dessert for a birthday         Chocolate cake 0.59, Pancakes 0.44
  seafood                          Grilled trout 0.54, Beef stew 0.41
  it is so hot today               Iced melon 0.24, Lentil soup 0.20

Another language
  seafood                          Grilled trout 0.54
  pescado y marisco                Tomato salad 0.13
  Fisch und Meeresfrüchte          Pancakes 0.07

Many guests at once
  40 wishes, one after another and all at once: the same places
```

[Back to the project](../README.md)
