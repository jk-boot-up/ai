# Data Versions and Checks: the story

**The bakery has taken in sixty-eight thousand euros in a single day. The contract knows better: a till is counting in cents.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A contract

![a contract that everybody can read](images/a-contract.svg)

*a contract that everybody can read*

If two people do business, they write a contract. So why not with data? Whoever sends us the sales of the bakery has to keep to a few rules. Each sale has a number that occurs only once. There are four tills. The kind is bread, cake or roll, and nothing else. A price lies between zero and ten euros. Nobody buys more than fifty pieces. In the version by hand, the guard had worked out such limits by itself, and nobody could see them. Now they are written there, in a few lines. A new colleague can read them, and so can the people who build the tills.

```text
id     each only once
till   one of 1, 2, 3, 4
kind   one of bread, cake, roll
price  between 0 and 10
pieces between 1 and 50
and one rule for two columns: the price has to fit the kind
```

## Four quiet days

![silent, like a smoke detector](images/four-quiet-days.svg)

*silent, like a smoke detector*

For four days, the sales come in, and the library compares every row with the contract. Not one bad row. The takings are about two thousand seven hundred euros a day, sometimes a little more, and sometimes less. Everybody is content. You might think that such a check is a waste of time, because nothing ever happens. But that is how it is with a smoke detector, too. It hangs on the ceiling, and is silent for years. Nobody would think of taking it down for that reason. What matters is that it is awake on the one day when it is needed.

```text
day 1: 0 bad rows, 2,710 euros
day 2: 0 bad rows, 2,757 euros
day 3: 0 bad rows, 2,810 euros
day 4: 0 bad rows, 2,719 euros
```

## The day the data changed

![all of them come from till three](images/the-day-the-data-changed.svg)

*all of them come from till three*

On the fifth day, the bakery has taken in sixty-eight thousand euros. Hurrah! But the contract is broken. In ninety-six rows, the price is too large. In twenty, the kind is missing. The library does not stop at the first mistake. It collects them all, and gives us a table. And now something becomes clear that a single mistake would never have shown. All ninety-six rows come from the same till, number three. It has been counting in cents since this morning. We do not have to search. We know whom to call.

```text
68,842 euros, and 96 of 400 rows break the contract
  kind is missing: 20 rows
  price does not fit the kind: 76 rows
  price is too large: 96 rows
all of them come from till 3
```

## A rule for two columns

![each by itself is fine, but not together](images/a-rule-for-two-columns.svg)

*each by itself is fine, but not together*

Some mistakes hide well. Somebody sells a roll for two euros ninety. Is that allowed? The price lies between zero and ten. The kind is roll, and that exists, too. Each column by itself is in order. Only together do they make no sense, because that is the price of a cake. So there is a rule for both of them: the price has to fit the kind. And one more thing is not allowed. If a new column suddenly turns up that nobody has announced, the guard stops it as well. It may be harmless. But changes should be announced, and not smuggled in.

```text
a roll for 2.90 euros: price does not fit the kind
a new column that nobody has announced: columns are not the agreed ones
```

## Keep every state

![a seal on every state](images/keep-every-state.svg)

*a seal on every state*

We repair the data: turn the cents back into euros, and take out the rows without a kind. Four hundred rows become three hundred and eighty, and sixty-eight thousand euros become two thousand six hundred. But we keep both, as it came, and as it is now. Each state gets a name that is calculated from its content. Then we try to cheat, and secretly put other data into one of the files. The archive notices it straight away: somebody has changed this file. It is like a seal on a letter. You can break it, but nobody will fail to notice.

```text
f52c5b68: as it came, 400 rows, 68,842 euros, 96 bad rows
b7fb3104: cents turned into euros, 380 rows, 2,640 euros, 0 bad rows
exchanged in secret: somebody has changed this file
```

## What to remember

![written down, checked, and sealed](images/what-to-remember.svg)

*written down, checked, and sealed*

To sum up. Write down what your data have to look like, in a form that people can read and a program can enforce. Check every delivery, even if nothing has happened for months. Collect all the breaches, because together, they show where the mistake comes from. Add rules for several columns at once. Keep every state under a name that follows from its content, and never write over the original. Good data and a good model are now ready. But so far, only you can use them. How does somebody on the other side of the world get to your model?

```text
id     each only once
till   one of 1, 2, 3, 4
kind   one of bread, cake, roll
price  between 0 and 10
pieces between 1 and 50
and one rule for two columns: the price has to fit the kind
```

## Everything the demo prints

```text
A contract
  id     each only once
  till   one of 1, 2, 3, 4
  kind   one of bread, cake, roll
  price  between 0 and 10
  pieces between 1 and 50
  and one rule for two columns: the price has to fit the kind

Four quiet days
  day 1: 0 bad rows, 2,710 euros
  day 2: 0 bad rows, 2,757 euros
  day 3: 0 bad rows, 2,810 euros
  day 4: 0 bad rows, 2,719 euros

The day the data changed
  68,842 euros, and 96 of 400 rows break the contract
    kind is missing: 20 rows
    price does not fit the kind: 76 rows
    price is too large: 96 rows
  all of them come from till 3

A rule for two columns
  a roll for 2.90 euros: price does not fit the kind
  a new column that nobody has announced: columns are not the agreed ones

Keep every state
  f52c5b68: as it came, 400 rows, 68,842 euros, 96 bad rows
  b7fb3104: cents turned into euros, 380 rows, 2,640 euros, 0 bad rows
  exchanged in secret: somebody has changed this file
```

[Back to the project](../README.md)
