# Long Short-Term Memory with PyTorch: the story

**How much electricity will the town need in an hour? Three memories compete, and one of them dreams of tomorrow.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## How much electricity?

![five days in the life of a town](images/how-much-electricity.svg)

*five days in the life of a town*

You run the power station of a small town. If you make too little, it gets dark. If you make too much, it is wasted. So you must know how much will be needed in an hour. At four in the night, everybody is asleep, and it is zero point nine. At seven in the evening, people cook and watch television, and it is three point four. On weekends it is less, and in cold weeks more. And there is always a bit of chance in it. All of this comes one after another, hour by hour, just like words in a sentence.

```text
5,040 hours; at four in the night 0.9, at seven in the evening 3.4
```

## First, two very simple guesses

![every network has to beat this](images/first-two-very-simple-guesses.svg)

*every network has to beat this*

Before we bring in a network, we make two very simple guesses. The same as an hour ago: that is wrong by zero point two two on average. The same as yesterday at this time: zero point two nine. Everything we build must be better than that, or we can save ourselves the trouble. People often forget this step. They build a large network, are proud of its result, and do not notice that a single line would have done the same. So always begin with the simplest guess that you can think of.

```text
the same as an hour ago: wrong by 0.216
the same as yesterday:   wrong by 0.285
```

## Three memories compete

![all are good, and the doors help a little](images/three-memories-compete.svg)

*all are good, and the doors help a little*

Now three memories read the last two days, and say what comes next. The plain one is wrong by zero point one two five. That is much better than our guesses. The diary with three doors gets to zero point one zero eight. And its smaller sister, which has only two doors and no separate diary, is almost as good, with a quarter fewer weights. Nobody can get below zero point zero six four, because that is pure chance. So the differences are small. For a rhythm of a day, even a plain memory is enough.

```text
plain    673 weights, wrong by 0.125
gru    1,969 weights, wrong by 0.112
lstm   2,617 weights, wrong by 0.108
no one can do better than about 0.064, because that much is pure chance
```

## Dream of tomorrow

![the rhythm is right, but it is too low](images/dream-of-tomorrow.svg)

*the rhythm is right, but it is too low*

But one hour is not much. What about the whole of tomorrow? Then the network has to dream. It guesses the next hour, and reads its own guess as if it had really happened. From that, it guesses the next one, twenty-four times. It gets the rhythm right: little at night, more at noon, and the peak in the evening. But the whole day is too low. It says three point three in the evening, and in truth it is four. Its small mistakes have added up. So the further you dream ahead, the less you should trust it.

```text
hour          3     7    12    19    23
dreamed     1.1   1.2   2.0   3.3   1.9
true        1.5   1.7   2.6   4.0   2.1
```

## Two floors, or both sides

![for sentences yes, for the future no](images/two-floors-or-both-sides.svg)

*for sentences yes, for the future no*

The library can do even more, with one word each. You can put one memory on top of the other: the upper one reads what the lower one says. That is useful if there are small and large patterns. Or you let one read from front to back, and another from back to front. For a sentence that helps a lot, because the end often explains the beginning. But not for our town! There, reading from the back would mean knowing tomorrow already. If a program is suspiciously good at predicting, it has often secretly seen the future.

```text
two layers       says [3, 48, 24], keeps [2, 3, 24] and a diary of the same size: True
from both sides  says [3, 48, 48], keeps [2, 3, 24] and a diary of the same size: True
```

## What to remember

![first a simple guess, then a network](images/what-to-remember.svg)

*first a simple guess, then a network*

To sum up. Memories with doors read anything that comes one after another, not only words. In the library, you change the kind with one word, so try several of them. The smaller sister with two doors is often just as good. First make the simplest guess that there is, and then see whether the network beats it. Cut the exam off by time, and never let it see the future. And if it reads its own guesses, it can dream of tomorrow, but its mistakes add up.

```text
plain    673 weights, wrong by 0.125
gru    1,969 weights, wrong by 0.112
lstm   2,617 weights, wrong by 0.108
no one can do better than about 0.064, because that much is pure chance
```

## Everything the demo prints

```text
A town and its electricity
  5,040 hours; at four in the night 0.9, at seven in the evening 3.4

Without learning
  the same as an hour ago: wrong by 0.216
  the same as yesterday:   wrong by 0.285

Three memories
  plain    673 weights, wrong by 0.125
  gru    1,969 weights, wrong by 0.112
  lstm   2,617 weights, wrong by 0.108
  no one can do better than about 0.064, because that much is pure chance

Dream of tomorrow
  hour          3     7    12    19    23
  dreamed     1.1   1.2   2.0   3.3   1.9
  true        1.5   1.7   2.6   4.0   2.1

More than one memory
  two layers       says [3, 48, 24], keeps [2, 3, 24] and a diary of the same size: True
  from both sides  says [3, 48, 48], keeps [2, 3, 24] and a diary of the same size: True
```

[Back to the project](../README.md)
