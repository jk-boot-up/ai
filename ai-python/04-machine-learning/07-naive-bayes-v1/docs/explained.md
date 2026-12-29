# Naive Bayes: the story

**Is this mail spam? Count how often each word appears in spam and in good mail, and let all words vote.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A mailbox full of rubbish

![how often each word appears](images/a-mailbox-full-of-rubbish.svg)

*how often each word appears*

You open your mailbox, and it is full of rubbish. Win money now! Cheap pills! In between, somewhere, is the mail about lunch. How could a program throw the rubbish away? Your first idea may be to write rules: if it says money, delete it. But your sister also writes about money, for the trip. So let us count. We take eight spam mails and eight good ones. The word money appears five times in spam, and once in good mail. The word lunch appears three times in good mail, and never in spam.

```text
free    4 times in spam, 1 times in good mail
money   5 times in spam, 1 times in good mail
now     4 times in spam, 0 times in good mail
lunch   0 times in spam, 3 times in good mail
report  0 times in spam, 2 times in good mail
```

## Every word gets a weight

![above zero speaks for spam](images/every-word-gets-a-weight.svg)

*above zero speaks for spam*

From these counts, each word gets a weight. If it is more common in spam, the weight is above zero. If it is more common in good mail, it is below zero. Free gets plus zero point nine. Money gets plus one point one. Lunch gets minus one point four. A small word like you is found everywhere, and gets almost zero, because it tells us nothing. So no word is forbidden, and no word is a free pass. Each one just puts a small weight on the scale, on the left or on the right.

```text
prize   +1.1
free    +0.9
money   +1.1
you     -0.3
the     -1.6
lunch   -1.4
```

## All words vote

![how likely it is spam](images/all-words-vote.svg)

*how likely it is spam*

A new mail arrives: free prize for you. We add up the weights. Free and prize speak for spam. For and you speak a little against it. The sum is clearly above zero, and the filter says: spam, with eighty percent. The next mail says: lunch at noon for you. All its words speak against spam. One percent. And now it gets exciting: free lunch! One word says spam, the other says the opposite, and lunch is a bit stronger. Thirty-nine percent. It stays in the mailbox. We would probably not have been sure either.

```text
"free prize for you": +0.9 +1.1 -0.4 -0.3: spam with 80%
"lunch at noon for you": -1.4 -1.1 -1.1 -0.4 -0.3: spam with 1%
"free lunch": +0.9 -1.4: spam with 39%
```

## Why is it called naive?

![the order of the words is lost](images/why-is-it-called-naive.svg)

*the order of the words is lost*

This method is called naive Bayes. Bayes, because it turns a question round, as we did with the medical test. We know how often spammers write free. And we want to know how likely it is spam when it says free. And naive, because it treats all words as if they had nothing to do with each other. That is wrong, of course! After cheap, the word pills comes more often than after lunch. The filter does not see that. It throws all words into a bag, and shakes it. The amazing thing is that it works anyway. We do not need the exact chance, we only need to be on the right side.

```text
"free prize for you": +0.9 +1.1 -0.4 -0.3: spam with 80%
"lunch at noon for you": -1.4 -1.1 -1.1 -0.4 -0.3: spam with 1%
"free lunch": +0.9 -1.4: spam with 39%
```

## A word that was never seen

![rare is not impossible](images/a-word-that-was-never-seen.svg)

*rare is not impossible*

There is a small trap. The word prize never appeared in a good mail. So is a good mail with this word impossible? If we took that seriously, a single word would decide everything. Your aunt writes about the prize in her garden contest, and her mail lands in the rubbish, whatever else she writes. So we use a trick. We act as if we had seen every word once more than we really did. Never becomes once. The word is still suspicious, but the others still have a say.

```text
without the extra count, "prize" in good mail has the chance 0, and one word would decide everything
with it: 0.015, and all words still have a say
```

## It learns very fast

![a hundred mails are nearly enough](images/it-learns-very-fast.svg)

*a hundred mails are nearly enough*

How many mails does it need? With only ten, it is right in seventy-seven percent of the cases. With a hundred, it is eighty-five. Three thousand hardly help any more: eighty-six. So it learns extremely fast. And it can go on learning for ever. If you click on spam, a few counters go up by one, and that is all. It has one weakness, though: it is too sure of itself. If a mail says win now three times, it counts that as three separate proofs, and claims ninety-nine point nine nine percent.

```text
learned from    10 mails: 77% right
learned from   100 mails: 85% right
learned from 3,000 mails: 86% right
```

## What to remember

![count, weigh, add](images/what-to-remember.svg)

*count, weigh, add*

To sum up. Count how often each word appears in spam, and how often in good mail. That gives each word a weight. For a new mail, add up the weights of its words. Count every word once more than you have seen it, so that nothing is impossible. The method is naive, because it forgets the order of the words. But it learns quickly, needs few examples, and is hard to beat for simple texts. Just do not believe it when it says that it is one hundred percent sure.

```text
"free prize for you": +0.9 +1.1 -0.4 -0.3: spam with 80%
"lunch at noon for you": -1.4 -1.1 -1.1 -0.4 -0.3: spam with 1%
"free lunch": +0.9 -1.4: spam with 39%
```

## Everything the demo prints

```text
Counting words
  free    4 times in spam, 1 times in good mail
  money   5 times in spam, 1 times in good mail
  now     4 times in spam, 0 times in good mail
  lunch   0 times in spam, 3 times in good mail
  report  0 times in spam, 2 times in good mail

What each word says
  prize   +1.1
  free    +0.9
  money   +1.1
  you     -0.3
  the     -1.6
  lunch   -1.4

A new mail
  "free prize for you": +0.9 +1.1 -0.4 -0.3: spam with 80%
  "lunch at noon for you": -1.4 -1.1 -1.1 -0.4 -0.3: spam with 1%
  "free lunch": +0.9 -1.4: spam with 39%

A word that was never seen
  without the extra count, "prize" in good mail has the chance 0, and one word would decide everything
  with it: 0.015, and all words still have a say

A larger mailbox
  learned from    10 mails: 77% right
  learned from   100 mails: 85% right
  learned from 3,000 mails: 86% right

Too sure of itself
  "win now": 95.4%
  "win now win now win now": 99.9886%
```

[Back to the project](../README.md)
