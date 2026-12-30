# Distillation: the story

**A good teacher does not only say, this is an eight. They say, it is an eight, but it looks almost like a four.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A big teacher

![it knows a lot, but it is heavy](images/a-big-teacher.svg)

*it knows a lot, but it is heavy*

There are teachers who know everything, but whose lessons take for ever. Our large network is like that. It reads handwritten digits, and is right in ninety-nine percent of the cases. But it has nineteen thousand weights, and they all have to work for every single digit. For a watch or an old telephone, that would be too much. We would like to have a small network that is just as good. Can the teacher pass on its knowledge? It cannot simply hand over its weights, because they do not fit into the small head.

```text
19,210 weights, 99.0% right in the exam
```

## What the teacher really thinks

![doubts say more than an answer](images/what-the-teacher-really-thinks.svg)

*doubts say more than an answer*

Let us ask the teacher about one single digit. In the textbook, it says: this is an eight. That is all. But the teacher says more. An eight, with sixty-one percent, but thirty-eight percent for a four. So this eight is written in such a way that it looks almost like a four. How much there is in this answer! It says which digits resemble each other. If we make the shares a little warmer, we also see the small ones: a bit of a one, a bit of a six. Such doubts are not a weakness. They are the most valuable thing that the teacher has.

```text
the right answer is 8
warmth 1: 8: 61%, 4: 38%, 1: 1%, 6: 0%
warmth 4: 8: 33%, 4: 29%, 1: 12%, 6: 9%
```

## A small pupil

![thoughts are worth more than answers](images/a-small-pupil.svg)

*thoughts are worth more than answers*

The pupil has twenty-one times fewer weights. First, it learns alone, from sixty pictures with the right answers. It comes to eighty-four percent. Then it learns from the same sixty pictures, but this time, it gets the thoughts of the teacher. Eighty-eight percent. It is the same number of pictures, but there is more in each of them. And now the best thing about it. The teacher can say something about any picture, even if nobody knows the right answer. With one thousand three hundred pictures, the pupil reaches almost ninety-seven percent. That is nearly as good as the teacher.

```text
the pupil has 910 weights, 21 times fewer than the teacher
only the answers of 60 pictures                  84.2% right
the thoughts of the teacher about the same 60    87.9% right
the thoughts of the teacher about 1,300 pictures 96.7% right
```

## How small may it be?

![below a certain size, no teacher helps](images/how-small-may-it-be.svg)

*below a certain size, no teacher helps*

How small can the pupil get? With two hundred and thirty-five weights, it is overtaxed, and only right in seventy-nine percent. With twice as many, it is ninety-four. With nine hundred, almost ninety-seven. And with one thousand eight hundred, nearly ninety-eight, although it is still ten times smaller than the teacher. So there is a limit. Below it, the best teacher is of no help, because the head is simply full. Above it, each further weight brings only a little. So you look for the place where it becomes flat, and take that.

```text
  235 weights: 78.7% right, the same answer as the teacher in 78.3%
  460 weights: 94.2% right, the same answer as the teacher in 94.0%
  910 weights: 96.8% right, the same answer as the teacher in 97.4%
1,810 weights: 97.8% right, the same answer as the teacher in 98.4%
```

## A digit that it has never seen

![put together from small remarks](images/a-digit-that-it-has-never-seen.svg)

*put together from small remarks*

And now an experiment that is hard to believe. We take all the threes out of the pictures. The pupil never gets to see a single one. If it learns from plain answers, it does not recognise any three in the exam, of course. Zero percent. But if it learns from the thoughts of the teacher, it recognises forty-four percent of them! How is that possible? With many an eight or a nine, the teacher had said, this looks a little like a three. From all these small remarks, the pupil has put together what a three must look like.

```text
never seen a 3, with answers                         0% of the threes recognised
never seen a 3, with the thoughts of the teacher    44% of the threes recognised
```

## What to remember

![learn from the doubts](images/what-to-remember.svg)

*learn from the doubts*

To sum up. A large network can teach a small one, and the pupil becomes nearly as good, with only a fraction of the weights. It does not learn from right and wrong, but from how sure the teacher is about everything. In these doubts, there is much more knowledge than in a plain answer. And the teacher can comment on any number of new pictures. This is how many small language models came about, too, those that run on a telephone. How a small writer learns from a big one is what we will see next.

```text
the pupil has 910 weights, 21 times fewer than the teacher
only the answers of 60 pictures                  84.2% right
the thoughts of the teacher about the same 60    87.9% right
the thoughts of the teacher about 1,300 pictures 96.7% right
```

## Everything the demo prints

```text
A big teacher
  19,210 weights, 99.0% right in the exam

What the teacher really thinks
  the right answer is 8
  warmth 1: 8: 61%, 4: 38%, 1: 1%, 6: 0%
  warmth 4: 8: 33%, 4: 29%, 1: 12%, 6: 9%

A small pupil with few answers
  the pupil has 910 weights, 21 times fewer than the teacher
  only the answers of 60 pictures                  84.2% right
  the thoughts of the teacher about the same 60    87.9% right
  the thoughts of the teacher about 1,300 pictures 96.7% right

How small can the pupil be
    235 weights: 78.7% right, the same answer as the teacher in 78.3%
    460 weights: 94.2% right, the same answer as the teacher in 94.0%
    910 weights: 96.8% right, the same answer as the teacher in 97.4%
  1,810 weights: 97.8% right, the same answer as the teacher in 98.4%

Even if one digit is missing
  never seen a 3, with answers                         0% of the threes recognised
  never seen a 3, with the thoughts of the teacher    44% of the threes recognised
```

[Back to the project](../README.md)
