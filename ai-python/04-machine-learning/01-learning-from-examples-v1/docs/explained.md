# Learning from Examples: the story

**Two pupils learn which apples taste good. One learns by heart, one looks for a rule. An exam shows who understood it.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Which apples taste good?

![four of the two hundred apples](images/which-apples-taste-good.svg)

*four of the two hundred apples*

You stand at the market in front of a mountain of apples, and you want the good ones. How do you know which ones they are? Nobody gives you a rule. But you have tasted two hundred apples in your life, and for each one you remember how red it was, how soft it was, and whether it was good. From that, you want to learn something for the next apple. This is machine learning in one sentence: we do not write down the rule, we show examples, and the computer has to find the rule itself.

```text
red  2.4, soft  5.4: bad
red  6.0, soft  6.3: good
red  0.1, soft  8.4: bad
red  2.3, soft 10.0: bad
```

## Two pupils learn

![the same apples, two ways to learn](images/two-pupils-learn.svg)

*the same apples, two ways to learn*

Two pupils get the same apples to learn from. The first one is Memo. He learns all of them by heart: the one with this red and that soft was bad, the next one was good, and so on. One hundred and twenty apples, without a single mistake. The other one is Ruth. She is too lazy for that. She looks for a rule, and finds one: an apple is good if its red is more than its soft, plus one. That is all she remembers, one short sentence. Which of the two would you ask at the market?

```text
Memo knows 120 apples by heart
Ruth has found a rule: good if red is more than soft plus 1
```

## The wrong question

![Memo seems to be better](images/the-wrong-question.svg)

*Memo seems to be better*

First, we ask about the same apples again, the ones that they have learned from. Memo gets one hundred percent! Ruth gets only eighty-six, because some apples do not follow her rule. So Memo is better? A bad teacher would say so, and give him the prize. But think for a moment. What have we really found out? Only that Memo has a good memory. We already know how these apples taste. What we want to know is how the next apple tastes.

```text
Memo 100%, Ruth 86%
```

## The right question

![now Ruth is better](images/the-right-question.svg)

*now Ruth is better*

Now we ask about forty new apples, which neither of them has ever seen. Memo looks into his memory, finds nothing, and just says what is most common. He gets sixty-five percent. Ruth uses her rule, and gets ninety. Everything has turned round! Memo has learned, but he has understood nothing. When a model shines on what it knows and fails on what is new, people call it overfitted. It is the most common illness in machine learning, and the only way to discover it is to ask about something new.

```text
Memo 65%, Ruth 90%
```

## Three piles

![120 apples, 40 apples, 40 apples](images/three-piles.svg)

*120 apples, 40 apples, 40 apples*

So before anybody learns, we shuffle the apples, and deal three piles. The large one, with one hundred and twenty apples, is for learning. The next one, with forty, is for choosing: shall we take Memo or Ruth? The last one, also with forty, is the exam. Why do we need an extra pile for the exam? Because we have chosen with the middle one, and so it is a little used up. Perhaps Ruth was only lucky there. The exam is used once, at the very end, and never before. Keep it in a drawer, and do not peep.

```text
to learn from: 120, to choose with: 40, for the exam: 40
```

## When the exam leaks out

![too good to be true](images/when-the-exam-leaks-out.svg)

*too good to be true*

What if Memo has seen the exam questions before, by accident? Then he gets one hundred percent, and everybody is impressed. But on a thousand fresh apples, he gets fifty-nine. This happens in real projects all the time. The same photo is in both piles. Or a column gives the answer away, like the date of the refund when you ask who will complain. So here is a rule for life: if a result is too good to be true, do not celebrate. Look for the leak.

```text
Memo has seen the exam before: 100%, and on 1,000 fresh apples 59%
```

## How many examples are enough?

![it grows quickly, and then hardly at all](images/how-many-examples-are-enough.svg)

*it grows quickly, and then hardly at all*

One last question. How many apples must Ruth taste? With only five, she finds a bad rule, and gets about seventy percent. With twenty, it is eighty-four. With a hundred, it is eighty-nine, and with five hundred it is ninety. More than that is not possible, because one apple in ten is simply a surprise. So the first examples help a lot, and later ones help less and less. If you are stuck, do not always ask for more examples. Perhaps you need to look at something else: not only at red and soft, but also at the smell.

```text
  5 apples to learn from: Ruth gets 71%
 20 apples to learn from: Ruth gets 84%
100 apples to learn from: Ruth gets 89%
500 apples to learn from: Ruth gets 90%
```

## What to remember

![on which examples was it tested?](images/what-to-remember.svg)

*on which examples was it tested?*

To sum up. In machine learning, you show examples, and the computer finds the rule. Learning by heart is not understanding. So always ask about something new. Make three piles before you begin: one for learning, one for choosing, and one for the exam. The exam stays in the drawer until the end. If a result is too good to be true, look for a leak. And if somebody tells you proudly how good a model is, you now know what to ask: on which examples?

```text
Memo 65%, Ruth 90%
```

## Everything the demo prints

```text
Two hundred apples
  red  2.4, soft  5.4: bad
  red  6.0, soft  6.3: good
  red  0.1, soft  8.4: bad
  red  2.3, soft 10.0: bad

Three piles
  to learn from: 120, to choose with: 40, for the exam: 40

Two pupils learn
  Memo knows 120 apples by heart
  Ruth has found a rule: good if red is more than soft plus 1

Asked about the apples they have learned from
  Memo 100%, Ruth 86%

Asked about new apples
  Memo 65%, Ruth 90%

The exam
  Ruth was chosen; on apples that nobody has touched so far: 98%

When the exam questions leak out
  Memo has seen the exam before: 100%, and on 1,000 fresh apples 59%

How many examples are enough
    5 apples to learn from: Ruth gets 71%
   20 apples to learn from: Ruth gets 84%
  100 apples to learn from: Ruth gets 89%
  500 apples to learn from: Ruth gets 90%
```

[Back to the project](../README.md)
