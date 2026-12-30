# Tracing and Cost: the story

**A visitor asks one question, and gets one answer. But what happened in between, how long did it take, and what did it cost? You need a receipt.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## One question

![what happens behind the kitchen door](images/one-question.svg)

*what happens behind the kitchen door*

You are in a restaurant, and order one dish. After a while, it stands on your table. What happened in the kitchen, you do not see. It is the same with a help desk that uses a model. The visitor asks one question, and after less than three seconds, there is one answer. But behind the kitchen door, three things have happened. Somebody searched in the documents. Somebody wrote an answer. And somebody checked whether it was good. Each of these steps took some time, and two of them cost money. How much? As long as nobody writes it down, nobody knows.

```text
the visitor sees one answer, after 2.7 seconds
behind it there were 3 steps
```

## The receipt

![like a receipt from the supermarket](images/the-receipt.svg)

*like a receipt from the supermarket*

So we want a receipt. Whenever a step begins, we note the time. When it ends, we note it again, and also how many words were read and written. If one step takes place inside another one, it is noted below it, a little further to the right. The result can be read like the receipt from a supermarket. Searching cost nothing. Writing took two seconds, and cost almost three cents. Checking cost half a cent. All together, about three cents. And if something goes wrong in the middle, the step is still closed properly. Those receipts are the most interesting ones.

```text
question                 2.7 s    3.27 cents
  search                 0.2 s    0.00 cents
  write, attempt 1       2.1 s    2.75 cents
  check                  0.4 s    0.53 cents
```

## A whole day

![the average hides the culprit](images/a-whole-day.svg)

*the average hides the culprit*

Three cents, that sounds harmless. Then comes a whole day with a thousand questions, and the bill is seventy-five euros. Let us check. A thousand times three cents would be thirty euros. So where do the other forty-five come from? Half of the questions really cost less than three cents. But the most expensive single one cost two hundred and sixteen cents. More than two euros, for one answer! If you only look at the average, you get seven and a half cents, and that is a number that fits hardly any question. The average hides the culprit.

```text
1,000 questions cost 75.51 euros, half of them less than 3.0 cents each
the most expensive one cost 216 cents
```

## Where does the money go?

![one in twenty eats up more than half](images/where-does-the-money-go.svg)

*one in twenty eats up more than half*

Now our receipts pay off. We sort them by price. The fifty most expensive questions, that is one in twenty, make up fifty-eight percent of the whole bill! We take the worst one, and read its receipt. It says: write, check, write, check, thirty times. The checker was never satisfied. And each time, everything that had been tried before was read again, so each attempt was more expensive than the last one. The visitor noticed nothing of this, except that they had to wait for a long time. Without the receipt, we would perhaps have bought a cheaper model, and never found the reason.

```text
the 50 most expensive questions make up 58% of the bill
the worst one was written 30 times
writing: 87%, checking: 13%
6.2 million words were read, and 0.3 million written
```

## A purse for each question

![some pocket money for every question](images/a-purse-for-each-question.svg)

*some pocket money for every question*

The remedy is simple. Every question gets a purse. If it is empty, we stop, and say honestly: I cannot answer that, I will put you through to a person. With twenty cents for each question, the day costs forty-two euros in place of seventy-five. Forty-four questions are broken off. These are the ones that would hardly have been solved anyway. With ten cents, we save a little more, and break off seven more. It is like with children at a fair. If everybody gets some pocket money, the evening is still nice, and nobody comes home with empty pockets.

```text
at most   the day   broken off
no limit  75.51 €            0
20 cents  42.20 €           44
10 cents  36.76 €           51
```

## What to remember

![the most expensive receipts tell the most](images/what-to-remember.svg)

*the most expensive receipts tell the most*

To sum up. Behind one answer, there are many steps. Write a receipt for each question: which step, how long, how many words, how much money. Do not only look at the average, but sort by price, and read the most expensive receipts. You will often find a loop that never ends. Give each question a purse, and stop when it is empty. And be careful with private things, because a receipt remembers what people have said. In the next version, we use a common format for these receipts, so that finished tools can read them.

```text
the 50 most expensive questions make up 58% of the bill
the worst one was written 30 times
writing: 87%, checking: 13%
6.2 million words were read, and 0.3 million written
```

## Everything the demo prints

```text
One question
  the visitor sees one answer, after 2.7 seconds
  behind it there were 3 steps

The receipt
  question                 2.7 s    3.27 cents
    search                 0.2 s    0.00 cents
    write, attempt 1       2.1 s    2.75 cents
    check                  0.4 s    0.53 cents

A whole day
  1,000 questions cost 75.51 euros, half of them less than 3.0 cents each
  the most expensive one cost 216 cents

Where does the money go
  the 50 most expensive questions make up 58% of the bill
  the worst one was written 30 times
  writing: 87%, checking: 13%
  6.2 million words were read, and 0.3 million written

A purse for each question
  at most   the day   broken off
  no limit  75.51 €            0
  20 cents  42.20 €           44
  10 cents  36.76 €           51
```

[Back to the project](../README.md)
