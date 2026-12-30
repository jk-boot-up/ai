# Experiment Tracking: the story

**Mia and Tom are looking for the best settings together. In the morning, everybody can see what the other one tried at night.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A notebook for two

![no more little notes](images/a-notebook-for-two.svg)

*no more little notes*

Mia and Tom want to predict how much ice cream will be sold. Mia tries out simple curves during the day, and Tom tries more flexible ones in the evening. In the past, they would have sent each other little notes: I think my third one was quite good. Now, both of them write into the same notebook. For each attempt, it says who made it, with which settings, and with which data. There are twelve so far, six by each of them. And the notebook confirms that all of them used the same data. Otherwise, they would be comparing apples with pears.

```text
12 attempts, 6 by Mia and 6 by Tom
all with the same data: yes
```

## The best three

![three places for Tom, but how far apart are they?](images/the-best-three.svg)

*three places for Tom, but how far apart are they?*

In the morning, they sit down over coffee and open the list. At the top, there is an attempt by Tom with five bends. It is off by eight point two five. After that come two with twelve bends, off by eight point three eight, and eight point four four. By hand, we were nearly fooled by luck, because some days are easier to guess than others. So this time, every attempt had to take five exams, each with different days, and the notebook shows the average. Tom is proud. He has the first three places! But are they really different, or are they all the same?

```text
 5 bends, calm 0.001  off by 8.25, by Tom
12 bends, calm 0.001  off by 8.38, by Tom
12 bends, calm 0.1    off by 8.44, by Tom
```

## Ask the notebook

![failed attempts are knowledge, too](images/ask-the-notebook.svg)

*failed attempts are knowledge, too*

After a few weeks, there are not twelve attempts in it, but twelve hundred. Nobody scrolls through that. So you ask. Which attempts are off by less than eight and a half? Three. Which of those have twelve bends? Two. And which ones by Mia were off by more than twelve? Four. Poor Mia. But that is not a disgrace, it is knowledge. Now everybody knows that a straight line will not do for ice cream, and nobody has to try it again. Failed attempts are worth just as much as good ones, as long as somebody has written them down.

```text
metrics.off < 8.5: 3 attempts
params.bends = '12' and metrics.off < 8.5: 2 attempts
tags.who = 'Mia' and metrics.off > 12: 4 attempts
```

## Good enough, and simple

![of those that are close, take the simplest](images/good-enough-and-simple.svg)

*of those that are close, take the simplest*

Which one do they take? The best one is off by eight point two five. But its five exams differ among themselves by zero point seven. So anything that is only a few tenths worse may just have been unlucky. There is a good rule for that. Look at everything that is hardly worse than the best one, and take the simplest of these. Here, that is the attempt with five bends. This time, it is the winner itself. With twelve bends, it would be more complicated, and no better. Simple models are easier to understand, they are quicker, and they have fewer nasty surprises.

```text
the best is off by 8.25, and its five exams differ by 0.71
the choice: 5 bends, calm 0.001, off by 8.25
```

## Out of the cupboard

![the very same model, and not a similar one](images/out-of-the-cupboard.svg)

*the very same model, and not a similar one*

Now they need the model itself. In the past, somebody would have had to train it again, and hope that the same thing comes out. But the notebook has put it into a cupboard, next to the attempt. They take it out. It has six weights, and on a warm day, it says eighty-eight ice creams. It is really the same model that was measured, and not a similar one. That sounds like a small thing. But in many companies, nobody knows any more which file belongs to which result. If you can always answer this question, you are already ahead of many.

```text
the model of this attempt has 6 weights
on a warm day, it says: 88 ice creams
```

## What to remember

![one notebook for all, and simple choices](images/what-to-remember.svg)

*one notebook for all, and simple choices*

To sum up. A finished notebook keeps attempts, settings, results and models in one place, for the whole team. Give each attempt several exams, so that luck does not decide. Ask questions, and do not scroll. Do not just take the winner, but the simplest one that is good enough. Keep the failed ones, because they save the others work. And always get the model out of the same cupboard that the number came from. So now we know which settings led to a result. But a result also depends on the data. And what if those suddenly change, without anybody noticing?

```text
 5 bends, calm 0.001  off by 8.25, by Tom
12 bends, calm 0.001  off by 8.38, by Tom
12 bends, calm 0.1    off by 8.44, by Tom
```

## Everything the demo prints

```text
A notebook for two
  12 attempts, 6 by Mia and 6 by Tom
  all with the same data: yes

The best three
   5 bends, calm 0.001  off by 8.25, by Tom
  12 bends, calm 0.001  off by 8.38, by Tom
  12 bends, calm 0.1    off by 8.44, by Tom

Ask the notebook
  metrics.off < 8.5: 3 attempts
  params.bends = '12' and metrics.off < 8.5: 2 attempts
  tags.who = 'Mia' and metrics.off > 12: 4 attempts

The simplest one that is good enough
  the best is off by 8.25, and its five exams differ by 0.71
  the choice: 5 bends, calm 0.001, off by 8.25

Out of the cupboard
  the model of this attempt has 6 weights
  on a warm day, it says: 88 ice creams
```

[Back to the project](../README.md)
