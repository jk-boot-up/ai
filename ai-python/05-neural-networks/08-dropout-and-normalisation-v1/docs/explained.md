# Dropout and Normalisation: the story

**In every training, half of the players stay at home. And everybody must speak equally loudly.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The star player

![in every training, others stay at home](images/the-star-player.svg)

*in every training, others stay at home*

A football team has a star. Everybody passes the ball to him, and he scores. That works well, until he is ill one day. Then nobody knows what to do. A clever coach has an idea. In every training, she draws lots, and half of the players stay at home. It is a different half each time. So nobody can rely on the star, and everybody has to learn to score. In a network, it is the same. Sometimes many neurons lean on a single one that has learned something by heart. So we send some of them home at random.

```text
in training:  2, 2, 0, 2, 0, 0, 2, 0
in the match: 1, 1, 1, 1, 1, 1, 1, 1
the sum on average over 10,000 trainings: 8.0
```

## In the match, all of them play

![those who are there count double](images/in-the-match-all-of-them-play.svg)

*those who are there count double*

In the match, all of them play, of course. But careful! If twice as many are suddenly on the field, everything is twice as loud, and the next layer gets confused. So those who come to training have to count double. With eight neurons, four stay at home, and the other four say two in place of one. The sum is eight on average, just as in the match. So there are two modes, training and match, and a switch between them. Remember this switch, for it is often forgotten.

```text
in training:  2, 2, 0, 2, 0, 0, 2, 0
in the match: 1, 1, 1, 1, 1, 1, 1, 1
the sum on average over 10,000 trainings: 8.0
```

## Does it help?

![a little better, and much less often sure and wrong](images/does-it-help.svg)

*a little better, and much less often sure and wrong*

We let two networks predict whether a match is won. They have only three hundred old matches to learn from, but thousands of weights. Both know the old ones by heart, one hundred percent. With new matches, the first is right in seventy-seven percent, and the one that was trained with half a team in seventy-nine. That is only a little better. But look at the surprise: it falls from one point two five to zero point eight six. So the second one is less often sure and wrong at the same time. That is worth a lot.

```text
0% at home: known matches 100%, new ones 77%, surprise 1.25
50% at home: known matches 100%, new ones 79%, surprise 0.86
```

## Everybody equally loud

![the same volume for everybody](images/everybody-equally-loud.svg)

*the same volume for everybody*

Now to the other trick. In the team, one player shouts a hundred, a hundred and two, a hundred and four. Another whispers zero point zero one, zero point zero three, zero point zero two. Nobody hears the quiet one, although he may have something important to say. So we give both of them the same volume. For each neuron, we take the average of the handful away, and divide by the spread. Afterwards, both speak between about minus one and plus one. Now you hear both, and you can compare them.

```text
before: [100.0, 102.0, 104.0] and [0.01, 0.03, 0.02]
after:  [-1.2, 0.0, 1.2] and [-1.1, 1.1, 0.0]
```

## A bad start is forgiven

![the volume is set anew in each layer](images/a-bad-start-is-forgiven.svg)

*the volume is set anew in each layer*

What is that good for? Do you remember the whisper through the row of children? If the starting weights have the wrong size, the signal dies away. If every layer sets the volume anew, that cannot happen any more. With a good start, both networks are right in eighty-two percent. If the weights are far too small at the start, the plain one is at fifty-one percent, so it is only guessing. With equal volume, it is eighty-five. Not everything is healed, though: with weights that are far too large, it does not help here.

```text
good start     plain 82%, with norm 82%
far too small  plain 51%, with norm 85%
far too large  plain 76%, with norm 76%
```

## If there is only one

![one example is enough for itself](images/if-there-is-only-one.svg)

*one example is enough for itself*

There is a catch. For the average, you need a handful. But in the match, perhaps only one single example comes. Then we use the averages that we have remembered during training. This is the switch again! There is also another way: take the average within the example itself, over all its neurons. Then you do not need anybody else, and training and match are the same. One, two, three, six becomes minus one point one, minus zero point five, zero and one point six. All large language models do it in this way.

```text
a single example [1, 2, 3, 6] becomes [-1.1, -0.5, 0.0, 1.6]
```

## What to remember

![two small tricks for large networks](images/what-to-remember.svg)

*two small tricks for large networks*

To sum up. If neurons stay at home at random while learning, no one can rely on a single star, and the network learns less by heart. If all neurons are made equally loud, the signal does not die away, and even a bad start is often forgiven. Both of them know two modes, training and match, and you must not forget the switch between them. Only the form that takes the average within a single example does not need a switch. That is why you find it in all language models.

```text
in training:  2, 2, 0, 2, 0, 0, 2, 0
in the match: 1, 1, 1, 1, 1, 1, 1, 1
the sum on average over 10,000 trainings: 8.0
```

## Everything the demo prints

```text
Some stay at home
  in training:  2, 2, 0, 2, 0, 0, 2, 0
  in the match: 1, 1, 1, 1, 1, 1, 1, 1
  the sum on average over 10,000 trainings: 8.0

A team that does not depend on one player
  0% at home: known matches 100%, new ones 77%, surprise 1.25
  50% at home: known matches 100%, new ones 79%, surprise 0.86

Everybody equally loud
  before: [100.0, 102.0, 104.0] and [0.01, 0.03, 0.02]
  after:  [-1.2, 0.0, 1.2] and [-1.1, 1.1, 0.0]

A bad start is forgiven
  good start     plain 82%, with norm 82%
  far too small  plain 51%, with norm 85%
  far too large  plain 76%, with norm 76%

Within each example
  a single example [1, 2, 3, 6] becomes [-1.1, -0.5, 0.0, 1.6]
```

[Back to the project](../README.md)
