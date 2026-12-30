# Model Selection with scikit-learn: the story

**Four consultants, three ways to search, and the question that is worth more than all of them.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Four consultants

![the same ten exams for everybody](images/four-consultants.svg)

*the same ten exams for everybody*

The owner of a restaurant wants to know which guests will come back. Four consultants offer their help, and each one swears by a different model. She lets all of them take the same ten exams. Logistic regression reaches seventy-three percent, and the nearest neighbours seventy-six. The forest and the support vectors both get seventy-eight. But these marks vary by about five points from exam to exam. So between the last three, there is no clear winner. An honest answer is: these are equally good, as far as we know.

```text
logistic regression  73%, give or take 5 points
nearest neighbours   76%, give or take 6 points
forest               78%, give or take 4 points
support vectors      78%, give or take 6 points
```

## Every corner, or darts?

![a full grid, and a few random darts](images/every-corner-or-darts.svg)

*a full grid, and a few random darts*

The support vectors have two settings, and they can still be tuned. The thorough way is a grid: eight values for one, times eight for the other. That is sixty-four attempts, and each has five exams. The lazy way is to throw twenty darts at the board, and see where it is good. The surprise is that the darts are just as good, with a third of the work. Usually there is a whole region that is good, and with a few darts you surely hit it somewhere.

```text
every corner      64 full tries: 78.7% with C 37, gamma 0.014
random darts      20 full tries: 78.8% with C 1.9, gamma 0.07
a knockout cup     7 full tries: 76.9% with C 1.9, gamma 0.07
```

## The knockout cup

![many begin, and few go on](images/the-knockout-cup.svg)

*many begin, and few go on*

It gets even cheaper with a knockout cup. Twenty-seven candidates begin, but each one may learn from only fifty guests. That is quickly done. Only the best third goes on, and now gets three times as many guests. Then again. In the end, three are left, and only these cost real work. All in all, it is as much work as seven full attempts, in place of sixty-four. There is a risk, of course. Somebody who needs a lot of data to shine is thrown out in the first round.

```text
every corner      64 full tries: 78.7% with C 37, gamma 0.014
random darts      20 full tries: 78.8% with C 1.9, gamma 0.07
a knockout cup     7 full tries: 76.9% with C 1.9, gamma 0.07
```

## Was it worth it?

![almost the same, whatever we did](images/was-it-worth-it.svg)

*almost the same, whatever we did*

Now the final exam, with more than two thousand new guests. Without any search, the support vectors get seventy-eight point eight percent. After the thorough grid it is seventy-eight point zero. After the darts and the cup, seventy-nine point zero. So we have searched and searched, and gained almost nothing! That happens more often than people like to admit. Good libraries have good settings from the start. Search a little, but do not expect a miracle.

```text
without any search: 78.8%
every corner    78.0%
random darts    79.0%
a knockout cup  79.0%
```

## How honest was the promise?

![the number that you may tell others](images/how-honest-was-the-promise.svg)

*the number that you may tell others*

The search had promised seventy-eight point eight percent. An exam around the whole search says seventy-six point eight. The difference is small this time, because we only tried twenty settings, and all the good ones are similar. But the outer exam is the number that you may tell others. In the library, that is one single line: you put the whole search into the exam, as if it were a model. And in a certain way, it is one.

```text
the search says 78.8%
an exam around the search says 76.8%
```

## The better question

![still rising: more examples help](images/the-better-question.svg)

*still rising: more examples help*

There is a question that is worth more than any search. Would more examples help? We let the model learn from seventy-five guests, and it gets seventy-three percent. With one hundred and fifty, it is seventy-four, with three hundred seventy-six, and with six hundred, seventy-nine. It is still rising! So the owner should not hire a fifth consultant. She should ask more guests. If the curve were flat, more guests would not help, and she would need better questions instead.

```text
 75 guests: 73% on new ones
150 guests: 74% on new ones
300 guests: 76% on new ones
600 guests: 79% on new ones
```

## What to remember

![a little searching, and better data](images/what-to-remember.svg)

*a little searching, and better data*

To sum up. Give all models the same exams, and look at how much the marks vary, before you name a winner. To search for settings, random darts are nearly always enough, and a knockout cup is cheaper still. Put an exam around the search, and only believe that one. And do not search for ever. Look at whether more examples would help, and which columns are missing. You have now met all the classic models. Next, we build a machine that finds its own columns: a neural network.

```text
without any search: 78.8%
every corner    78.0%
random darts    79.0%
a knockout cup  79.0%
```

## Everything the demo prints

```text
Four consultants
  logistic regression  73%, give or take 5 points
  nearest neighbours   76%, give or take 6 points
  forest               78%, give or take 4 points
  support vectors      78%, give or take 6 points

Three ways to search
  every corner      64 full tries: 78.7% with C 37, gamma 0.014
  random darts      20 full tries: 78.8% with C 1.9, gamma 0.07
  a knockout cup     7 full tries: 76.9% with C 1.9, gamma 0.07

The final exam
  without any search: 78.8%
  every corner    78.0%
  random darts    79.0%
  a knockout cup  79.0%

How honest was the promise
  the search says 78.8%
  an exam around the search says 76.8%

Would more examples help
   75 guests: 73% on new ones
  150 guests: 74% on new ones
  300 guests: 76% on new ones
  600 guests: 79% on new ones
```

[Back to the project](../README.md)
