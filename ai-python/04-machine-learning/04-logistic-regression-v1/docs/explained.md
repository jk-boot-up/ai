# Logistic Regression: the story

**Will this customer leave? A sum of what is known is bent into a chance between zero and one.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Who will leave?

![four of three hundred customers](images/who-will-leave.svg)

*four of three hundred customers*

A telephone company loses customers, and wants to call them before they go. It knows two things about each one: how often they have complained this year, and for how many years they have been a customer. For three hundred people, it also knows how it ended. One had six complaints, and left. Another had one complaint and had been there for almost six years, and stayed. We want to learn from that. But this time, the answer is not a price. It is a yes or a no. Leaves, or stays.

```text
1 complaints,  5.7 years: stayed
6 complaints,  7.6 years: left
2 complaints,  1.2 years: left
6 complaints,  4.5 years: left
173 of 300 have left
```

## Bend the line

![any number goes in, a chance comes out](images/bend-the-line.svg)

*any number goes in, a chance comes out*

We could draw a straight line again: every complaint adds something, every year takes something away. But then a very angry customer gets one hundred and thirty percent, and a very loyal one gets minus twenty. That makes no sense. So we bend the line. We push the sum through a curve that looks like a flat letter S. A very large number becomes nearly one. A very small number becomes nearly zero. And zero becomes exactly one half. Whatever goes in, a chance comes out. This curve is called the sigmoid.

```text
 -5 becomes 0.01
 -1 becomes 0.27
  0 becomes 0.50
  1 becomes 0.73
  5 becomes 0.99
```

## Learning means being less surprised

![less and less surprised](images/learning-means-being-less-surprised.svg)

*less and less surprised*

How does the model learn its numbers? In the beginning, it knows nothing, and says one half for everybody. Then we look at what really happened. If it said ninety percent, and the customer left, the surprise is small. If it said ten percent, and the customer left, the surprise is large. The average surprise is our loss. We feel the slope, and take small steps downhill. The surprise falls from zero point six nine, which is that of a coin, to zero point three seven. The step itself is simple. Mistake times what is known: the larger the mistake, the more a number moves.

```text
after    0 steps: average surprise 0.693
after   10 steps: average surprise 0.452
after  100 steps: average surprise 0.370
after 2999 steps: average surprise 0.368
each complaint +1.20, each year -0.51, start -0.16
```

## Three customers

![a chance for each customer](images/three-customers.svg)

*a chance for each customer*

At the end, the model has three numbers. Each complaint adds one point two. Each year takes away a half. And there is a small start value. Now three customers come in. The first one has five complaints, and has been there for only one year. She is almost certainly gone. The next one has three complaints and five years: seventy percent. The third one has no complaints and eight years: one percent. Notice what the model says about the one in the middle. Not: he leaves. But: of ten people like him, about seven leave.

```text
5 complaints, 1 years: leaves with a chance of 100%
3 complaints, 5 years: leaves with a chance of 70%
0 complaints, 8 years: leaves with a chance of 1%
```

## How good is it?

![right on 1,000 new customers](images/how-good-is-it.svg)

*right on 1,000 new customers*

We test it on a thousand new customers. It is right for eighty-three percent of them. Is that good? Compare it with the simplest answer. If you always say that everybody leaves, you are right in fifty-seven percent. So the model has really learned something. And there is another question, which is asked too rarely: are its chances honest? We take all customers to whom it gave more than ninety percent. How many of them have left? Ninety-five percent. So when it says that it is sure, you can believe it.

```text
on 1,000 new customers: 83% right; always saying "leaves": 57%
of 321 customers with a chance above 90%, 95% have really left
```

## The decision is yours

![of 573 customers who wanted to leave](images/the-decision-is-yours.svg)

*of 573 customers who wanted to leave*

Now, whom should the company call? The model does not decide that. You could call everybody above fifty percent. That makes about six hundred calls, and reaches five hundred of the people who want to leave. Or you begin at twenty percent. That is about one hundred and seventy calls more, and you reach fifty people more. Is that worth it? It depends on what a call costs, and on what a lost customer costs. A model gives you a chance. What you do with it is a matter of money, and sometimes of fairness.

```text
call everybody above 50%: 604 calls, 502 of 573 leavers reached
call everybody above 20%: 772 calls, 552 of 573 leavers reached
```

## What to remember

![a sum, a bend, a chance](images/what-to-remember.svg)

*a sum, a bend, a chance*

To sum up. For a question with yes or no, add up what speaks for it and against it, and bend the sum into a chance between zero and one. The model learns by becoming less surprised at what really happened. Its answer is a chance, and not a verdict. Compare it with the simplest answer, and check whether its chances are honest. Where you draw the line between yes and no is up to you. Remember this little curve. A neuron in a neural network will do almost exactly the same.

```text
 -5 becomes 0.01
 -1 becomes 0.27
  0 becomes 0.50
  1 becomes 0.73
  5 becomes 0.99
```

## Everything the demo prints

```text
Three hundred customers
  1 complaints,  5.7 years: stayed
  6 complaints,  7.6 years: left
  2 complaints,  1.2 years: left
  6 complaints,  4.5 years: left
  173 of 300 have left

From any number to a chance
   -5 becomes 0.01
   -1 becomes 0.27
    0 becomes 0.50
    1 becomes 0.73
    5 becomes 0.99

Learning
  after    0 steps: average surprise 0.693
  after   10 steps: average surprise 0.452
  after  100 steps: average surprise 0.370
  after 2999 steps: average surprise 0.368
  each complaint +1.20, each year -0.51, start -0.16

Three customers
  5 complaints, 1 years: leaves with a chance of 100%
  3 complaints, 5 years: leaves with a chance of 70%
  0 complaints, 8 years: leaves with a chance of 1%

How good is it
  on 1,000 new customers: 83% right; always saying "leaves": 57%
  of 321 customers with a chance above 90%, 95% have really left

Whom to call
  call everybody above 50%: 604 calls, 502 of 573 leavers reached
  call everybody above 20%: 772 calls, 552 of 573 leavers reached
```

[Back to the project](../README.md)
