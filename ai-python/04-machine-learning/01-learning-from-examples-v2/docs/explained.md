# Learning from Examples with scikit-learn: the story

**Fit, predict, score: three words that work for every model. And five exams are fairer than one.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The same apples, a ready-made toolbox

![X is the table, y is the last column](images/the-same-apples-a-ready-made-toolbox.svg)

*X is the table, y is the last column*

The apples are back. This time we do not write the learner ourselves. We use a toolbox that almost everybody uses for this. It wants the examples in a certain form. There is a table, with one row for each apple, and one column for each thing we know: how red, and how soft. By habit, this table is called big X. And there is a list with the right answers, good or bad, called small y. If you can bring your problem into this form, a table and a list of answers, then the whole toolbox is open to you.

```text
X has 200 rows and 2 columns, y has 200 answers
red  0.9, soft  2.4: bad
red  8.0, soft  5.8: good
red  0.9, soft  4.3: bad
```

## Fit and predict

![fit, then predict](images/fit-and-predict.svg)

*fit, then predict*

Every model in this toolbox has the same two commands. The first is fit. It means: here are examples with answers, learn from them. The other one is predict. It means: here is something new, what do you think? We fit a model with one hundred and fifty apples. Then we ask about a very red and firm one. The answer is: good. And we can ask how sure it is: ninety percent. That is wise, because one apple in ten is a surprise. The great thing is that these two commands stay the same, whichever model you take.

```text
learned from 150 apples, 50 are kept for the exam
an apple with red 8 and soft 2: good, 90% sure
```

## Three models, one exam

![the simplest answer is the yardstick](images/three-models-one-exam.svg)

*the simplest answer is the yardstick*

Because all models look the same from outside, comparing them is easy. We take three. One learns by heart, one draws a straight line between good and bad. And one is as stupid as possible: it always gives the most common answer. Why that one? Because it tells us what any fool can reach. Here it is sixty percent. The one that learns by heart gets one hundred percent on known apples, but eighty-two on new ones. The straight line gets eighty-five and ninety. So the line wins, and it is much better than the fool.

```text
always the same  known apples 60%, new apples 60%
by heart         known apples 100%, new apples 82%
a straight line  known apples 85%, new apples 90%
```

## One exam can be lucky

![the same model, twenty different exams](images/one-exam-can-be-lucky.svg)

*the same model, twenty different exams*

But can we trust a single exam? Let us try something. We take the same apples and the same model, but we shuffle them differently twenty times. So each time, other apples are in the exam. The marks run from seventy-eight to ninety-two percent! Nothing about the model has changed. Only the luck of the draw was different. So if you tell your boss that your model has ninety percent, and a colleague has eighty-eight, that may mean nothing at all.

```text
20 different splits of the same apples: marks from 78% to 92%
```

## Five exams are fairer than one

![each pile is the exam once](images/five-exams-are-fairer-than-one.svg)

*each pile is the exam once*

The cure is simple. Cut the apples into five piles. In the first round, pile one is the exam, and the model learns from the other four. In the next round, pile two is the exam, and so on. After five rounds, each apple has been in an exam exactly once. Then take the average. This is called cross-validation. The straight line gets eighty-six percent on average, and learning by heart gets seventy-eight. Look at the single marks as well: if they differ a lot, you know how unsure the average is.

```text
always the same  60% 60% 60% 60% 60%   on average 60%
by heart         85% 65% 78% 82% 80%   on average 78%
a straight line  90% 82% 88% 80% 90%   on average 86%
```

## What to remember

![three words that work for every model](images/what-to-remember.svg)

*three words that work for every model*

To sum up. Bring your problem into a table and a list of answers. Every model learns with fit, and answers with predict. Always compare with the simplest answer that you can think of, because that shows what a mark is worth. One exam can be lucky, so hold five, and take the average. The toolbox does the calculating, and it is very good at that. But asking the right question, about new examples and a fair exam, is still your job.

```text
learned from 150 apples, 50 are kept for the exam
an apple with red 8 and soft 2: good, 90% sure
```

## Everything the demo prints

```text
A table and a column of answers
  X has 200 rows and 2 columns, y has 200 answers
  red  0.9, soft  2.4: bad
  red  8.0, soft  5.8: good
  red  0.9, soft  4.3: bad

Fit and predict
  learned from 150 apples, 50 are kept for the exam
  an apple with red 8 and soft 2: good, 90% sure

Three models, one exam
  always the same  known apples 60%, new apples 60%
  by heart         known apples 100%, new apples 82%
  a straight line  known apples 85%, new apples 90%

One exam can be lucky
  20 different splits of the same apples: marks from 78% to 92%

Five exams
  always the same  60% 60% 60% 60% 60%   on average 60%
  by heart         85% 65% 78% 82% 80%   on average 78%
  a straight line  90% 82% 88% 80% 90%   on average 86%
```

[Back to the project](../README.md)
