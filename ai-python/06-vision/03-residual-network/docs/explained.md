# Residual Network: the story

**A message has to go through forty-nine floors. On the stairs it gets lost. With a lift, it arrives.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A very tall building

![deeper should be better, but it is worse](images/a-very-tall-building.svg)

*deeper should be better, but it is worse*

In a tall office building, a message has to go from the ground floor to the top. On each floor, somebody reads it, improves it a little, and carries it on. The more floors, the better the message should get. That was what people thought about networks, too. But when they really built deep ones, something strange happened. With seventeen layers, it was worse than with five. With forty-nine, it was only guessing. On each floor, a little got lost, and at the top, nobody knew any more what it had been about.

```text
 5 layers, plain           surprise 0.09, new digits 94%
 5 layers, with shortcuts  surprise 0.12, new digits 97%
17 layers, plain           surprise 0.48, new digits 83%
17 layers, with shortcuts  surprise 0.07, new digits 97%
49 layers, plain           surprise 1.84, new digits 11%
49 layers, with shortcuts  surprise 0.05, new digits 98%
```

## We build a lift

![the message, plus what the floor has to say](images/we-build-a-lift.svg)

*the message, plus what the floor has to say*

The solution is so simple that you will hardly believe it. We build a lift. A copy of the message goes past the floor in the lift, and at the top, both are added: the message, and whatever the floor has to say about it. Now nobody has to copy the whole message any more. Everybody only adds what they want to improve. And if somebody has nothing to say, they stay silent, and the message still arrives in full. Without the lift, silence would have meant that everything is lost.

```text
plain            nothing arrives
with a shortcut  everything arrives
```

## Now the height does no harm

![with the lift, depth does no harm](images/now-the-height-does-no-harm.svg)

*with the lift, depth does no harm*

Let us measure it. The same buildings, but now with a lift. With five layers, it is ninety-seven percent. With seventeen, ninety-seven. And with forty-nine, ninety-eight! The very same height at which the other one was only guessing. This was the breakthrough. Suddenly, networks with more than a hundred layers became possible, and they won all the competitions for recognising pictures. Admittedly, for our little digits seventeen would have been enough. But for difficult tasks, you need the height.

```text
 5 layers, plain           surprise 0.09, new digits 94%
 5 layers, with shortcuts  surprise 0.12, new digits 97%
17 layers, plain           surprise 0.48, new digits 83%
17 layers, with shortcuts  surprise 0.07, new digits 97%
49 layers, plain           surprise 1.84, new digits 11%
49 layers, with shortcuts  surprise 0.05, new digits 98%
```

## It costs nothing

![one plus sign, and not one more weight](images/it-costs-nothing.svg)

*one plus sign, and not one more weight*

What does this lift cost? Nothing at all. Both networks have exactly the same number of weights, almost thirty thousand. The only difference is a single plus sign in the program. And why does it help so much? Think of the way back. The blame has to get from the top to the ground floor. On the stairs, it gets weaker with every floor. But in the lift, it goes straight down, without losing anything. So the lowest floors also learn what they did wrong, right from the start.

```text
plain 29,802, with shortcuts 29,802
```

## If one floor is closed

![one floor less, and nobody notices](images/if-one-floor-is-closed.svg)

*one floor less, and nobody notices*

And now a mean experiment. After the training, we close one floor. Whoever comes there is sent on directly to the next. In the building without a lift, that is a disaster. It falls from eighty-three to eleven percent, because everybody relied on everybody else. With the lift, it is ninety-six in place of ninety-seven percent. You hardly notice it! Each floor only contributes a small improvement. If one is missing, the message is a little less polished, but it still arrives.

```text
plain           all blocks 83%, one missing 11% on average
with shortcuts  all blocks 97%, one missing 96% on average
```

## Begin with silence

![it starts small and grows while it learns](images/begin-with-silence.svg)

*it starts small and grows while it learns*

There is one more trick when you begin. In our building, all floors are silent at first. Each of them passes on the message without a comment. So a network with forty-nine layers starts out like a very small one, and small ones are easy to train. Then one floor after another begins to say something, when it has something useful to say. The network grows up, so to speak, while it is learning. You will find this idea in many modern networks: start simple, and add complexity only when it helps.

```text
plain            nothing arrives
with a shortcut  everything arrives
```

## What to remember

![a plus sign that changed everything](images/what-to-remember.svg)

*a plus sign that changed everything*

To sum up. In very deep networks, the message gets lost on the way, and so does the blame on its way back. A shortcut solves both. What comes into a block is added to what comes out. The block only has to learn what should change. This costs no weights, only one plus sign. If a block has nothing to say, the message still arrives. Remember this idea well. You will find it again in each of the great language models, there and back, on every single floor.

```text
 5 layers, plain           surprise 0.09, new digits 94%
 5 layers, with shortcuts  surprise 0.12, new digits 97%
17 layers, plain           surprise 0.48, new digits 83%
17 layers, with shortcuts  surprise 0.07, new digits 97%
49 layers, plain           surprise 1.84, new digits 11%
49 layers, with shortcuts  surprise 0.05, new digits 98%
```

## Everything the demo prints

```text
Deeper and deeper
   5 layers, plain           surprise 0.09, new digits 94%
   5 layers, with shortcuts  surprise 0.12, new digits 97%
  17 layers, plain           surprise 0.48, new digits 83%
  17 layers, with shortcuts  surprise 0.07, new digits 97%
  49 layers, plain           surprise 1.84, new digits 11%
  49 layers, with shortcuts  surprise 0.05, new digits 98%

The same number of weights
  plain 29,802, with shortcuts 29,802

An empty block
  plain            nothing arrives
  with a shortcut  everything arrives

Leave one block out
  plain           all blocks 83%, one missing 11% on average
  with shortcuts  all blocks 97%, one missing 96% on average
```

[Back to the project](../README.md)
