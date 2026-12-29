# Statistics with SciPy: the story

**Is the new web page better? The same question in one line of code, and how many visitors it takes to answer it.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The shop is back

![two ways, one answer](images/the-shop-is-back.svg)

*two ways, one answer*

The shop with the new web page is back. With the old page, ten of a hundred visitors bought something, and with the new page it was sixteen. We found out what luck can do by shuffling cards, five thousand times. It works, and it is easy to understand. But there is a tool that gives the answer in one line of code. It works out the share of all possible shuffles directly, without mixing a single card. For a hundred visitors it says twenty-nine percent. Our shuffling said about thirty. It is the same answer, because it is the same question.

```text
  100 visitors each: difference +6, from -3.3 to +15.3, luck 29.3%
  500 visitors each: difference +6, from +1.8 to +10.2, luck 0.6%
2,000 visitors each: difference +6, from +3.9 to +8.1, luck 0.0%
```

## Ask this before you begin

![visitors needed for each page](images/ask-this-before-you-begin.svg)

*visitors needed for each page*

Now the boss wants to do it right. How many visitors do we need for a clear answer? That depends on how small the difference is that we want to find. Imagine two people. If one is a head taller, one look is enough. If the difference is a hair's breadth, you must measure very often. It is the same here. To notice a step from ten to twenty percent, about two hundred visitors for each page are enough. From ten to sixteen, it is almost five hundred. And from ten to eleven, it is nearly fifteen thousand! Half the difference needs about four times the visitors.

```text
from 10% to 20%:     197 visitors for each page
from 10% to 16%:     490 visitors for each page
from 10% to 12%:   3,839 visitors for each page
from 10% to 11%:  14,749 visitors for each page
```

## Is the plan any good?

![a small test misses most of it](images/is-the-plan-any-good.svg)

*a small test misses most of it*

Let us check the plan by playing it. In our little world, the new page really is better, ten against sixteen percent. We run a thousand tests, with four hundred and ninety visitors for each page. In about three quarters of them, the test notices the difference. That is close to the eighty percent we had planned for. Now the same with only a hundred visitors. The test notices it in fewer than one of five cases. So the first test of the shop was almost useless from the start. Even with a better page, it would mostly have said: we cannot tell. Finding nothing does not mean that there is nothing.

```text
the pages really differ, 10% and 16%, 490 visitors each: noticed in 76% of 1,000 tests
the same with 100 visitors each: noticed in 18%
the pages are the same: a false alarm in 4%
```

## How much do they spend?

![the average basket](images/how-much-do-they-spend.svg)

*the average basket*

The shop has one more question. Not only whether people buy, but how much they spend. Sixty baskets from the old page are worth thirty-nine euros on average, and sixty from the new page are worth forty-nine. An amount is not a yes or no, so we need another tool, one that compares two averages. It looks at how far the averages are apart, and at how much the single baskets differ from each other. The answer: about ten euros more, and the true difference lies probably between four and seventeen. Luck does that in fewer than one of a hundred cases.

```text
average basket: 39 and 49 euros, difference +10.5
from +3.7 to +17.2, luck 0.3%
```

## Certain is not important

![certain, and still tiny](images/certain-is-not-important.svg)

*certain, and still tiny*

One last warning. A very large shop tests with a million visitors for each page. The old page sells to ten point zero percent, and the new one to ten point one. Luck would do that in only two of a hundred cases, so people call the result significant. It sounds grand. But what does it mean? Out of a thousand visitors, one more buys something. Perhaps that is worth a lot to a giant shop, and perhaps it is not worth the work. With enough data, even the smallest difference becomes certain. So always ask two things: how sure are we, and how large is it?

```text
a million visitors each: 10.0% and 10.1%, luck 1.9%
the difference is real, but only 1 buyer more in 1,000 visitors
```

## What to remember

![plan first, then test](images/what-to-remember.svg)

*plan first, then test*

To sum up. A library answers the question about luck in one line, and it means just what shuffling the cards means. For yes or no, compare shares. For money or time, compare averages. Before you begin, work out how many people you need. The smaller the difference, the more it takes, and half the difference needs four times as many. A small test that finds nothing proves nothing. And a result can be certain and still not matter.

```text
from 10% to 20%:     197 visitors for each page
from 10% to 16%:     490 visitors for each page
from 10% to 12%:   3,839 visitors for each page
from 10% to 11%:  14,749 visitors for each page
```

## Everything the demo prints

```text
The same question, one line of code
    100 visitors each: difference +6, from -3.3 to +15.3, luck 29.3%
    500 visitors each: difference +6, from +1.8 to +10.2, luck 0.6%
  2,000 visitors each: difference +6, from +3.9 to +8.1, luck 0.0%

How many visitors are needed
  from 10% to 20%:     197 visitors for each page
  from 10% to 16%:     490 visitors for each page
  from 10% to 12%:   3,839 visitors for each page
  from 10% to 11%:  14,749 visitors for each page

Checking the plan
  the pages really differ, 10% and 16%, 490 visitors each: noticed in 76% of 1,000 tests
  the same with 100 visitors each: noticed in 18%
  the pages are the same: a false alarm in 4%

Comparing amounts of money
  average basket: 39 and 49 euros, difference +10.5
  from +3.7 to +17.2, luck 0.3%

Certain is not important
  a million visitors each: 10.0% and 10.1%, luck 1.9%
  the difference is real, but only 1 buyer more in 1,000 visitors
```

[Back to the project](../README.md)
