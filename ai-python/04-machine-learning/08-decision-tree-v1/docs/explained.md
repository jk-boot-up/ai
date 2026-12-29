# Decision Tree: the story

**Should we play tennis today? A short list of questions, found by the computer in fourteen old days.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Do we play today?

![the beginning of the list](images/do-we-play-today.svg)

*the beginning of the list*

Two friends like to play tennis, but not on every day. For two weeks, they have written down how the sky was, whether it was hot, whether the air was humid, how strong the wind was, and whether they played. On nine of fourteen days they did. Now a new day begins, and one of them asks: do we play? They could look for a day that was exactly the same. But perhaps there was none. Is there a simple rule hidden in the list? Something like: ask about the sky, and then about the wind?

```text
sunny, hot, humid, weak: no
sunny, hot, humid, strong: no
cloudy, hot, humid, weak: yes
they played on 9 of 14 days, disorder 0.94
```

## The best question

![the sky clears up the most](images/the-best-question.svg)

*the sky clears up the most*

Remember the guessing game with the animals. A good question clears up as much as possible. In the beginning, everything is mixed: nine times yes, five times no. If we ask about the heat, the groups are almost as mixed as before. That is a bad question. If we ask about the sky, something happens. On all cloudy days, they played, without exception. That group is perfectly clear. We measure for each question how much disorder it removes. The sky wins with zero point two five. The air comes next, and the heat is almost worthless.

```text
sky   0.25
heat  0.03
air   0.15
wind  0.05
```

## And again, for each group

![the computer has found these questions itself](images/and-again-for-each-group.svg)

*the computer has found these questions itself*

So the first question is: how is the sky? If it is cloudy, we are done: they play. If it is sunny, the group is still mixed. So we play the same game again, only with the sunny days. Now the air is the best question. Dry means play, and humid means stay at home. On rainy days, it is the wind that decides. Weak means play, strong means stay. More questions are not needed. We draw it as a tree that grows downwards. At the top is the question about the sky, and at the ends of the branches hang the answers.

```text
sky is cloudy: yes
sky is rainy:
  wind is strong: no
  wind is weak: yes
sky is sunny:
  air is dry: yes
  air is humid: no
```

## Follow it with a finger

![sunny, then dry: play](images/follow-it-with-a-finger.svg)

*sunny, then dry: play*

Today it is sunny and hot, the air is dry, and the wind is strong. Do we play? Follow the tree with your finger. The sky is sunny, so take that branch. The air is dry. And there hangs the answer: play! The wind and the heat were never asked about. On a sunny day, they do not matter. That is the beauty of this model. Everybody can follow it, and everybody can object. If your friend says that this makes no sense, you can show exactly where the decision was made.

```text
sunny, hot, dry, strong: yes
right on all fourteen days: True
```

## A tree that grows too far

![two questions are enough](images/a-tree-that-grows-too-far.svg)

*two questions are enough*

Now we give the tree two hundred days, and a few useless facts, such as the colour of a neighbour's car. On some days, the friends simply did not feel like playing, and no fact explains that. If at most two questions are allowed, the tree is right on eighty-nine percent of new days. If we let it grow as far as it likes, it becomes a jungle with fifty-nine leaves. It knows the old days almost by heart, but on new ones it falls to seventy-nine percent. You know this illness by now. The cure for trees is a pair of scissors: allow only a few questions.

```text
at most 1 questions:   3 leaves, known days 62%, new days 64%
at most 2 questions:   7 leaves, known days 90%, new days 89%
at most 3 questions:  19 leaves, known days 90%, new days 86%
at most 7 questions:  59 leaves, known days 98%, new days 79%
```

## What to remember

![ask, split, and ask again](images/what-to-remember.svg)

*ask, split, and ask again*

To sum up. A decision tree is a guessing game that the computer builds itself. It looks for the question that clears up the most, and splits the days into groups. Then it does the same with each group, until the answers are clear. You can read it, check it, and follow it with a finger. But do not let it grow too far, or it learns every accident by heart. One tree is easy to understand, but a bit nervous. What if we asked a whole forest?

```text
sky is cloudy: yes
sky is rainy:
  wind is strong: no
  wind is weak: yes
sky is sunny:
  air is dry: yes
  air is humid: no
```

## Everything the demo prints

```text
Fourteen days
  sunny, hot, humid, weak: no
  sunny, hot, humid, strong: no
  cloudy, hot, humid, weak: yes
  they played on 9 of 14 days, disorder 0.94

Which question clears up the most
  sky   0.25
  heat  0.03
  air   0.15
  wind  0.05

The tree
  sky is cloudy: yes
  sky is rainy:
    wind is strong: no
    wind is weak: yes
  sky is sunny:
    air is dry: yes
    air is humid: no

Today
  sunny, hot, dry, strong: yes
  right on all fourteen days: True

A tree that grows too far
  at most 1 questions:   3 leaves, known days 62%, new days 64%
  at most 2 questions:   7 leaves, known days 90%, new days 89%
  at most 3 questions:  19 leaves, known days 90%, new days 86%
  at most 7 questions:  59 leaves, known days 98%, new days 79%
```

[Back to the project](../README.md)
