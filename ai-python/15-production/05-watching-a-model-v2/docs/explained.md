# Watching a Model: the story

**Every single column looks exactly as it did last year. And yet a detective can tell the old orders from the new ones. How?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Finished tests

![the right column shouts, and only that one](images/finished-tests.svg)

*the right column shouts, and only that one*

The shoe shop again. This time, we do not build the guard ourselves, but take tests that people have been using for almost a hundred years. For numbers, such as the age, a test draws two curves, one for last year and one for this week, and measures the largest distance between them. For words, such as the colour, it simply counts. In a quiet week, all distances are tiny, and nobody shouts. Then younger customers come, and the age jumps to zero point three two. Alarm! And in another week, everybody wants red shoes. Only the colour shouts, and nothing else.

```text
a quiet week: age 0.04, price 0.02, colour 0.02; alarm: none
younger customers: age 0.32, price 0.04, colour 0.01; alarm: age
red is in fashion: age 0.05, price 0.05, colour 0.21; alarm: colour
```

## Tiny, but no accident

![real, but not worth waking anybody](images/tiny-but-no-accident.svg)

*real, but not worth waking anybody*

The test also says how likely it is that a difference is mere chance. That is useful, but it can lead you astray. Suppose the shop is huge, with sixty thousand orders. The customers are now five months older on average. With so many orders, the test is quite certain: this is no accident. And it is right. But does it matter? Nobody buys different shoes because they are five months older. So our guard asks two questions. Is it real? And is it large enough to make a difference? Only if both answers are yes does it wake somebody up.

```text
60,000 orders, and people are five months older: distance 0.015, by chance in 0.0002% of all cases
alarm: none, because it is too small to matter
```

## What no column shows

![the same dancers, but different couples](images/what-no-column-shows.svg)

*the same dancers, but different couples*

Now it becomes tricky. In the past, older customers bought dearer shoes. This week, that is over. Young people buy expensive ones, and old people cheap ones, all mixed up. But there are just as many young people as before, and just as many expensive shoes. So the test for the age says: all quiet. The test for the price says: all quiet. Both are right, and both miss it. It is like a dance at which all the couples have changed partners. If you only count the men and the women, you will not notice a thing.

```text
old and dear no longer go together: age 0.03, price 0.03, colour 0.01; alarm: none
age and price go together, before: 0.77
age and price go together, now: -0.04
```

## A detective

![a coin would be right in half of the cases](images/a-detective.svg)

*a coin would be right in half of the cases*

So we hire a detective. It is a small model, and its job is strange. It gets an order, and has to say: is this an old one, or a new one? If nothing has changed, it can only guess, and is right in half of the cases, as with a coin. In the quiet week, it manages forty-eight percent. So all is well. With the younger customers, it is seventy-two. And in the week with the mixed-up couples, in which every column was silent, it reaches sixty-six. It has noticed that something does not go together any more.

```text
a quiet week: tells old from new in 48%
younger customers: tells old from new in 72%
red is in fashion: tells old from new in 56%
old and dear no longer go together: tells old from new in 66%
```

## A report for everybody

![a page that everybody understands](images/a-report-for-everybody.svg)

*a page that everybody understands*

Notice one more thing. With the red shoes, the detective reached only fifty-six percent. That would have been too little for an alarm, but the simple test for the colour had already seen it. So both belong together, the simple tests and the detective. In the end, the guard writes a page for the browser. One line for each week, and next to it, all quiet, or have a look. No curves, and no foreign words. Because the people who have to decide what happens next are often not the ones who have written the program.

```text
a quiet week: all quiet
younger customers: have a look
red is in fashion: have a look
old and dear no longer go together: have a look
a page for the browser, with a table of 4 weeks
```

## What to remember

![column by column, and all of them together](images/what-to-remember.svg)

*column by column, and all of them together*

To sum up. Take finished tests, one for numbers and one for words. Ask whether a difference is real, and also whether it is large enough to matter. Each column by itself does not show everything. A detective that tries to tell old from new also finds connections that have broken. Use both of them together. And write a report that others can read. Our guard now sees what goes in. But a modern assistant does many things before it answers: it searches, writes, and checks. What happens in there, and what does each step cost?

```text
a quiet week: tells old from new in 48%
younger customers: tells old from new in 72%
red is in fashion: tells old from new in 56%
old and dear no longer go together: tells old from new in 66%
```

## Everything the demo prints

```text
Finished tests
  a quiet week: age 0.04, price 0.02, colour 0.02; alarm: none
  younger customers: age 0.32, price 0.04, colour 0.01; alarm: age
  red is in fashion: age 0.05, price 0.05, colour 0.21; alarm: colour

Tiny, but no accident
  60,000 orders, and people are five months older: distance 0.015, by chance in 0.0002% of all cases
  alarm: none, because it is too small to matter

What no column shows
  old and dear no longer go together: age 0.03, price 0.03, colour 0.01; alarm: none
  age and price go together, before: 0.77
  age and price go together, now: -0.04

A detective
  a quiet week: tells old from new in 48%
  younger customers: tells old from new in 72%
  red is in fashion: tells old from new in 56%
  old and dear no longer go together: tells old from new in 66%

A report for everybody
  a quiet week: all quiet
  younger customers: have a look
  red is in fashion: have a look
  old and dear no longer go together: have a look
  a page for the browser, with a table of 4 weeks
```

[Back to the project](../README.md)
