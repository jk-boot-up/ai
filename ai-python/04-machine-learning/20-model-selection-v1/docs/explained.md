# Model Selection: the story

**Who is the best cook? And was the winner good, or only lucky?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## One exam is a lottery

![the same model, and very different marks](images/one-exam-is-a-lottery.svg)

*the same model, and very different marks*

In a cooking contest, a cook prepares some dishes, and guests say whether they like them. How good is the cook? You let twenty-four guests taste, and ninety-two percent are happy. Wonderful! Then you invite twenty-four others, and only sixty-seven percent are happy. It is the same cook, with the same recipe. Only the guests were different. With a small exam, you measure the luck of the draw as much as the quality. If you report only the best evening, you fool everybody, and yourself first.

```text
the same model in eight single exams: 92%, 79%, 88%, 75%, 67%, 79%, 79%, 96%
```

## Everybody is asked once

![each pile is the exam once](images/everybody-is-asked-once.svg)

*each pile is the exam once*

So we do it in a fairer way. We deal all the examples into five piles, like playing cards. The first pile is the exam, and we learn from the four others. Then the second pile is the exam, and so on. In the end, everybody has been in the exam exactly once, and nobody was ever learned and tested at the same time. We take the average of the five marks. If we repeat the whole thing with newly mixed cards, the average only moves between seventy-seven and eighty-one percent.

```text
five piles: 92%, 83%, 75%, 79%, 75%; average 81%
the average of five, repeated: from 77% to 81%
```

## Choose the best

![five neighbours win](images/choose-the-best.svg)

*five neighbours win*

Now several cooks compete. Each of them asks a different number of neighbours, as we know it from the fruit. All get the same guests, so that it is fair. With one neighbour, it is seventy-two percent, with five it is eighty-one, and with sixty-one it is only a coin toss. So the winner asks five. Then we test the winner on five thousand completely new dishes. Seventy-six percent. That is less than the eighty-one that we had been promised! What has happened?

```text
1 neighbours   72%
3 neighbours   80%
5 neighbours   81%
9 neighbours   76%
15 neighbours  72%
31 neighbours  60%
61 neighbours  51%
the winner: 5 neighbours; on 5,000 new dishes 76%
```

## The best of a hundred dice

![somebody always wins](images/the-best-of-a-hundred-dice.svg)

*somebody always wins*

To understand it, we let a hundred dice compete. Each die just rolls its answer. None of them can cook, and all are worth fifty percent. But the best of them gets sixty-one! Somebody has to be the luckiest, after all. The same is true for real cooks. Whoever wins is usually good, and also a bit lucky. The next time, the luck is gone. This is called the winner's curse. The more candidates you try, the more the best mark flatters you.

```text
the best of a hundred dice: 61% right
with an exam around the choice: 52%
the neighbours, chosen and then examined: 81%
```

## An exam around the contest

![the pile outside had no say](images/an-exam-around-the-contest.svg)

*the pile outside had no say*

What helps? We put another exam around the whole contest. First, we lay one pile aside, and nobody may touch it. With the rest, we hold the complete contest, with piles and marks and a winner. Only then does the winner have to face the pile that had no say in the choice. We do that five times. For the dice, this gives fifty-two percent, so the trick is exposed. It is a lot of work, but it is the only honest number that you may tell others.

```text
the best of a hundred dice: 61% right
with an exam around the choice: 52%
the neighbours, chosen and then examined: 81%
```

## Really better, or only lucky?

![three points can easily be luck](images/really-better-or-only-lucky.svg)

*three points can easily be luck*

One last question. Two models are three points apart. Is one of them really better? We ask with a game. For each question, we toss a coin and swap the two answers, or not. If both are equally good, that should make no difference. Then we look at how large the gap is after such swapping, thousands of times. In twenty-four percent of the cases, it is at least three points, by nothing but luck! So these three points prove nothing. We would need many more guests.

```text
5 against 9 neighbours: -3.0 points; pure luck would do this in 24% of the cases
5 against 1 neighbours: +0.0 points; pure luck would do this in 100% of the cases
```

## What to remember

![choose first, then test on what had no say](images/what-to-remember.svg)

*choose first, then test on what had no say*

To sum up. A single small exam is a lottery. Deal the examples into piles, so that everybody is examined once, and take the average. Give all candidates the same questions. The mark of the winner flatters, because the winner was lucky, too. So put an exam around the whole choice, and only believe that one. And before you celebrate a small lead, ask how often pure luck would do the same. If two are equally good, take the simpler one.

```text
five piles: 92%, 83%, 75%, 79%, 75%; average 81%
the average of five, repeated: from 77% to 81%
```

## Everything the demo prints

```text
One exam is a lottery
  the same model in eight single exams: 92%, 79%, 88%, 75%, 67%, 79%, 79%, 96%

Everybody is examined once
  five piles: 92%, 83%, 75%, 79%, 75%; average 81%
  the average of five, repeated: from 77% to 81%

Choose the best
  1 neighbours   72%
  3 neighbours   80%
  5 neighbours   81%
  9 neighbours   76%
  15 neighbours  72%
  31 neighbours  60%
  61 neighbours  51%
  the winner: 5 neighbours; on 5,000 new dishes 76%

A hundred dice
  the best of a hundred dice: 61% right
  with an exam around the choice: 52%
  the neighbours, chosen and then examined: 81%

Really better, or only lucky
  5 against 9 neighbours: -3.0 points; pure luck would do this in 24% of the cases
  5 against 1 neighbours: +0.0 points; pure luck would do this in 100% of the cases
```

[Back to the project](../README.md)
