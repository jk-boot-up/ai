# Evaluation: the story

**One question says that the new version is wonderful. Twenty-four questions say that it is a little better, and in two places worse. Which one do you believe?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## It works now!

![one question, and everybody is happy](images/it-works-now.svg)

*one question, and everybody is happy*

The assistant with the staff handbook has a new version. The pages now stand next to the rules. How much may a hotel cost? The old version said: the handbook says nothing about that. The new one says: up to one hundred and twenty euros. Wonderful! A colleague is already ready to release it. We know this feeling, and it is dangerous. For the hotel is exactly the question that we had been repairing all the time. Of course it is right now. But what about all the others? Nobody has looked. So we do not celebrate yet, and write an exam.

```text
old: The handbook says nothing about that.
new: A hotel may cost up to 120 euros a night.
```

## The same exam for both

![better, but only by two](images/the-same-exam-for-both.svg)

*better, but only by two*

We collect twenty-four questions about the handbook. For each one, we write down which word must be in a right answer. Seven of them are tricks: about cats, about lunch, about a place to park. The only right answer to those is that nothing is written about it. Without such tricks, an assistant that cheerfully invents everything would look perfect. Now both versions take the same exam. The old one gets eighteen right, and the new one gets twenty. So it is better! But only by two, and not as miraculous as we had thought with the hotel.

```text
old: 18 of 24 right
new: 20 of 24 right
```

## Better, and worse

![two more in total, and two were lost](images/better-and-worse.svg)

*two more in total, and two were lost*

Two more, that sounds like a small step forward. But look at the questions one by one. Four have become right: the hotel, the laptop, the bicycle, and the holidays that are left over. And two that were right before are now wrong! How many days of holiday are there in the first year? How early do I tell my team? If you only read the total, you never notice this. But a new colleague, who asks about the first year, notices it at once. So always read both lists. What has become better, and above all, what has become worse?

```text
better now: Until when can I use holidays that are left over?
better now: How much may a hotel cost?
better now: When do I get a new laptop?
better now: How often can I get a bicycle?
worse now:  How many days of holiday are there in the first year?
worse now:  How early do I tell my team that I will be at home?
```

## What if it was only luck?

![small exams mostly show chance](images/what-if-it-was-only-luck.svg)

*small exams mostly show chance*

Is the new version really better, or were these questions just lucky? We can find that out, without asking the model again. We draw small exams at random from the big one, a thousand times. With only three questions, the new version looks better in just a third of the exams. Usually, both look equal. With twenty-four questions, it is ahead in seventy-five percent. But in twelve percent of the cases, the old one would still have won! So we may say: it is probably better. We may not say: it is certainly better. For that, we need more questions.

```text
 3 questions: the new one looks better in 342 of 1000 exams, equal in 493, worse in 165
 6 questions: the new one looks better in 474 of 1000 exams, equal in 345, worse in 181
12 questions: the new one looks better in 592 of 1000 exams, equal in 229, worse in 179
24 questions: the new one looks better in 753 of 1000 exams, equal in 122, worse in 125
```

## Who corrects the teacher?

![the teacher has to pass an exam first](images/who-corrects-the-teacher.svg)

*the teacher has to pass an exam first*

Correcting is boring. Why not let a language model do it? Many people do that. We give it the question, the answer, and the decisive word, and ask: right or wrong? Then we compare its marks with ours. It agrees with us eleven times of twenty-four. That is worse than tossing a coin! It was never too kind, but thirteen times it marked a right answer as wrong. With this teacher, we would have thrown away a good version. A larger model does this job much better. But the rule remains: before a model may mark others, it has to pass an exam itself.

```text
the teacher agrees with us 11 times of 24, is too kind 0 times, and too strict 13 times
```

## An exam that grows

![every complaint makes the exam better](images/an-exam-that-grows.svg)

*every complaint makes the exam better*

How do you begin? Not with a hundred questions. Take ten, today. Real questions from real people are the best ones. And then the exam grows by itself. Whenever somebody complains about a wrong answer, this question goes on the list. So the same mistake can never come back unnoticed. Mark with a simple check in Java wherever you can. Is the number in it? That is fast, costs nothing, and is never in a bad mood. And let the exam run before each release, like any other test. In a year, it is the most valuable thing in the whole project.

```text
old: 18 of 24 right
new: 20 of 24 right
```

## What to remember

![count it, do not feel it](images/what-to-remember.svg)

*count it, do not feel it*

To sum up. With language models, nothing is simply green or red. So give the old and the new version the same exam. Include questions that deserve a no. Read which ones have become better, and which ones have become worse, and not only the total. Ask yourself how much of it is luck, and collect more questions if the lead is small. Do not trust a teacher that you have not checked. And take each complaint into your exam. This is the difference between, I have a good feeling, and, I know it. And with that, this chapter ends.

```text
old: 18 of 24 right
new: 20 of 24 right
```

## Everything the demo prints

```text
Trying it once
  old: The handbook says nothing about that.
  new: A hotel may cost up to 120 euros a night.

The same exam for both
  old: 18 of 24 right
  new: 20 of 24 right

Better and worse
  better now: Until when can I use holidays that are left over?
  better now: How much may a hotel cost?
  better now: When do I get a new laptop?
  better now: How often can I get a bicycle?
  worse now:  How many days of holiday are there in the first year?
  worse now:  How early do I tell my team that I will be at home?

With fewer questions
   3 questions: the new one looks better in 342 of 1000 exams, equal in 493, worse in 165
   6 questions: the new one looks better in 474 of 1000 exams, equal in 345, worse in 181
  12 questions: the new one looks better in 592 of 1000 exams, equal in 229, worse in 179
  24 questions: the new one looks better in 753 of 1000 exams, equal in 122, worse in 125

A model as the teacher
  the teacher agrees with us 11 times of 24, is too kind 0 times, and too strict 13 times
```

[Back to the project](../README.md)
