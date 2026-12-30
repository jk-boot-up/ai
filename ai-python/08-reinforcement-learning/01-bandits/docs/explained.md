# Bandits: the story

**Three cafes in a new town. Always go to the one you like, or try something else? You have to do both.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## New in town

![you can only find out by going there](images/new-in-town.svg)

*you can only find out by going there*

You have moved to a new town. There are three cafes on your street, and you would like to have a nice coffee every morning. In truth, one is good on half of all days, another on sixty percent, and the last one on seventy-five. But nobody tells you that. You can only go there and see. If you always go to the same one, you may miss the best. If you keep trying new ones, you often have bad coffee. What do you do? This question is behind everything in this chapter.

```text
nobody knows it, but a visit is good with 50% at Anna's, 60% at Blue Door, 75% at Corner
```

## The loyal guest

![one bad day, and never again](images/the-loyal-guest.svg)

*one bad day, and never again*

The first guest tries each cafe once. After that, he always goes where it was best so far. It sounds sensible. But then the best cafe happens to have a bad day, just when he is there for the first time. He never goes there again! We send two hundred of such guests into the town. After a year, one hundred and twenty-seven are at the best cafe. But seventy-three are stuck at a worse one, and they will never notice. They believe that they know the town, but they have only been unlucky.

```text
after a year, 200 loyal guests have settled at: Anna's 31, Blue Door 42, Corner 127
```

## The curious guest

![a little bit of chance every day](images/the-curious-guest.svg)

*a little bit of chance every day*

The next guest is a little cleverer. Mostly, she goes to her favourite cafe. But on one of ten days, she throws a dice and goes anywhere. So she notices sooner or later which one is best. After a year, she has been at the best one on two hundred and seventy days, and the loyal one on two hundred and twenty-eight. It is so simple that it is used everywhere. But it has a flaw. Even after ten years, she still throws the dice every tenth day, although she has long known the answer.

```text
loyal        at the best cafe on 228 of 365 days, 26.5 good visits missed
curious      at the best cafe on 270 of 365 days, 17.2 good visits missed
hopeful      at the best cafe on 231 of 365 days, 25.1 good visits missed
imaginative  at the best cafe on 298 of 365 days, 12.1 good visits missed
```

## Hope and imagination

![imagination beats all the others here](images/hope-and-imagination.svg)

*imagination beats all the others here*

There are two finer ways. The hopeful one gives each cafe a bonus, and the less she knows about it, the larger it is. So she goes to places that might still be great. The imaginative one does it differently. Every morning, he imagines how good each cafe could be, from what he has seen so far. If he knows little about one, his ideas vary wildly. If he knows it well, they hardly vary. Then he goes to the one he has just imagined as the best. He was at the best cafe on two hundred and ninety-eight days, more than all the others.

```text
loyal        at the best cafe on 228 of 365 days, 26.5 good visits missed
curious      at the best cafe on 270 of 365 days, 17.2 good visits missed
hopeful      at the best cafe on 231 of 365 days, 25.1 good visits missed
imaginative  at the best cafe on 298 of 365 days, 12.1 good visits missed
```

## Curious where it is worthwhile

![less and less curious, and only where it pays](images/curious-where-it-is-worthwhile.svg)

*less and less curious, and only where it pays*

Let us look over his shoulder. After ten days, he has been to all of them about equally often. After fifty, he has been to the best one thirty-seven times, but to the weakest only three times. After a year, it is three hundred and thirty-three against eight. He still believes that the weakest is good on forty percent of the days. In truth, it is fifty, but he does not care! He knows enough to stay away from it. So he only spends his curiosity where it could be worthwhile. That is wise, also for people.

```text
after  10 days: visits [3, 3, 4], thinks 40%, 60%, 83%
after  50 days: visits [3, 10, 37], thinks 40%, 58%, 85%
after 365 days: visits [8, 24, 333], thinks 40%, 58%, 77%
```

## What was missed

![the flatter, the better](images/what-was-missed.svg)

*the flatter, the better*

How do you measure who is better? We count what was missed: how many more good days you would have had if you had always known the best cafe. With the curious guest, it grows on and on: after three thousand days, forty-nine. With the imaginative one, the line gets flatter, and it is eighteen. In real life, this is about more than coffee. If you test two medicines, each day in the worse group costs health. So doctors use just such methods, in order to stop as early as possible.

```text
curious      missed after 300 days 12, after 1,000 22, after 3,000 49
imaginative  missed after 300 days 11, after 1,000 15, after 3,000 18
```

## What to remember

![you have to do both](images/what-to-remember.svg)

*you have to do both*

To sum up. When nobody knows the right answer, you have to try things out. If you only use what you know, you may be stuck with something worse for ever. If you only try new things, you never enjoy the best. So do both. The simplest way is a little chance on every day. It is better to be curious where you know little, and where it could be worthwhile. Here, each day stood alone. But what if today's step decides where you are standing tomorrow?

```text
nobody knows it, but a visit is good with 50% at Anna's, 60% at Blue Door, 75% at Corner
```

## Everything the demo prints

```text
Three cafes
  nobody knows it, but a visit is good with 50% at Anna's, 60% at Blue Door, 75% at Corner

The loyal guest
  after a year, 200 loyal guests have settled at: Anna's 31, Blue Door 42, Corner 127

Four guests and one year each
  loyal        at the best cafe on 228 of 365 days, 26.5 good visits missed
  curious      at the best cafe on 270 of 365 days, 17.2 good visits missed
  hopeful      at the best cafe on 231 of 365 days, 25.1 good visits missed
  imaginative  at the best cafe on 298 of 365 days, 12.1 good visits missed

One year of the imaginative guest
  after  10 days: visits [3, 3, 4], thinks 40%, 60%, 83%
  after  50 days: visits [3, 10, 37], thinks 40%, 58%, 85%
  after 365 days: visits [8, 24, 333], thinks 40%, 58%, 77%

A longer time
  curious      missed after 300 days 12, after 1,000 22, after 3,000 49
  imaginative  missed after 300 days 11, after 1,000 15, after 3,000 18
```

[Back to the project](../README.md)
