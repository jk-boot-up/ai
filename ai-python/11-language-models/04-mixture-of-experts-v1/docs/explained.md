# Mixture of Experts: the story

**In a hospital, nobody sees all the doctors at once. At the door, somebody decides who is the right one.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Who should answer?

![you do not ask the whole hospital](images/who-should-answer.svg)

*you do not ask the whole hospital*

If your tooth hurts, you go to a dentist. You do not ask all the doctors in the hospital at the same time and then take the average. That would be expensive, and the answer would be strange. But that is just what an ordinary network does. For every question, all of its weights have to work, whether it is about poems or about chemistry. We take a small world with eight topics, and in each one, another rule holds. Whoever always guesses the average is off by three and a half. Can it be done better, without asking everybody?

```text
4,000 questions; always guessing the average is off by 3.45
```

## One for everything

![a compromise that is wrong everywhere](images/one-for-everything.svg)

*a compromise that is wrong everywhere*

First, a single expert has to do everything alone. It tries hard, but it is off by more than three, and that is hardly better than guessing. Why? It has one simple rule. In one topic, a large number means a lot, and in another one, the opposite is true. So it finds a compromise that is wrong everywhere. You may know people who have an opinion on everything. We could give this expert many more weights, of course. But then all of them would have to work for every single question. We would rather have several specialists, each with a simple rule.

```text
one single expert: off by 3.07
```

## Eight experts and a doorman

![eight times better, and only two are working](images/eight-experts-and-a-doorman.svg)

*eight times better, and only two are working*

So we build a house with eight experts, and a doorman stands at the entrance. He looks at each question briefly, and sends it to the two who fit best. Their answers are mixed: the one who fits better counts more. All of them begin as beginners, including the doorman. If an answer was good, the expert learns from it, and the doorman remembers whom he should ask next time. In the end, the house is off by only zero point four. That is eight times better than one alone. And each time, only two of eight had to work.

```text
before 3.98, after 0.38; two of eight are asked each time
```

## Who is asked for what?

![each has found a field of its own](images/who-is-asked-for-what.svg)

*each has found a field of its own*

Did we assign the topics? No, not at all. We look into the doorman's book. For the first topic, he goes to expert E with seventy-eight percent. For the second, to D with ninety. For the third, to F with ninety-four. So most of them have found a field of their own. Some topics are shared by two. Nobody told them to do that. At first, somebody was a tiny bit better at something by chance. So they were asked more often, learned more, and got even better. That is how specialists come about, among people as well.

```text
topic       A    B    C    D    E    F    G    H
0           .  22%    .    .  78%    .    .    .
1          1%   3%   4%  90%    .    .   1%   1%
2           .    .   6%    .    .  94%    .    .
3          3%    .  79%   1%    .    .    .  18%
4          3%  80%    .  11%    .    .   2%   3%
5          1%    .    .   3%  21%    .    .  75%
6         55%   4%    .    .    .    .  40%    .
7         12%   2%  37%   5%    .    .  44%    .
```

## A lazy doorman

![newcomers have to get a chance, too](images/a-lazy-doorman.svg)

*newcomers have to get a chance, too*

But this can also go wrong. If somebody is good at the beginning, the doorman always goes to them. They learn more and more, and the others sit in their rooms, and never learn anything. Without supervision, on average only about six of eight experts have any work. So we tell the doorman off if he sends everybody to the same ones. After that, all eight are busy, and the house makes fewer mistakes: zero point four, in place of a good half. A good boss makes sure that newcomers get a chance, too. In the end, everybody gains from it.

```text
nobody tells him off  5.8 of 8 experts have work, off by 0.54
he has to be fair     8.0 of 8 experts have work, off by 0.39
```

## What does it cost?

![it saves work, but not space](images/what-does-it-cost.svg)

*it saves work, but not space*

What have we gained, and what does it cost? For one question, only two experts and the doorman have to work. The others rest. If you add a hundred more experts, the house knows more, but an answer costs almost the same. That is the great advantage. There is a catch, though. All the experts have to be in the house, because you never know who will be asked next. So the memory has to be large, even if most of it is resting. It saves work, but not space. For a small computer, that is bad news.

```text
weights in the house: 112; used for one question: 70
```

## What to remember

![only the right ones have to work](images/what-to-remember.svg)

*only the right ones have to work*

To sum up. Not everybody has to work on every question. A doorman looks at it, and sends it to the few who fit. In the training, both learn at the same time: the experts their fields, and the doorman whom to ask. Make sure that he is fair, or a few do everything, and the rest are idle. So a model can know very much, and still answer quickly. But all the experts have to be kept in memory. In the next project, we build this house into a transformer, where a new expert may be asked for every word.

```text
before 3.98, after 0.38; two of eight are asked each time
```

## Everything the demo prints

```text
Eight topics
  4,000 questions; always guessing the average is off by 3.45

One for everything
  one single expert: off by 3.07

Eight experts, and a doorman
  before 3.98, after 0.38; two of eight are asked each time

Who is asked for what
  topic       A    B    C    D    E    F    G    H
  0           .  22%    .    .  78%    .    .    .
  1          1%   3%   4%  90%    .    .   1%   1%
  2           .    .   6%    .    .  94%    .    .
  3          3%    .  79%   1%    .    .    .  18%
  4          3%  80%    .  11%    .    .   2%   3%
  5          1%    .    .   3%  21%    .    .  75%
  6         55%   4%    .    .    .    .  40%    .
  7         12%   2%  37%   5%    .    .  44%    .

A lazy doorman
  nobody tells him off  5.8 of 8 experts have work, off by 0.54
  he has to be fair     8.0 of 8 experts have work, off by 0.39

The price
  weights in the house: 112; used for one question: 70
```

[Back to the project](../README.md)
