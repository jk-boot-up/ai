# Is the Model Fair?: the story

**The valley is worse off, and so are the young. But how do those fare who are both? Almost nobody looks there.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Each group by itself

![two problems, or is it more?](images/each-group-by-itself.svg)

*two problems, or is it more?*

A bank asks a model who should get a loan. It has learned from the decisions of the past. We only look at people who would pay their loan back, so all of them deserve a yes. On the hill, seventy percent of them get one. In the valley, fifty-five. That is not good. Then we look at the age. Of the older ones, seventy percent get a loan, and of the young ones fifty-three. Not good, either. So there are two problems, each about fifteen percent in size. You could write that in a report, close the folder, and go home. But something is still hidden in there.

```text
hill    70% of the good payers get a loan
valley  55% of the good payers get a loan
older   70% of the good payers get a loan
young   53% of the good payers get a loan
```

## Two things at once

![hidden in both of the averages](images/two-things-at-once.svg)

*hidden in both of the averages*

What about people who are both, young and from the valley? With a library, that is a single line. Older people on the hill: seventy-three percent. Older ones in the valley: sixty-six. Young ones on the hill: sixty-five. So far, that is bearable. And young people in the valley? Thirty-six percent. Only about one in three gets the loan that they have earned. They were hidden in both averages, because the others pulled the numbers up. More than a thousand people, and nobody had noticed. The gap is not fifteen percent, but thirty-seven. So always look at the combinations.

```text
hill, older    3,105 people, 73% of the good payers get a loan
hill, young    1,659 people, 65% of the good payers get a loan
valley, older  2,127 people, 66% of the good payers get a loan
valley, young  1,109 people, 36% of the good payers get a loan
the gap: 37%
```

## Three places to step in

![before, during, or after](images/three-places-to-step-in.svg)

*before, during, or after*

You can step in at three places. First, before the learning: we no longer show the model what the clerks decided, but who really paid back. The gap shrinks to seventeen percent, and it even gets better. Second, during the learning: we say, be as right as you can, but the groups may only differ by one percent. That works. It costs nearly three percentage points of right decisions. Third, at the end: each group gets a limit of its own. The gap is five percent, and nothing is lost. But for that, you have to ask everybody for their group, and in some countries, that is forbidden.

```text
                             right   gap
nothing done                 70.2%   37%
better answers               72.4%   17%
while learning, 10% allowed  72.5%   15%
while learning, 1% allowed   69.7%    1%
a limit for each group       72.5%    5%
```

## Small groups are uncertain

![a reason to look, and not yet a proof](images/small-groups-are-uncertain.svg)

*a reason to look, and not yet a proof*

One word of warning. Suppose you have only a hundred people. We tried that twenty times, with different ones. Sometimes there was no gap at all between hill and valley, and sometimes it was thirty-three percent. With the same model! It was only chance. With a thousand people, it lies between one and ten percent, and with eight thousand, between two and eight. The more groups you combine, the fewer people are left in each of them. So write down next to every number how many people stand behind it. If you find a gap with thirty people, it is a reason to look, and not yet a proof.

```text
  100 people: the gap between hill and valley is between 0% and 33%
1,000 people: the gap between hill and valley is between 1% and 10%
8,000 people: the gap between hill and valley is between 2% and 8%
```

## What to remember

![look where nobody looks](images/what-to-remember.svg)

*look where nobody looks*

To sum up. Measure each group, and then the combinations, because the worst off often belong to two groups at once. You can step in before the learning, during it, or afterwards. Better answers to learn from are the best start, because they cost nothing. Write down how many people stand behind each number. And remember that a library can fulfil a condition, but it cannot tell you which one is just. Now suppose that the bank is fair, and Ben is turned down all the same. He asks why. Can a library answer that, even with many columns?

```text
hill, older    3,105 people, 73% of the good payers get a loan
hill, young    1,659 people, 65% of the good payers get a loan
valley, older  2,127 people, 66% of the good payers get a loan
valley, young  1,109 people, 36% of the good payers get a loan
the gap: 37%
```

## Everything the demo prints

```text
Each group by itself
  hill    70% of the good payers get a loan
  valley  55% of the good payers get a loan
  older   70% of the good payers get a loan
  young   53% of the good payers get a loan

Two things at once
  hill, older    3,105 people, 73% of the good payers get a loan
  hill, young    1,659 people, 65% of the good payers get a loan
  valley, older  2,127 people, 66% of the good payers get a loan
  valley, young  1,109 people, 36% of the good payers get a loan
  the gap: 37%

Three places to step in
                               right   gap
  nothing done                 70.2%   37%
  better answers               72.4%   17%
  while learning, 10% allowed  72.5%   15%
  while learning, 1% allowed   69.7%    1%
  a limit for each group       72.5%    5%

Small groups are uncertain
    100 people: the gap between hill and valley is between 0% and 33%
  1,000 people: the gap between hill and valley is between 1% and 10%
  8,000 people: the gap between hill and valley is between 2% and 8%
```

[Back to the project](../README.md)
