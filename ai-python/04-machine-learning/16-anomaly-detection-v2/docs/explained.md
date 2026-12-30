# Anomaly Detection with scikit-learn: the story

**Five thousand payments, twenty-five thefts, and one clerk who can only check fifty.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A needle in a haystack

![one theft in two hundred payments](images/a-needle-in-a-haystack.svg)

*one theft in two hundred payments*

A clerk works in a bank. Every day, five thousand payments come in, and about twenty-five of them are thefts. That is one in two hundred. Somebody offers her a program that is right in ninety-nine point five percent of all cases. That sounds fantastic! But the program is very simple. It always says that everything is fine. It has never found a single theft. When something is so rare, the share of right answers tells you nothing at all.

```text
5,025 payments, and 25 of them are thefts: 0.5%
a model that never says theft is right in 99.5%
```

## Which fifty?

![thefts found with fifty checks](images/which-fifty.svg)

*thefts found with fifty checks*

The clerk can look closely at fifty payments a day. So she needs a list with the oddest ones at the top. The simple rule is to take the largest amounts. It finds two of twenty-five thefts, because clever thieves do not take much. The forest with its random cuts looks at four things together: the hour, the amount, the distance from home, and how many payments there were in the last hour. It finds nineteen. A second method compares each payment with its neighbours, and finds twenty.

```text
only the amount  finds  2 of 25 thefts
neighbours       finds 20 of 25 thefts
forest           finds 19 of 25 thefts
pure chance      finds 0.2
```

## How long should the list be?

![steep at first, and then almost flat](images/how-long-should-the-list-be.svg)

*steep at first, and then almost flat*

How many should she check? The first ten on the list are all thefts. What a start! Among the first twenty-five, there are fifteen. With fifty checks, she finds nineteen. But then hardly anything comes. She could check two hundred and fifty, and would find only two more. Nine out of ten checks would be wasted, and nine honest customers would be bothered for each thief. So the list should be about as long as it is worth the work.

```text
 10 checked: 10 thefts, 100% of the checks were worth it
 25 checked: 15 thefts, 60% of the checks were worth it
 50 checked: 19 thefts, 38% of the checks were worth it
100 checked: 19 thefts, 19% of the checks were worth it
250 checked: 21 thefts, 8% of the checks were worth it
```

## Why this one?

![each is harmless, but not all together](images/why-this-one.svg)

*each is harmless, but not all together*

The clerk has to call the customer, so she wants to know why. The oddest payment was made at about a quarter to three at night. It was ninety-five, more than nearly all others. It happened more than twenty kilometres from home, and there had been three others within one hour. None of that is forbidden. Each of these things happens now and then. But all four of them together? If you give somebody a warning, always give the reason as well. Then people can judge for themselves.

```text
the oddest payment: hour 2.7, amount 95, kilometres from home 22.5, payments in the last hour 3
hour                       more than usual payments: 0%
amount                     more than usual payments: 99%
kilometres from home       more than usual payments: 99%
payments in the last hour  more than usual payments: 100%
```

## Some thefts stay hidden

![good, but never perfect](images/some-thefts-stay-hidden.svg)

*good, but never perfect*

Six thefts are not found, and that is no mistake of the method. They were made in the afternoon, close to home, and with a normal amount. With these four numbers, nobody can tell them from honest payments, not even the clerk. No method can find what is not in the data. What would help is new information: what kind of shop was it, or was the card really there? Often a new column is worth more than a cleverer program.

```text
only the amount  quality 0.03
neighbours       quality 0.72
forest           quality 0.69
```

## What to remember

![the machine sorts, a person decides](images/what-to-remember.svg)

*the machine sorts, a person decides*

To sum up. When something is very rare, do not count right answers, count what you have found. Let the machine sort, and let people decide. A forest of random cuts and a look at the neighbours both make good lists, and need no examples of theft. Make the list as long as it is worth the work. Say why something is odd. And if some cases stay hidden, look for better information, and not only for a better method.

```text
only the amount  finds  2 of 25 thefts
neighbours       finds 20 of 25 thefts
forest           finds 19 of 25 thefts
pure chance      finds 0.2
```

## Everything the demo prints

```text
Five thousand payments
  5,025 payments, and 25 of them are thefts: 0.5%
  a model that never says theft is right in 99.5%

The clerk checks fifty
  only the amount  finds  2 of 25 thefts
  neighbours       finds 20 of 25 thefts
  forest           finds 19 of 25 thefts
  pure chance      finds 0.2

Check more, find more
   10 checked: 10 thefts, 100% of the checks were worth it
   25 checked: 15 thefts, 60% of the checks were worth it
   50 checked: 19 thefts, 38% of the checks were worth it
  100 checked: 19 thefts, 19% of the checks were worth it
  250 checked: 21 thefts, 8% of the checks were worth it

Why this one?
  the oddest payment: hour 2.7, amount 95, kilometres from home 22.5, payments in the last hour 3
  hour                       more than usual payments: 0%
  amount                     more than usual payments: 99%
  kilometres from home       more than usual payments: 99%
  payments in the last hour  more than usual payments: 100%

The whole list
  only the amount  quality 0.03
  neighbours       quality 0.72
  forest           quality 0.69
```

[Back to the project](../README.md)
