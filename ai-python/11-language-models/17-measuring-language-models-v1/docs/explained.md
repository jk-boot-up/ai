# Measuring Language Models: the story

**Eighty percent right! Is that good? It depends on how much was luck, how many questions there were, and whether the exam was in the textbook.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## What counts as right?

![first tidy up, and then compare](images/what-counts-as-right.svg)

*first tidy up, and then compare*

The question is: what is the capital of France? One model says, Paris. The next one says, it is Paris. Another one writes it in small letters, and one says, Lyon. Which of them are right? A machine that compares letter by letter accepts only one of five answers. That is unfair, of course. So we tidy up first. Capital letters, full stops and small words do not count. Now four of five are right, and only Lyon is wrong. It sounds simple, but with real exams, a careless rule has already turned good models into bad ones.

```text
letter by letter: 1 of 5 right, after tidying up: 4 of 5
a long answer: 86% of the words fit
```

## How much of it is luck?

![what would a monkey get?](images/how-much-of-it-is-luck.svg)

*what would a monkey get?*

Often, there are four answers to choose from. Then somebody who has no idea and only guesses is right in twenty-five percent of the cases. So twenty-five percent means: knows nothing at all. We should take that into account. Forty percent right sounds quite good. Without luck, there are only twenty percent left. Eighty-five percent becomes eighty. So whenever you hear a percentage, ask first: what would a monkey get in this exam? If you do not know that, the number does not tell you anything.

```text
25% right with four choices each: 0% without luck
40% right with four choices each: 20% without luck
85% right with four choices each: 80% without luck
```

## How sure are we?

![few questions, and much fog](images/how-sure-are-we.svg)

*few questions, and much fog*

A model gets eighty percent. With how many questions? If there were only twenty, its real ability may lie anywhere between fifty-eight and ninety-two percent. That can be anything from mediocre to excellent! With two hundred questions, it lies between seventy-four and eighty-five. With two thousand, between seventy-eight and eighty-two. So the more questions there are, the sharper the picture. Now two models: one has eighty-two percent, the other one seventy-four, with fifty questions. Is the first one better? Probably, but if the questions had been different, it would have lost in one of six exams.

```text
80% of    20 questions: the real ability lies between 58% and 92%
80% of   200 questions: the real ability lies between 74% and 85%
80% of 2,000 questions: the real ability lies between 78% and 82%
```

## The exam was in the textbook

![it did not know more, it only remembered](images/the-exam-was-in-the-textbook.svg)

*it did not know more, it only remembered*

Two models take an exam. The first one gets sixty-six percent, and the second one seventy. So the second one is better? We give both a new exam that is just as hard, but that nobody has ever seen before. The first one gets sixty-eight, so about the same as before. But the second one falls to fifty-one! What has happened? It had read a good part of the questions before, together with the answers. It did not know more, it only remembered. The real exams are on the internet, and so are the training texts. So keep a few questions of your own, and never publish them.

```text
honest:  66% in the known exam, 68% in a new one
cheater: 70% in the known exam, 51% in a new one
```

## People compare

![like in chess](images/people-compare.svg)

*like in chess*

For many things, there is no right answer. Which poem is more beautiful? So we ask people. They see two answers, do not know who wrote them, and choose the better one. From many such games, we work out points for each model, as in chess. After thirty games, the order is already right, but the points are still far off. After three thousand, they match the real strength almost exactly. Here, we know this strength, because we have set it ourselves. In this way, we can check the method. A famous ranking of language models works just like that.

```text
after    30 comparisons: big 1187, middle 939, small 875
after 3,000 comparisons: big 1124, middle 997, small 878
really:                  big 1120, middle 1000, small 880
```

## A judge with a soft spot

![whoever comes first has an advantage](images/a-judge-with-a-soft-spot.svg)

*whoever comes first has an advantage*

But judges are only human, and even when the judge is another language model, it has weaknesses. Many of them simply prefer what they read first. We let two equally good models compete. If the first one always comes first, it wins sixty-nine percent of the games, although it is not better at all. The remedy is very simple. Dice decide who comes first. Then it wins fifty-one percent, and that is a draw, as it should be. There are more such soft spots: judges like long answers, and they like answers that sound like themselves.

```text
two equally good models: if A always comes first, A wins 69%
if the order is decided by dice, A wins 51%
```

## What to remember

![always ask how a mark came about](images/what-to-remember.svg)

*always ask how a mark came about*

To sum up. A mark is only worth something if you know how it came about. What counted as right? What would a monkey get? How many questions were there? And was the exam in the textbook? If there is no right answer, people compare, and dice decide who comes first. With these few questions, you will see through most of the great announcements. Now we have practised with models that we made up. In the next project, three real small language models have to go into the exam.

```text
80% of    20 questions: the real ability lies between 58% and 92%
80% of   200 questions: the real ability lies between 74% and 85%
80% of 2,000 questions: the real ability lies between 78% and 82%
```

## Everything the demo prints

```text
What counts as right
  letter by letter: 1 of 5 right, after tidying up: 4 of 5
  a long answer: 86% of the words fit

Luck
  25% right with four choices each: 0% without luck
  40% right with four choices each: 20% without luck
  85% right with four choices each: 80% without luck

How sure are we
  80% of    20 questions: the real ability lies between 58% and 92%
  80% of   200 questions: the real ability lies between 74% and 85%
  80% of 2,000 questions: the real ability lies between 78% and 82%

Is the new one better
     50 questions: old 74.0%, new 82.0%; the new one would win in 83% of all exams
  1,000 questions: old 68.3%, new 74.1%; the new one would win in 100% of all exams

The exam was in the textbook
  honest:  66% in the known exam, 68% in a new one
  cheater: 70% in the known exam, 51% in a new one

People compare
  after    30 comparisons: big 1187, middle 939, small 875
  after 3,000 comparisons: big 1124, middle 997, small 878
  really:                  big 1120, middle 1000, small 880

A judge with a soft spot
  two equally good models: if A always comes first, A wins 69%
  if the order is decided by dice, A wins 51%
```

[Back to the project](../README.md)
