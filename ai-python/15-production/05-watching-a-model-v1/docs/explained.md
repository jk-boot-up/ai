# Watching a Model: the story

**The model has not changed. The program has not changed. And yet, it is suddenly wrong more often than right. What has happened? The world has changed.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A good start

![a map of a town where people keep building](images/a-good-start.svg)

*a map of a town where people keep building*

A shoe shop on the internet has a problem. Many parcels come back. So a small model learns to guess beforehand which ones these will be. It has seen four thousand orders from eight weeks, and knows for each one the price, the age of the customer, and the size. In week ten, it is right in seventy-eight percent of all cases. Everybody is happy, and turns to other things. That is exactly how most stories about models end. But a model is not like a chair, which you make once, and then it just stands there. It is more like a map of a town where people are always building.

```text
learned from 4,000 orders in 8 weeks
in week 10, 78% are right
```

## Compare with the past

![the age has changed, and the rest has not](images/compare-with-the-past.svg)

*the age has changed, and the rest has not*

So we hire a guard. It does not know any right answers, but it knows how the customers were in the past. It puts them into ten boxes by age, so that each box is equally full. Every week, it does the same with the new customers. If the boxes are still about equally full, all is well. In week ten, there is hardly any difference. In week twenty, the guard shouts: the age! The boxes with young people are overflowing, and those with older ones are nearly empty. The shop has advertised on the telephone, and suddenly, a lot of young people are coming.

```text
week 10: price 0.04, age 0.02, size 0.01, alarm: none
week 20: price 0.04, age 1.30, size 0.02, alarm: age
```

## An alarm is not yet a disaster

![please have a look, and stay calm](images/an-alarm-is-not-yet-a-disaster.svg)

*please have a look, and stay calm*

Is this bad now? We look at the real outcomes. Seventy-two percent are still right, in place of seventy-eight. That is a little less, but no disaster. The model had seen young people before, only not so many of them. What it has learned about them is still correct. So an alarm does not mean, repair everything at once. It means: please have a look. It is like the light in your car that tells you that it is freezing outside. You do not stop, but you drive a little more carefully.

```text
week 20, with younger customers: 72% are right
```

## The silent change

![the same people, but different habits](images/the-silent-change.svg)

*the same people, but different habits*

In week thirty, something much worse happens. The guard compares it with the week before, and says: no alarm. The customers have the same age, the prices are the same, and so are the sizes. But only thirty-six percent are right! A coin would do better. What happened? The people are the same, but they behave differently. A new shop sells cheap shoes, and people now send back the cheap ones, and not the expensive ones. The guard cannot see that. It only knows the questions, and not the answers. And as parcels come back after three weeks, we only find out in week thirty-three.

```text
week 30 compared with week 29: no alarm
but only 36% are right, in place of 73%
parcels come back after 3 weeks, so this is known in week 33
```

## Learn again

![with new examples, it is right again](images/learn-again.svg)

*with new examples, it is right again*

What helps? The model has to learn again. As soon as the first parcels from the new time have come back, we take four weeks of new orders, and train a new model with them. In week thirty-six, the old model gets thirty-eight percent, and the new one seventy-one. But do not simply throw the new one into the shop. First, let both of them run side by side, and compare. And before that, ask what has really happened. If somebody has only mixed up two columns, then the new model would diligently learn this mistake.

```text
week 36, the old model: 38% right
week 36, a new one from weeks 30 to 33: 71% right
```

## A guard who shouts too often

![whoever cries wolf too often is not believed](images/a-guard-who-shouts-too-often.svg)

*whoever cries wolf too often is not believed*

There is one more thing that you have to know about guards. We let it look at two hundred quiet weeks, in which nothing happened at all. With five hundred orders a week, it stays silent, as it should. With a hundred, it already shouts for nothing now and then. And with only thirty, it shouts in ninety-six percent of the weeks! With so few customers, the boxes are filled unevenly just by chance. You know the story of the boy who cried wolf. In the end, nobody came any more. So if there are only a few cases, collect them for longer.

```text
 30 orders a week: false alarm in 96% of the quiet weeks
100 orders a week: false alarm in 6% of the quiet weeks
500 orders a week: false alarm in 0% of the quiet weeks
```

## What to remember

![the world goes on, so keep watching](images/what-to-remember.svg)

*the world goes on, so keep watching*

To sum up. A model stays as it is, but the world does not. A guard compares new questions with those of the past, and it notices at once if other people come. But if the same people behave differently, only the real outcomes will tell you, and these often come late. So collect them, always. Do not shout too often, and look carefully before you train again. A guard like this takes only a few lines. In the next version, a finished tool does the work, with reports that you can show to others.

```text
week 30 compared with week 29: no alarm
but only 36% are right, in place of 73%
parcels come back after 3 weeks, so this is known in week 33
```

## Everything the demo prints

```text
A good start
  learned from 4,000 orders in 8 weeks
  in week 10, 78% are right

Compare with last year
  week 10: price 0.04, age 0.02, size 0.01, alarm: none
  week 20: price 0.04, age 1.30, size 0.02, alarm: age

An alarm is not yet a disaster
  week 20, with younger customers: 72% are right

The silent change
  week 30 compared with week 29: no alarm
  but only 36% are right, in place of 73%
  parcels come back after 3 weeks, so this is known in week 33

Learn again
  week 36, the old model: 38% right
  week 36, a new one from weeks 30 to 33: 71% right

A guard who shouts too often
   30 orders a week: false alarm in 96% of the quiet weeks
  100 orders a week: false alarm in 6% of the quiet weeks
  500 orders a week: false alarm in 0% of the quiet weeks
```

[Back to the project](../README.md)
