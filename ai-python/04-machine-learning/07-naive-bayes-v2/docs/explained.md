# Naive Bayes with scikit-learn: the story

**Bill, delivery or password? Each letter to a company finds its drawer, after only a few examples.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Three drawers

![somewhere in the letter is the part that matters](images/three-drawers.svg)

*somewhere in the letter is the part that matters*

You work in the post room of a company. Every letter has to go into one of three drawers. Bill, for those who complain about money. Delivery, for those who wait for a parcel. And password, for those who cannot log in. People write what they like: hello, please help, the driver did not ring, best wishes. In between, there is always the part that matters. And sometimes one letter speaks of two things at once. After three hundred letters, you know the work. Could a program learn it from them?

```text
delivery: again please help driver did not ring parcel has not arrived
delivery: good morning delivery was too late the box arrived broken i am very unhappy
password: best wishes reset link does not work log in fails every time please help
```

## Texts become a table

![a row for each letter, a column for each word](images/texts-become-a-table.svg)

*a row for each letter, a column for each word*

A model wants numbers in a table. So how does a letter become a row? We make one column for each word that appears anywhere. That gives eighty-two columns. In each row we count how often each word comes in this letter. Most words do not appear, so eighty-five percent of the table is zero. The library stores only what is not zero, and that saves a lot of memory. Such a row is called a bag of words. We know what is inside, but the order is gone.

```text
300 letters, 82 different words, only 15% of the table is not zero
```

## Ninety-five of a hundred

![2,000 new letters](images/ninety-five-of-a-hundred.svg)

*2,000 new letters*

The program learns from the three hundred letters, and then sorts two thousand new ones. Ninety-five of a hundred go into the right drawer. Whoever guesses blindly gets thirty-three. And we can ask it what it has looked at. For the bill, the strongest words are payment, invoice and amount. For the password, they are cannot, log in, and password itself. That makes sense. If there were strange words in this list, such as the name of one single customer, we should be worried.

```text
95% of 2,000 new letters go into the right drawer; guessing: 33%
bill      the strongest words: payment, invoice, arrive, amount
delivery  the strongest words: delivery, address, shows, nothing
password  the strongest words: cannot, in, log, password
```

## A letter that is not clear

![not sure: a person should look at it](images/a-letter-that-is-not-clear.svg)

*not sure: a person should look at it*

Here is a difficult one. Hello, the parcel never came, and I want a refund. Which drawer? Parcel belongs to the delivery, and refund belongs to the bill. The program says: delivery with forty-seven percent, bill with forty-one, and password with twelve. That is a good answer, because it is honest. In real life, you would build it like this. If the program is sure, the letter goes straight into the drawer. If it is not, a person looks at it. So the easy letters are quick, and nobody gets angry about the hard ones.

```text
hello the parcel never came and i want a refund
bill 41%, delivery 47%, password 12%
```

## Ahead with few examples

![few examples: the simple idea wins](images/ahead-with-few-examples.svg)

*few examples: the simple idea wins*

Is there something better? We let logistic regression compete, which you know already. With three hundred letters, it is a tiny bit better: ninety-five point one, against ninety-four point six. But let us take only ten letters to learn from. Then naive Bayes gets seventy percent, and its rival only fifty-two. Why? The naive one makes a strong and simple assumption about the world. It is a bit wrong, but it saves a lot of learning. With few examples, a simple idea is better than a free mind. With many examples, it turns round.

```text
 10 letters: naive Bayes 70%, logistic regression 52%
 30 letters: naive Bayes 92%, logistic regression 90%
100 letters: naive Bayes 94%, logistic regression 95%
```

## What to remember

![small, quick, and good enough for many tasks](images/what-to-remember.svg)

*small, quick, and good enough for many tasks*

To sum up. A text becomes a row of numbers when you count its words. Naive Bayes learns from that in a moment, and sorts letters with astonishing success. Look at the strongest words, to see whether it has learned something sensible. Let people look at the letters where it is not sure. With few examples, the simple method is ahead, and with many, others catch up. Before you call a giant language model to sort your mail, try these two lines first.

```text
95% of 2,000 new letters go into the right drawer; guessing: 33%
bill      the strongest words: payment, invoice, arrive, amount
delivery  the strongest words: delivery, address, shows, nothing
password  the strongest words: cannot, in, log, password
```

## Everything the demo prints

```text
Letters and drawers
  delivery: again please help driver did not ring parcel has not arrived
  delivery: good morning delivery was too late the box arrived broken i am very unhappy
  password: best wishes reset link does not work log in fails every time please help

Words become columns
  300 letters, 82 different words, only 15% of the table is not zero

The drawers
  95% of 2,000 new letters go into the right drawer; guessing: 33%
  bill      the strongest words: payment, invoice, arrive, amount
  delivery  the strongest words: delivery, address, shows, nothing
  password  the strongest words: cannot, in, log, password

One letter
  hello the parcel never came and i want a refund
  bill 41%, delivery 47%, password 12%

Small changes, and a rival
  counted words        94.6%
  weighed words        94.8%
  words and pairs      94.2%
  logistic regression  95.1%

With very few examples
   10 letters: naive Bayes 70%, logistic regression 52%
   30 letters: naive Bayes 92%, logistic regression 90%
  100 letters: naive Bayes 94%, logistic regression 95%
```

[Back to the project](../README.md)
