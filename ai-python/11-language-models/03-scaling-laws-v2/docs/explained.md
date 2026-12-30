# Scaling Laws for Language Models: the story

**Nine small models read a real text. With their surprise, you can predict how a longer training will end.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The same text for everybody

![the same text, and the same exam](images/the-same-text-for-everybody.svg)

*the same text, and the same exam*

Now it gets serious. There is no more toy world, but a real text, the manual of Python, with almost half a million letters. The models are very simple. They look at the last sixteen letters, and guess the next one. We want to know what helps them more: more weights, or more reading. For a fair comparison, everybody gets the same text and the same exam. The exam is a part of the book that none of them has ever seen. And we measure the surprise, because the smaller it is, the better they can guess.

```text
492,875 letters, 113 different ones; 40,000 are kept secret
```

## Nine models

![more helps, in both directions](images/nine-models.svg)

*more helps, in both directions*

We train nine models: three sizes, and each of them reads a little, a medium amount, or a lot. The smallest one that reads little has a surprise of two point nine. The largest one that reads a lot has one point five. And in between, everything is beautifully in order. In each row, more reading helps. In each column, more weights help. There is not a single exception. This order is what is so astonishing about language models. Usually, more is not simply better in the world. Here, it is so, and very regularly.

```text
surprise             38,400 read     153,600 read     614,400 read
  8,113 weights             2.92             2.45             2.13
 29,761 weights             2.67             2.13             1.77
162,433 weights             2.44             1.84             1.52
```

## Look into the future

![known before it was paid for](images/look-into-the-future.svg)

*known before it was paid for*

Can we predict the best one? We pretend that we have only seen the first two trainings of the largest model. From these, we make a rule. There is one part that never goes away, because no text can be guessed completely. The rest shrinks by the same share with each doubling. For the long training, the rule says one point four nine. Then we look: it is one point five two. That is very close! Large companies do exactly this. They know roughly how good a model will be before they have paid for it.

```text
from the first two of the largest model: surprise = 1.0 + 87 / letters^0.39
for 614,400 letters, the rule says 1.49, and it really is 1.52
```

## The same amount of work

![large and hardly read is a bad purchase](images/the-same-amount-of-work.svg)

*large and hardly read is a bad purchase*

Now the question about the money. Three models with about the same amount of work: small and well-read, medium, or large and hardly read. The large one is clearly the worst, although it even had a little more to spend. The small and the medium one are equally good. So a large model that has read little is a bad purchase. With such a small budget, it is not worth it. If the budget were ten times larger, the medium one would probably be too small. The best size always depends on what you can afford.

```text
  8,113 weights, 614,400 letters: work   5.0 billion, surprise 2.13
 29,761 weights, 153,600 letters: work   4.6 billion, surprise 2.13
162,433 weights,  38,400 letters: work   6.2 billion, surprise 2.44
```

## A rule of thumb

![about twenty pieces for each weight](images/a-rule-of-thumb.svg)

*about twenty pieces for each weight*

From very many such measurements, a rule of thumb has come about: for each weight, about twenty pieces of text. Our largest model would then need three million pieces. The book does not even have that many. For a model with one billion weights, it would be twenty billion. And for a large one, over a thousand billion. Slowly, that becomes a problem, because there is not an endless amount of good text in the world. So today, many people read more than the rule says, with smaller models. They cost less later, when millions of people use them.

```text
a rule of thumb: twenty pieces of text for each weight
this one            162,433 weights ->          3,248,660 pieces
a small one   1,000,000,000 weights ->     20,000,000,000 pieces
a large one  70,000,000,000 weights ->  1,400,000,000,000 pieces
```

## What to remember

![first measure, then spend the money](images/what-to-remember.svg)

*first measure, then spend the money*

To sum up. Real language models, too, get better in a very regular way, with more weights and with more reading. From small trainings, you can predict how a large one will end. Something always remains, because text is never completely predictable. With the same amount of work, a large model with little reading is the worst choice. And as a rule of thumb, each weight needs about twenty pieces. But there is one more way to make a model larger, without making each answer more expensive. You only have to ask the right ones.

```text
surprise             38,400 read     153,600 read     614,400 read
  8,113 weights             2.92             2.45             2.13
 29,761 weights             2.67             2.13             1.77
162,433 weights             2.44             1.84             1.52
```

## Everything the demo prints

```text
The same text for everybody
  492,875 letters, 113 different ones; 40,000 are kept secret

Sizes and reading
  surprise             38,400 read     153,600 read     614,400 read
    8,113 weights             2.92             2.45             2.13
   29,761 weights             2.67             2.13             1.77
  162,433 weights             2.44             1.84             1.52

A rule for reading
  from the first two of the largest model: surprise = 1.0 + 87 / letters^0.39
  for 614,400 letters, the rule says 1.49, and it really is 1.52

The same amount of work
    8,113 weights, 614,400 letters: work   5.0 billion, surprise 2.13
   29,761 weights, 153,600 letters: work   4.6 billion, surprise 2.13
  162,433 weights,  38,400 letters: work   6.2 billion, surprise 2.44

What people do with it
  a rule of thumb: twenty pieces of text for each weight
  this one            162,433 weights ->          3,248,660 pieces
  a small one   1,000,000,000 weights ->     20,000,000,000 pieces
  a large one  70,000,000,000 weights ->  1,400,000,000,000 pieces
```

[Back to the project](../README.md)
