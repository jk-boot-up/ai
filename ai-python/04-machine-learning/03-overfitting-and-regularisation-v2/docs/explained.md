# Overfitting and Regularisation with scikit-learn: the story

**Thirty facts about each customer, and only three matter. Two kinds of price deal with the rest in different ways.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Too many facts

![thirty facts, but only fifty customers](images/too-many-facts.svg)

*thirty facts, but only fifty customers*

A shop wants to know how much each customer will spend. It has collected thirty facts about everybody: the income, the number of children, the distance to the shop, but also the shoe size, the favourite colour, and the last digit of the telephone number. Only the first three matter. But the shop does not know that. And it has only fifty customers to learn from. What can go wrong? With thirty facts and fifty people, there is always some useless fact that fits by accident.

```text
income, children, distance, and 27 facts that have nothing to do with it
```

## The gullible model

![good on the old ones, bad on the new ones](images/the-gullible-model.svg)

*good on the old ones, bad on the new ones*

We let a plain linear model learn from all of it. On its fifty customers, it is wrong by less than nine euros. Wonderful! Then a thousand new customers come in, and it is wrong by twenty-two. What has happened? By pure chance, people with a certain last digit had spent a bit more, and the model believed that this means something. It is the student who learns the printing mistakes. No bends were needed for that. Too many columns are quite enough.

```text
none   known customers  8.6, new customers 22.2
ridge  known customers 11.0, new customers 21.8
lasso  known customers 12.6, new customers 18.6
```

## Two ways to charge a price

![two kinds of price](images/two-ways-to-charge-a-price.svg)

*two kinds of price*

We know the cure already: large numbers must cost something. But there are two ways to charge. Think of a suitcase on a flight. In the first way, you pay more and more for each kilo of a heavy piece. So you take a little out of everything, but every piece stays in. This is called ridge. In the other way, every kilo costs the same, even the very first one. So you ask of every small thing: is it worth it at all? And many stay at home. This is called the lasso.

```text
none   known points 0.90, new points 5.22, numbers in use 11 of 11
ridge  known points 1.02, new points 1.22, numbers in use 11 of 11
lasso  known points 1.03, new points 1.21, numbers in use  6 of 11
```

## The lasso clears up

![facts that are still in use](images/the-lasso-clears-up.svg)

*facts that are still in use*

Now both go to work. Ridge keeps all thirty facts, only a bit weaker. On new customers, it is hardly better than the plain model here. The lasso throws twenty-five facts away. Only five are left, and the three that matter are among them. On new customers, it is wrong by less than nineteen euros, clearly less than the others. And it gives you something extra: a short list. You can go to your boss and say that you no longer need to ask people for their shoe size.

```text
none   uses 30 facts, 27 of them useless
ridge  uses 30 facts, 27 of them useless
lasso  uses  5 facts,  2 of them useless
```

## Do not believe it blindly

![one of the four does not belong here](images/do-not-believe-it-blindly.svg)

*one of the four does not belong here*

Is the short list correct? Let us look. The strongest fact is the income, and that is right. But in place two there is a useless one, before the children and the distance! With only fifty customers, chance is strong, and even the lasso can be fooled. With two hundred, it puts the three true facts on top. So a short list is a hint, and not a proof. Test it with new customers before you throw anything away.

```text
income      +19.1
useless 15  -6.9
children    +6.2
distance    -3.4
```

## What to remember

![fewer facts, better answers](images/what-to-remember.svg)

*fewer facts, better answers*

To sum up. Too many columns and too few examples lead a model astray, because some useless fact always fits by accident. A price on the numbers helps. Ridge makes all of them smaller, and keeps everything. The lasso throws the weak ones out, and leaves a short list. The library can find the right price by itself, with several exams. Bring all columns to the same scale first, or the price is not fair. And treat the short list as a hint, not as the truth.

```text
none   uses 30 facts, 27 of them useless
ridge  uses 30 facts, 27 of them useless
lasso  uses  5 facts,  2 of them useless
```

## Everything the demo prints

```text
The temperature of a day, with three kinds of price
  none   known points 0.90, new points 5.22, numbers in use 11 of 11
  ridge  known points 1.02, new points 1.22, numbers in use 11 of 11
  lasso  known points 1.03, new points 1.21, numbers in use  6 of 11

Thirty facts about fifty customers
  income, children, distance, and 27 facts that have nothing to do with it

Who falls for the useless facts
  none   known customers  8.6, new customers 22.2
  ridge  known customers 11.0, new customers 21.8
  lasso  known customers 12.6, new customers 18.6

The lasso throws facts away
  none   uses 30 facts, 27 of them useless
  ridge  uses 30 facts, 27 of them useless
  lasso  uses  5 facts,  2 of them useless

The strongest facts of the lasso
  income      +19.1
  useless 15  -6.9
  children    +6.2
  distance    -3.4
```

[Back to the project](../README.md)
