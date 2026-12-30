# Encoder Model: the story

**The ___ eats bones in the house. Whoever can fill such gaps has understood something about the world.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Fill in the gap

![the text itself is the answer](images/fill-in-the-gap.svg)

*the text itself is the answer*

You surely know such exercises from school. The something eats bones in the house. What is missing? Dog, of course. You needed two things for that. You know our language, and you know something about dogs. Now comes a brilliant idea. If somebody can fill in gaps well, they must have understood quite a lot. So we let a network do only this exercise, thousands of times. We take sentences, cover up a few words, and ask what was there. Nobody has to write any answers, because we know what we have covered up.

```text
in the garden a cat ___ and eats milk   (meows)
it always eats hay and neighs very ___   (softly)
the ___ likes cheese in the barn   (mouse)
```

## From nonsense to dog

![only by filling gaps](images/from-nonsense-to-dog.svg)

*only by filling gaps*

At the beginning, the network suggests loudly, garden and softly, with five percent each. That is pure nonsense. Then it practises, with four hundred handfuls of sentences. In each of them, about every fourth word is covered up. After that, we ask again. Who eats bones? Dog, with ninety-eight percent! Nobody has told it what a dog is. Nobody has told it that there are animals at all. It has only noticed that this word and bones often stand together. From many such small observations, something grows that looks a lot like knowledge.

```text
before: the ___ eats bones -> loudly 5%, garden 5%, softly 5%
after:  the ___ eats bones -> dog 98%, cat 1%
surprise 3.69 -> 0.23
```

## What it has found out

![it thinks of a mouse that is not there](images/what-it-has-found-out.svg)

*it thinks of a mouse that is not there*

Let us test what else it knows. The cow eats, gap, in the barn. Grass, with ninety-four percent. The bird often, gap, softly in the garden. Sings. And now a harder one. It always eats cheese, and, gap, very softly. There is no animal in this sentence at all! But it says: squeaks. It must have thought of a mouse, although there is no mouse there. So it has connected food and sound with each other. We never gave it a table of animals. It has built something like that for itself.

```text
the cow eats ___ in the barn -> grass 94%
the bird often ___ softly in the garden -> sings 97%
it always eats cheese and ___ very softly -> squeaks 97%
```

## Look in both directions

![sometimes the clue comes later](images/look-in-both-directions.svg)

*sometimes the clue comes later*

What is special about this model? It may look to the left and to the right. We compare it with one that may only look to the left. If the animal is covered up, that one is right in only fourteen percent of the cases. The clue, such as the food, comes only later in the sentence! For the food, it is sixty-nine percent. Whoever can look in both directions always gets everything right. If you want to understand a text, you should read it to the end. That sounds obvious, but for a machine it is a decision in the building plan.

```text
                   animal    food   sound
in both directions   100%    100%    100%
only to the left      14%     69%    100%
```

## Honest about what it does not know

![about a third each, and that is right](images/honest-about-what-it-does-not-know.svg)

*about a third each, and that is right*

The cat eats milk in the, gap. Where is it? In the house, in the barn, or in the garden? Nobody can know. And what does the network say? House with thirty-seven percent, barn with thirty-four, and garden with twenty-eight. So it spreads its guesses almost evenly. That is exactly right! It has learned where it can be sure, and where it cannot. A good answer is not always one single word. Sometimes the best answer is: it could be one of these three, and I cannot tell which of them.

```text
the cat eats milk in the ___ -> house 37%, barn 34%, garden 28%
```

## A word with a meaning

![it now knows who is meant](images/a-word-with-a-meaning.svg)

*it now knows who is meant*

And now to the real treasure. We do not care about the gaps at all in the end. We want what the network thinks inside. Take the small word it. It eats bones and barks: here, a dog is meant. In another sentence, it is a cat. The word goes in with the same numbers every time. But it comes out with different ones. If the same animal is meant, they are close together. If not, they are further apart. In all six cases, we find the right one. So the word has taken up the meaning of its sentence.

```text
the word it always goes in as the same 64 numbers, and comes out different
distance if the same animal is meant 1.4, if another one is meant 2.2
so it finds the same animal in another sentence: 6 of 6
```

## What to remember

![fill gaps, and understand along the way](images/what-to-remember.svg)

*fill gaps, and understand along the way*

To sum up. An encoder reads a whole text, in both directions. It learns by filling gaps, and for that, you only need text, and nobody who writes answers. On the way, it finds out what belongs together in the world. The real result is not the filled gap, but the numbers inside, which hold the meaning of each word in its sentence. With them, you can sort and search texts. But an encoder cannot tell you a story. For that, we need a model that only looks back, and always writes one more word.

```text
before: the ___ eats bones -> loudly 5%, garden 5%, softly 5%
after:  the ___ eats bones -> dog 98%, cat 1%
surprise 3.69 -> 0.23
```

## Everything the demo prints

```text
Sentences with gaps
  in the garden a cat ___ and eats milk   (meows)
  it always eats hay and neighs very ___   (softly)
  the ___ likes cheese in the barn   (mouse)

It fills gaps
  before: the ___ eats bones -> loudly 5%, garden 5%, softly 5%
  after:  the ___ eats bones -> dog 98%, cat 1%
  surprise 3.69 -> 0.23

What it has found out
  the cow eats ___ in the barn -> grass 94%
  the bird often ___ softly in the garden -> sings 97%
  it always eats cheese and ___ very softly -> squeaks 97%

Look in both directions
                     animal    food   sound
  in both directions   100%    100%    100%
  only to the left      14%     69%    100%

Sometimes nobody can know
  the cat eats milk in the ___ -> house 37%, barn 34%, garden 28%

The same word, two meanings
  the word it always goes in as the same 64 numbers, and comes out different
  distance if the same animal is meant 1.4, if another one is meant 2.2
  so it finds the same animal in another sentence: 6 of 6
```

[Back to the project](../README.md)
