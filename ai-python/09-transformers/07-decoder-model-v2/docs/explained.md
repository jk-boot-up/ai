# Decoder Model with PyTorch: the story

**Children, animals, moods and places. Everything has to fit together. A strict teacher reads four hundred stories.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## More difficult stories

![many rules, and nobody explains them](images/more-difficult-stories.svg)

*many rules, and nobody explains them*

Tom was tired. He yawned all day. Then a duck came along and quacked. Tom gave the duck a song, and he was not tired any more. The stories are now richer, and there are three different kinds. Many things have to fit together. Tom is a he, and Mia is a she. A duck quacks, and a frog croaks. Whoever is tired yawns. If the story begins in the forest, it does not suddenly go on in the park. None of these rules is written down anywhere. The model has to find all of them by itself in three thousand stories.

```text
one day tom went to the forest . in the forest he met a frog . the frog croaked loudly . he sang a song and the frog went home with tom .
tom was tired . he yawned all day . then a duck came along and quacked . tom gave the duck a song and he was not tired any more .
```

## The plan of the large ones

![the same plan, a million times smaller](images/the-plan-of-the-large-ones.svg)

*the same plan, a million times smaller*

With the library, the plan fits on one page. Words become numbers, and each gets its place. Then come two bricks, with looking and thinking. In the end, each of the seventy-one words gets its points. That makes about one hundred thousand weights. The famous large models have the same plan. But they have more than a million times as many weights. If our model were as large as a grain of rice, a large one would be a whole truckload of rice. Still, if you have understood this one, you have understood the plan.

```text
71 words, 2 bricks, 107,200 weights; a large model has more than a million times as many
```

## Suddenly it works

![a small step, and a big difference](images/suddenly-it-works.svg)

*a small step, and a big difference*

After sixty steps, the surprise is already small, at zero point four five. But of a hundred stories, not a single one is without a mistake! After seven hundred steps, it is zero point one nine. That does not sound like much progress. But now eighty-nine of a hundred stories are perfect. How can that be? A story has about thirty words, and every one of them has to be right. A small weakness at each word adds up to a big one in the end. So do not only look at the numbers. Read what it writes!

```text
after  60 steps: surprise 0.45, 0 of 100 stories without a mistake
after 700 steps: surprise 0.19, 89 of 100 stories without a mistake
```

## Read it for yourself

![it still knows who it is about](images/read-it-for-yourself.svg)

*it still knows who it is about*

Listen to one of its own stories. A duck lived in the field. It quacked every night. Lea could not sleep. She brought the duck a cake. From then on, the duck never quacked again. Everything fits here! The duck quacks, and does not bark. Lea becomes she. And in the end, it is still the same duck. It even has a little bit of humour. The model does not know that, of course. It has never seen a duck, and never been tired. It has only learned very well which word tends to follow after which others.

```text
one day ida went to the park . in the park she met a dog . the dog barked loudly . she read a book and the dog went home with ida .
a duck lived in the field . it quacked every night . lea could not sleep . she brought the duck a cake . from then on the duck never quacked again .
ida was happy . she laughed all day . then a duck came along and quacked . ida gave the duck a letter and she was not happy any more .
```

## What a strict teacher finds

![staying with the same person is the hardest](images/what-a-strict-teacher-finds.svg)

*staying with the same person is the hardest*

Now a strict teacher reads four hundred stories. It is a small program that knows all the rules. Three hundred and seventy-eight are without a mistake. And the others? In twelve of them, the child or the animal suddenly changes. In four, an animal makes the wrong sound. And three times, she and he are mixed up. So it is hardest to stay with the same person over a long time. Large language models know this weakness, too. The longer a text gets, the more easily they lose the thread.

```text
400 stories, 378 without a mistake, 91 were not in the book
2 times: nobody can do that with it
3 times: she and he are mixed up
2 times: the mood does not fit
12 times: the people or the animals change
2 times: the place changes
4 times: the wrong sound
```

## It remembers

![it believes what its books say](images/it-remembers.svg)

*it believes what its books say*

How does it know that Mia is a she? We ask: Mia was sad, full stop. What comes now? She, with one hundred percent. And for Tom, he. Then a longer one. One day Lea went to the park. In the park she met a frog. The frog. It says: croaked. It has looked back, found the frog, and fetched its sound from memory. Looking finds, and thinking knows. But be careful. In its book, Mia was always a she. So it takes that for a law of nature. A model believes whatever its books say.

```text
mia was sad . ... she 100%
tom was sad . ... he 100%
one day lea went to the park . in the park she met a frog . the frog ... croaked 100%
```

## What to remember

![let it write a lot, and count](images/what-to-remember.svg)

*let it write a lot, and count*

To sum up. A language model consists of words with places, a tower of bricks, and points for every next word. It learns by guessing the next word, thousands of times. The surprise alone does not tell you how good it is. Let it write a lot, and count the mistakes by clear rules. It makes up new stories, but sometimes loses the thread. And it believes everything that was in its books. Until now, it simply threw a dice for each word. But you can choose more cleverly than that. This is what the next project is about.

```text
71 words, 2 bricks, 107,200 weights; a large model has more than a million times as many
```

## Everything the demo prints

```text
Three kinds of stories
  one day tom went to the forest . in the forest he met a frog . the frog croaked loudly . he sang a song and the frog went home with tom .
  tom was tired . he yawned all day . then a duck came along and quacked . tom gave the duck a song and he was not tired any more .

The building plan
  71 words, 2 bricks, 107,200 weights; a large model has more than a million times as many

It learns
  after  60 steps: surprise 0.45, 0 of 100 stories without a mistake
  after 700 steps: surprise 0.19, 89 of 100 stories without a mistake

It writes
  one day ida went to the park . in the park she met a dog . the dog barked loudly . she read a book and the dog went home with ida .
  a duck lived in the field . it quacked every night . lea could not sleep . she brought the duck a cake . from then on the duck never quacked again .
  ida was happy . she laughed all day . then a duck came along and quacked . ida gave the duck a letter and she was not happy any more .

What a strict teacher finds
  400 stories, 378 without a mistake, 91 were not in the book
  2 times: nobody can do that with it
  3 times: she and he are mixed up
  2 times: the mood does not fit
  12 times: the people or the animals change
  2 times: the place changes
  4 times: the wrong sound

It remembers
  mia was sad . ... she 100%
  tom was sad . ... he 100%
  one day lea went to the park . in the park she met a frog . the frog ... croaked 100%
```

[Back to the project](../README.md)
