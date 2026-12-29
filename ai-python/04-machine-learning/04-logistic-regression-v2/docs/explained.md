# Logistic Regression with scikit-learn: the story

**Stays, changes the plan, or leaves: one chance for each answer, and a check whether the chances are honest.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Three things can happen

![three possible endings](images/three-things-can-happen.svg)

*three possible endings*

The telephone company is back, and it has looked more closely. Customers do not only stay or leave. Some of them change to a cheaper plan. So now there are three answers. About a third stay, about a fifth change the plan, and almost a half leave. And there is one more fact about each customer: how high the monthly bill is. Somebody with a high bill may want a cheaper plan. Somebody with many complaints wants to be gone. How do we build a model that can choose between three?

```text
stays             34% of the customers
changes the plan  21% of the customers
leaves            45% of the customers
```

## A little contest

![one chance for each answer](images/a-little-contest.svg)

*one chance for each answer*

The idea is a contest. For each of the three answers, the model adds up what speaks for it. The three sums are then turned into three chances. Take a customer with one complaint, eight years, and a bill of sixty-five euros. High bill, few complaints: seventy-eight percent say that he will change the plan. Another one has six complaints, after only one year. Ninety-nine percent: she leaves. And one without complaints and with a small bill stays, with eighty-one percent.

```text
6 complaints, 1 years, bill 40: stays 1%, changes the plan 0%, leaves 99%
1 complaints, 8 years, bill 65: stays 21%, changes the plan 78%, leaves 1%
0 complaints, 9 years, bill 30: stays 81%, changes the plan 18%, leaves 1%
```

## From numbers to chances

![the chances add up to one](images/from-numbers-to-chances.svg)

*the chances add up to one*

How do three numbers become three chances? This step is called softmax, and it is worth remembering. First, each number is made positive, in such a way that larger ones grow much more than smaller ones. Then each one is divided by the sum of all. So they add up to one. For one customer, the three numbers are minus zero point two, minus zero point two, and zero point four. That becomes about a quarter, a quarter, and a half. The largest number wins, but the others still have a chance. When a language model picks its next word, it does exactly this, only with many thousands of answers.

```text
three numbers [-0.2, -0.2, 0.4] become [0.26, 0.27, 0.47]
the library says the same: True
```

## Sixty-eight percent

![right on 2,000 new customers](images/sixty-eight-percent.svg)

*right on 2,000 new customers*

On two thousand new customers, the model is right in sixty-eight percent of the cases. That does not sound like much. But remember the yardstick: whoever always says leaves is right in forty-four percent. With three answers, everything is harder than with two. And people are not machines. Two customers with the same facts can decide differently. So nobody could reach one hundred percent here, not even with a perfect model.

```text
right for 68% of 2,000 new customers; always "leaves": 44%
```

## Are the chances honest?

![what was said, and what happened](images/are-the-chances-honest.svg)

*what was said, and what happened*

A weather man says: seventy percent rain. How do you check whether he is honest? You collect all the days on which he said seventy, and count how often it rained. We do the same. The model gave about two hundred and fifty customers a chance of around seventy-one percent to leave. Sixty-nine percent of them have left. Where it said ninety-two, it was ninety-two. Where it said seven, it was seven. So its chances are honest, and you can calculate with them. Many modern networks are worse at this. They like to be too sure.

```text
 716 customers with about 7%: 7% have left
 296 customers with about 29%: 26% have left
 219 customers with about 50%: 52% have left
 248 customers with about 71%: 69% have left
 521 customers with about 92%: 92% have left
```

## What to remember

![numbers in, chances out](images/what-to-remember.svg)

*numbers in, chances out*

To sum up. With several answers, the model works out one number for each, and softmax turns them into chances that add up to one. The largest one wins, but the others are worth a look. Compare with the simplest answer before you judge a mark. And check whether the chances are honest: when it says seventy percent, it should happen in about seventy of a hundred cases. Softmax will come back at the end of every neural network in this course.

```text
three numbers [-0.2, -0.2, 0.4] become [0.26, 0.27, 0.47]
the library says the same: True
```

## Everything the demo prints

```text
Three things can happen
  stays             34% of the customers
  changes the plan  21% of the customers
  leaves            45% of the customers

One chance for each answer
  6 complaints, 1 years, bill 40: stays 1%, changes the plan 0%, leaves 99%
  1 complaints, 8 years, bill 65: stays 21%, changes the plan 78%, leaves 1%
  0 complaints, 9 years, bill 30: stays 81%, changes the plan 18%, leaves 1%

The chances add up to one
  three numbers [-0.2, -0.2, 0.4] become [0.26, 0.27, 0.47]
  the library says the same: True

How good is it
  right for 68% of 2,000 new customers; always "leaves": 44%

Are the chances honest
   716 customers with about 7%: 7% have left
   296 customers with about 29%: 26% have left
   219 customers with about 50%: 52% have left
   248 customers with about 71%: 69% have left
   521 customers with about 92%: 92% have left
```

[Back to the project](../README.md)
