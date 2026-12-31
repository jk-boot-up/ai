# One Neuron in Java: the story

**A café wants to know which guests will come back. The smallest part of every AI finds it out in a few lines of Java.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Who will come back?

![four of the twelve](images/who-will-come-back.svg)

*four of the twelve*

You own a small café. Some guests come again and again, and others you never see a second time. You would like to know early who is about to stay away, so that you can do something nice for them. In your notebook are twelve guests. For each one, you wrote down two things: how often they came last month, and whether they complained. And later you added what happened. Cleo complained, and still came back. Jule came just as often as Kai, complained, and was gone. There seems to be a rule in there. Let us have it found by a machine.

```text
Ana   9 visits             came back
Ben   1 visit              stayed away
Cleo  7 visits, complained came back
Dan   3 visits, complained stayed away
Eva   5 visits             came back
Finn  2 visits, complained stayed away
Gus   8 visits             came back
Hana  4 visits, complained stayed away
Ivo   3 visits             came back
Jule  6 visits, complained stayed away
Kai   6 visits             came back
Lea   2 visits             stayed away
```

## A neuron that knows nothing

![all weights are zero: fifty percent for everybody](images/a-neuron-that-knows-nothing.svg)

*all weights are zero: fifty percent for everybody*

The machine is a single neuron. It takes the two numbers, multiplies each by a weight, and adds them up. Then it adds one more number, the bias, which is its general mood. The sum is squeezed into a chance between zero and one hundred percent. In Java, this is one short loop. At the start, all weights are zero. So the neuron says fifty percent to everybody, to Ana with her nine visits, and to Ben with his single one. It is right for six of the twelve. A coin would do just as well.

```text
chance for Ana: 50%, for Ben: 50%
right: 6 of 12, surprise 0.69
```

## Learning from one mistake

![one small step, and it is a little less wrong](images/learning-from-one-mistake.svg)

*one small step, and it is a little less wrong*

Now it learns. We show it Ana. The neuron says fifty percent, but she did come back. So fifty percent were missing. We push every weight a little in the right direction, and the push is larger, the larger the input was. Her visits get more weight. The bias goes up as well. And the complaint? Ana did not complain, so this weight had no part in the mistake, and it stays where it is. Ask again, and the neuron now says sixty-one percent for Ana. That is all that learning is. A small step against the mistake.

```text
Ana came back, and the neuron had said 50%
visits +0.225, complaint +0.000, bias +0.250
chance for Ana now: 61%
```

## Again and again

![the surprise becomes smaller and smaller](images/again-and-again.svg)

*the surprise becomes smaller and smaller*

One guest is not enough. So the program walks through all twelve, again and again, and takes a small step each time. After one round, the neuron is right for ten of them. After ten rounds, eleven. After a hundred rounds, it knows all twelve. There is a finer measure than counting: how surprised is the neuron by the truth? A coin would have a surprise of about zero point seven. After a hundred rounds, it has fallen to zero point one seven. Big models are watched in just the same way, only with many more guests.

```text
after    1 rounds: right 10 of 12, surprise 0.59
after   10 rounds: right 11 of 12, surprise 0.36
after  100 rounds: right 12 of 12, surprise 0.17
after 1000 rounds: right 12 of 12, surprise 0.06
```

## Reading its mind

![one complaint outweighs four visits](images/reading-its-mind.svg)

*one complaint outweighs four visits*

A neuron this small has no secrets. You can read what it has learned. Every visit speaks for coming back, and a complaint speaks against it. How much? A complaint weighs about as much as four visits. So a guest who complained needs four visits more than others before the neuron believes in them. Nobody told it that. It is in the notebook, and the small steps have brought it out. In a big model with billions of weights, nobody can simply read this any more.

```text
one more visit: +3.3, a complaint: -13.4, bias -8.5
a complaint costs as much as 4.0 visits
```

## Guests it has never met

![useful, but far too sure of itself](images/guests-it-has-never-met.svg)

*useful, but far too sure of itself*

The real test are guests that it has never seen. Mia came seven times and was happy: one hundred percent. Noah came five times, but he complained: one percent. You should talk to him, today! Olga came three times: eighty-two percent. But be careful. Can anybody be one hundred percent sure after only twelve guests? Of course not. The neuron went through the same twelve a thousand times, and became more and more certain of itself. This is worth remembering. A model that sounds very sure is not always right.

```text
Mia   7 visits             100%
Noah  5 visits, complained   1%
Olga  3 visits              82%
```

## What to remember

![weigh, add up, correct, and again](images/what-to-remember.svg)

*weigh, add up, correct, and again*

To sum up. A neuron weighs its inputs, adds them up, and gives you a chance. It starts with zeros, and knows nothing. It learns by taking one small step against each mistake, many times over. In Java, that is a loop and a little multiplication, and no library is needed. Its weights show what counts, and in which direction. And its certainty grows with practice, even if there is too little to learn from. But what if two things only matter together? Then one neuron is lost, and it needs company.

```text
one more visit: +3.3, a complaint: -13.4, bias -8.5
a complaint costs as much as 4.0 visits
```

## Everything the demo prints

```text
Twelve guests
  Ana   9 visits             came back
  Ben   1 visit              stayed away
  Cleo  7 visits, complained came back
  Dan   3 visits, complained stayed away
  Eva   5 visits             came back
  Finn  2 visits, complained stayed away
  Gus   8 visits             came back
  Hana  4 visits, complained stayed away
  Ivo   3 visits             came back
  Jule  6 visits, complained stayed away
  Kai   6 visits             came back
  Lea   2 visits             stayed away

Before learning
  chance for Ana: 50%, for Ben: 50%
  right: 6 of 12, surprise 0.69

One small step
  Ana came back, and the neuron had said 50%
  visits +0.225, complaint +0.000, bias +0.250
  chance for Ana now: 61%

Many small steps
  after    1 rounds: right 10 of 12, surprise 0.59
  after   10 rounds: right 11 of 12, surprise 0.36
  after  100 rounds: right 12 of 12, surprise 0.17
  after 1000 rounds: right 12 of 12, surprise 0.06

What it has learned
  one more visit: +3.3, a complaint: -13.4, bias -8.5
  a complaint costs as much as 4.0 visits

New guests
  Mia   7 visits             100%
  Noah  5 visits, complained   1%
  Olga  3 visits              82%
```

[Back to the project](../README.md)
