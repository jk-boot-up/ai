# Reasoning Models: the story

**Nobody told it to think. It only got a point for every right result. After a short while, it always made notes.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Quick, what is the result?

![with notes, each step is tiny](images/quick-what-is-the-result.svg)

*with notes, each step is tiny*

Three plus four plus one plus six plus seven plus two. What is the last digit? You will hardly shout out the answer at once. You add up one after the other: seven, eight, four, one, three. So it is three. Now, a language model writes one word after the other, and for each word, it has the same small amount of time to think. If the first word has to be the answer already, it has to do everything at once. But if it may write notes first, it gets more time, and on each note, it only has to do one tiny step.

```text
at once:    3 4 1 6 7 2 = so 3
with notes: 3 4 1 6 7 2 = 7 8 4 1 3 so 3
```

## Two pupils

![just as clever, but with a piece of paper](images/two-pupils.svg)

*just as clever, but with a piece of paper*

We train two small models that are exactly alike. The first one sees exercises in which only the result is given. The second one sees the same with all the notes. Both practise for the same time. Then comes the exam. The first one is right in fourteen percent of the cases. That is little more than guessing, because there are only ten digits. The second one is right in ninety-eight percent! It is not cleverer than the other one. It has the same number of weights. It has only been allowed to write down what it thinks on the way.

```text
answers at once   14% right after the same number of exercises
makes notes       98% right after the same number of exercises
```

## A pupil with mixed habits

![it does not know which habit is better](images/a-pupil-with-mixed-habits.svg)

*it does not know which habit is better*

Now for the exciting part. A third pupil has read everything mixed up. Sometimes there were notes in the exercises, and sometimes only the result. And in some of the notes, there were even mistakes. It is just like that on the internet. What does this pupil do? In more than half of the cases, it blurts out the result at once, and in the rest, it makes notes. All in all, only a third is right. It has both habits, but it does not know that one of them is much better. Should we tell it, do please make notes?

```text
34% right; it makes notes in 37% of the cases
```

## Only the result counts

![it has discovered thinking by itself](images/only-the-result-counts.svg)

*it has discovered thinking by itself*

No, we do not tell it anything. We do something else. Each question is answered eight times, and we only look at the result. Right: one point. Wrong: nothing. Whatever was better than the average of the eight becomes a little likelier. That is all. And then something wonderful happens. In the first rounds, sixty-six percent are right. In the next ones, ninety-two. In the end, it is ninety-eight. And do you know what it does? It makes notes in every single case! Nobody has told it to. It has discovered that thinking pays off.

```text
rounds  0 to 14:  66% right,  78% with notes
rounds 15 to 29:  92% right,  99% with notes
rounds 30 to 44:  95% right, 100% with notes
afterwards: 98% right, with notes in 100% of the cases
3 4 1 6 7 2 = 7 8 4 1 3 so 3
```

## Why does that work?

![whatever succeeds spreads](images/why-does-that-work.svg)

*whatever succeeds spreads*

Why does that work? Among the eight answers, there are always a few with notes. These are right more often. So they get more points, and become likelier. In the next round, there are more of them, and so on. It is like in evolution: whatever succeeds spreads. There is one condition, though. The model has to be right at least now and then. If it never succeeds, there is never a point, and it learns nothing. And there has to be somebody who can check the result. With sums and programs, that is easy. With a poem, it is not.

```text
rounds  0 to 14:  66% right,  78% with notes
rounds 15 to 29:  92% right,  99% with notes
rounds 30 to 44:  95% right, 100% with notes
afterwards: 98% right, with notes in 100% of the cases
3 4 1 6 7 2 = 7 8 4 1 3 so 3
```

## Ask several times

![mistakes scatter, and the truth piles up](images/ask-several-times.svg)

*mistakes scatter, and the truth piles up*

There is another trick that needs no training at all. We take the pupil from before, with its mixed habits. If we ask it once, it is right in twenty-three percent of the cases. Now we ask the same question five times, and take the most frequent answer. That makes forty-two percent. With twenty-five times, it is eighty-six! How can that be? If it guesses, it says something different each time. If it calculates, it is always the same result. The mistakes scatter, and the truth piles up. Of course, that takes twenty-five times as much work. Thinking has its price.

```text
before the rewards: 1 answers for each question 23% right, 5 answers for each question 42% right, 25 answers for each question 86% right
```

## What to remember

![first think, then answer](images/what-to-remember.svg)

*first think, then answer*

To sum up. A model that may write notes can do much more than one that has to answer at once. If you reward only right results, it discovers this by itself. And if you ask several times and take the most frequent answer, it gets better still. All of this costs more words, and so more time. For a simple question, that is a waste, but for a difficult one, it is worth it. Thinking models are often very large, though. Can a small one learn from them? That is the subject of the next project.

```text
answers at once   14% right after the same number of exercises
makes notes       98% right after the same number of exercises
```

## Everything the demo prints

```text
Off the top of your head, or with notes
  at once:    3 4 1 6 7 2 = so 3
  with notes: 3 4 1 6 7 2 = 7 8 4 1 3 so 3

Two pupils
  answers at once   14% right after the same number of exercises
  makes notes       98% right after the same number of exercises

A pupil with mixed habits
  34% right; it makes notes in 37% of the cases

Only the result is rewarded
  rounds  0 to 14:  66% right,  78% with notes
  rounds 15 to 29:  92% right,  99% with notes
  rounds 30 to 44:  95% right, 100% with notes
  afterwards: 98% right, with notes in 100% of the cases
  3 4 1 6 7 2 = 7 8 4 1 3 so 3

Ask several times
  before the rewards: 1 answers for each question 23% right, 5 answers for each question 42% right, 25 answers for each question 86% right
```

[Back to the project](../README.md)
