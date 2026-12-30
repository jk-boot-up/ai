# Distillation with PyTorch: the story

**Two pupils read the same sixty stories. One learns them by heart. The other one can invent new ones.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A big writer

![sixty stories are very few](images/a-big-writer.svg)

*sixty stories are very few*

A large model has read three thousand little stories, and can write its own. Ninety-one percent of them are without a mistake. Lea was happy. She laughed all day. Then a duck came along and quacked. It remembers who is who, and that a duck does not bark. Now we need a smaller model, which will later run on a small device. But for its training, only sixty stories are left. That is very little. A child who has only ever heard sixty stories, can it make up new ones? Or will it just repeat them?

```text
107,200 weights, has read 3,000 stories; 91% of its own are without a mistake
lea was happy . she laughed all day . then a duck came along and quacked . lea gave the duck a cake and she was not happy any more .
```

## There is only one word in the book

![one way, or the whole crossroads](images/there-is-only-one-word-in-the-book.svg)

*one way, or the whole crossroads*

Think of the sentence, one day Mia went to the. How does it go on? In the book, it says garden, and so the pupil learns: after this comes garden. But that was pure chance. It could just as well have been the park, or the forest. The teacher knows that. It says: garden twenty-two percent, forest twenty-two, field twenty, park nineteen, town seventeen. So from one single sentence, the pupil learns five possibilities at once. The book shows one way, and the teacher shows the whole crossroads. That is why it can say so much more with the same stories.

```text
one day mia went to the ...: garden 22%, forest 22%, field 20%, park 19%, town 17%
in a book, there is only one of them
```

## Two pupils

![is the teacher of no use, then?](images/two-pupils.svg)

*is the teacher of no use, then?*

Two small models of the same size are trained with the same sixty stories, for the same time. The first one learns from the book. The second one learns from what the teacher thinks at each word. Then both write three hundred stories, and a strict examiner looks for mistakes. The first one: eighty-three percent without a mistake. The second one: only sixty-five. Oh! So is learning from the book better? Is the teacher of no use at all? If we stopped here, we would believe that. But something about it is strange.

```text
each has 16,448 weights, 6.5 times fewer than the teacher
learns from the book      83% of its stories are without a mistake
learns from the teacher   65% of its stories are without a mistake
```

## Learned by heart

![the one recites, the other one writes](images/learned-by-heart.svg)

*the one recites, the other one writes*

We look more closely. Which of these stories are really new, and not simply copied from the book? With the first pupil, only nine percent are left! It has learned the sixty stories by heart, and recites them. Of course there are no mistakes in them. With the second one, sixty-three percent are good and new. It almost never copies. It has understood how such stories are made. So this is how a number can deceive us. We had asked, is it right? But we should also have asked, is it your own?

```text
learns from the book       9% are without a mistake, and not copied from the 60 stories
learns from the teacher   63% are without a mistake, and not copied from the 60 stories
```

## The honest test

![almost as good as the teacher](images/the-honest-test.svg)

*almost as good as the teacher*

There is a test that cannot be passed by learning by heart. We take two hundred stories that nobody has ever read, and measure how surprised the models are at each word. The pupil from the book is at zero point three nine. The one with the teacher is at zero point two one. And the teacher itself is at zero point one nine. So the second pupil has almost caught up with its teacher, although it is more than six times smaller, and has only seen sixty stories. That is what a good teacher can do.

```text
from the book     surprise 0.39
from the teacher  surprise 0.21
(the teacher)     surprise 0.19
```

## What to remember

![understand, and not recite](images/what-to-remember.svg)

*understand, and not recite*

To sum up. A small language model learns more from a large one than from a book, because it gets to know all the possibilities at each word, and not just one. With only a few stories, this makes the difference between reciting and writing. But the difference only came to light when we asked the right question. Good is not enough, it also has to be new. Now, there is another way to make a model small. You leave all of its weights where they are, and write each of them down less exactly. That comes next.

```text
learns from the book       9% are without a mistake, and not copied from the 60 stories
learns from the teacher   63% are without a mistake, and not copied from the 60 stories
```

## Everything the demo prints

```text
A big writer
  107,200 weights, has read 3,000 stories; 91% of its own are without a mistake
  lea was happy . she laughed all day . then a duck came along and quacked . lea gave the duck a cake and she was not happy any more .

What the teacher knows about the next word
  one day mia went to the ...: garden 22%, forest 22%, field 20%, park 19%, town 17%
  in a book, there is only one of them

Two small pupils with the same 60 stories
  each has 16,448 weights, 6.5 times fewer than the teacher
  learns from the book      83% of its stories are without a mistake
  learns from the teacher   65% of its stories are without a mistake

Learned by heart
  learns from the book       9% are without a mistake, and not copied from the 60 stories
  learns from the teacher   63% are without a mistake, and not copied from the 60 stories

Stories that nobody has read
  from the book     surprise 0.39
  from the teacher  surprise 0.21
  (the teacher)     surprise 0.19
```

[Back to the project](../README.md)
