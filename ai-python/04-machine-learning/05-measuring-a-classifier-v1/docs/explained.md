# Measuring a Classifier: the story

**A smoke alarm that never rings is right in 98 of 100 nights. So being right is not enough.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The laziest alarm in the world

![right in 98 percent of all nights, and useless](images/the-laziest-alarm-in-the-world.svg)

*right in 98 percent of all nights, and useless*

An inventor shows you his new smoke alarm. It is right in ninety-eight of a hundred nights, he says proudly. You look inside, and the box is empty. It never rings. How can it be right so often? Because fires are rare. In five thousand nights, there were one hundred and thirteen fires. In all other nights, silence was the right answer. So this empty box is almost always right, and people would die. Whenever somebody tells you how often a program is right, ask first: how rare is the thing it is looking for?

```text
never rings found   0, missed 113, false alarms    0: right 98%, precision 0%, recall 0%
```

## Four boxes

![every night is in one of four boxes](images/four-boxes.svg)

*every night is in one of four boxes*

Let us count more carefully. Every night belongs into one of four boxes. There was a fire, and the alarm rang: found. There was a fire, and it was silent: missed. There was no fire, and it rang anyway, because of burnt toast: a false alarm. And there was no fire and no ringing: a calm night. We set our alarm to a middle value. It finds one hundred and nine fires, and misses four. But it also rings two hundred and forty times for nothing. From these four numbers, everything else follows.

```text
limit 5     found 109, missed   4, false alarms  240: right 95%, precision 31%, recall 96%
of 349 alarms, 109 were real; of 113 fires, 109 were found
```

## Two better questions

![precision, and recall](images/two-better-questions.svg)

*precision, and recall*

There are two questions that really matter. The first: when it rings, is there really a fire? It rang three hundred and forty-nine times, and one hundred and nine were real. That is thirty-one percent, and it is called precision. The other question: when there is a fire, does it ring? One hundred and nine of one hundred and thirteen were found. That is ninety-six percent, and it is called recall. Do not learn the words by heart, keep the questions. Can I believe the alarm? And can I sleep in peace?

```text
limit 5     found 109, missed   4, false alarms  240: right 95%, precision 31%, recall 96%
of 349 alarms, 109 were real; of 113 fires, 109 were found
```

## You cannot have both

![one goes up, the other goes down](images/you-cannot-have-both.svg)

*one goes up, the other goes down*

The alarm has a small screw, which sets from how much smoke on it rings. Turn it down, and it becomes very sensitive. It finds every single fire, but it rings almost two thousand times for nothing. After a week, you will take the battery out. Turn it up, and nearly every alarm is real, but about half of the fires are missed. So the more you win on one side, the more you lose on the other. The screw does not make the alarm better or worse. It only decides which kind of mistake you will make.

```text
limit 3     found 113, missed   0, false alarms 1872: right 63%, precision 6%, recall 100%, both 0.11
limit 4     found 111, missed   2, false alarms  828: right 83%, precision 12%, recall 98%, both 0.21
limit 5     found 109, missed   4, false alarms  240: right 95%, precision 31%, recall 96%, both 0.47
limit 6     found  91, missed  22, false alarms   51: right 99%, precision 64%, recall 81%, both 0.71
limit 7     found  64, missed  49, false alarms    9: right 99%, precision 88%, recall 57%, both 0.69
```

## Which mistake is worse?

![the price decides where the limit is](images/which-mistake-is-worse.svg)

*the price decides where the limit is*

So where do you set the screw? That is not a question for a computer. Ask what each mistake costs. If a missed fire is as bad as twenty false alarms, the middle position is best. If a missed fire is as bad as a thousand false alarms, you turn it far down, and you live with the ringing. For a smoke alarm in a hospital, that is right. For a spam filter it is the other way round. A bit of spam does no harm, but a lost letter does. So always think about the people who pay for the mistake.

```text
a missed fire is as bad as   20 false alarms: limit 5, 4 missed, 240 false alarms
a missed fire is as bad as 1000 false alarms: limit 3.1, 0 missed, 1750 false alarms
```

## Which alarm is the better one?

![how often is the order right?](images/which-alarm-is-the-better-one.svg)

*how often is the order right?*

And how do you compare two alarms, if each of them has such a screw? Here is a nice way. Take one night with a fire and one without, both by chance. How often does the alarm measure more smoke in the night with the fire? An alarm that only guesses gets it right in half of the cases. A perfect one always does. Ours is right in ninety-nine of a hundred pairs. This number does not depend on the screw. It says how well the alarm can tell the two apart, and that is the quality of the invention.

```text
this alarm: 0.99; an alarm that guesses: 0.50; a perfect one: 1.00
```

## What to remember

![look inside the box](images/what-to-remember.svg)

*look inside the box*

To sum up. Being right most of the time can be worth nothing, if the thing you look for is rare. Count four boxes: found, missed, false alarm, and calm. Then ask two questions. When it rings, is it real? And when it is real, does it ring? A more sensitive alarm wins on one side and loses on the other. Which mistake is worse is a question for people, not for the program. The next time somebody shows you an accuracy, you will look inside the box.

```text
limit 5     found 109, missed   4, false alarms  240: right 95%, precision 31%, recall 96%
of 349 alarms, 109 were real; of 113 fires, 109 were found
```

## Everything the demo prints

```text
Five thousand nights
  113 nights with a fire, 4887 quiet ones

The laziest alarm in the world
  never rings found   0, missed 113, false alarms    0: right 98%, precision 0%, recall 0%

Two better questions
  limit 5     found 109, missed   4, false alarms  240: right 95%, precision 31%, recall 96%
  of 349 alarms, 109 were real; of 113 fires, 109 were found

More sensitive, or less
  limit 3     found 113, missed   0, false alarms 1872: right 63%, precision 6%, recall 100%, both 0.11
  limit 4     found 111, missed   2, false alarms  828: right 83%, precision 12%, recall 98%, both 0.21
  limit 5     found 109, missed   4, false alarms  240: right 95%, precision 31%, recall 96%, both 0.47
  limit 6     found  91, missed  22, false alarms   51: right 99%, precision 64%, recall 81%, both 0.71
  limit 7     found  64, missed  49, false alarms    9: right 99%, precision 88%, recall 57%, both 0.69

What does a mistake cost
  a missed fire is as bad as   20 false alarms: limit 5, 4 missed, 240 false alarms
  a missed fire is as bad as 1000 false alarms: limit 3.1, 0 missed, 1750 false alarms

One number for all limits
  this alarm: 0.99; an alarm that guesses: 0.50; a perfect one: 1.00
```

[Back to the project](../README.md)
