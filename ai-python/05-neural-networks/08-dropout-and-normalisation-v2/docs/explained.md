# Dropout and Normalisation with PyTorch: the story

**Two lines make a deep network learn at last. And one forgotten switch ruins everything.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Four teams

![in a small network, hardly any difference](images/four-teams.svg)

*in a small network, hardly any difference*

Three hundred digits to learn from, and eighty-five thousand weights. That smells of learning by heart! So we let four teams compete. One has no tricks at all. In another, some players stay at home. In the next, everybody is equally loud, and the last one does both. The result is sobering: with new digits, all of them are between ninety-four and ninety-five percent. That is hardly a difference. With small networks and simple pictures, these tricks bring little. It is important to say this honestly, because you often read otherwise.

```text
nothing       known 100.0%, new 94.2%
some at home  known 100.0%, new 94.3%
batch norm    known 100.0%, new 95.1%
both          known 99.9%, new 94.5%
```

## Where they are indispensable

![one line for each layer changes everything](images/where-they-are-indispensable.svg)

*one line for each layer changes everything*

Now we build a team with ten layers. Without any trick, it is a disaster. It reads nine percent correctly, so it is only guessing. The signal gets lost on the long way. With one additional line for each layer, which makes everybody equally loud, it reads ninety-one percent. It is the same network, with the same data and the same steps. The other form, which works within each example, gets to seventy-three in the same time. So for deep networks, this is not a little extra. Without it, nothing works at all.

```text
10 layers, nothing    surprise 2.28, 9% right on new ones
10 layers, batch norm surprise 0.36, 91% right on new ones
10 layers, layer norm surprise 0.52, 73% right on new ones
```

## The forgotten switch

![the same network, only the switch is different](images/the-forgotten-switch.svg)

*the same network, only the switch is different*

And now the most common mistake of all. The training is over, the network is good, and somebody puts it to use. But they forget to flip the switch to the match. So some players still stay at home. And the volume is set by the average of whatever happens to come in at the same time. If two digits come together, the average of these two is taken, and that is nonsense. In place of ninety-four percent, it reads only forty! There is no error message. If a good network is suddenly bad, look at this switch first.

```text
switched to the match: 94% right; still in training, two at a time: 40%
```

## A switch used on purpose

![if the teams quarrel, better ask a human being](images/a-switch-used-on-purpose.svg)

*if the teams quarrel, better ask a human being*

Sometimes, we leave the players' switch on training on purpose. We ask the same question two hundred times, and each time, different players stay at home. With a clear digit, they all agree. Whoever is playing, the answer is the same every time. Then we show it pure noise, just random points. A normal network would still name a digit, as if nothing were wrong. But now the teams begin to quarrel. The favourite only gets fifty-six percent of the votes. So we notice that it does not know. That is worth a great deal, for example in a hospital.

```text
a clear digit: 97% on average, the favourite wins 100% of the votes
pure noise:    47% on average, the favourite wins 56% of the votes
```

## Which one when?

![a short rule of thumb](images/which-one-when.svg)

*a short rule of thumb*

Which one should you take? A short rule of thumb. For pictures and large handfuls, make everybody equally loud within the handful. For language, or if only a few examples come at once, do it within each example. Send players home if there are many weights and few examples, and then be patient, because it takes more rounds. And one more thing helps in all deep networks: a limit for the size of a step. If the blame is suddenly huge, it is simply cut back. That is like a safety belt.

```text
10 layers, nothing    surprise 2.28, 9% right on new ones
10 layers, batch norm surprise 0.36, 91% right on new ones
10 layers, layer norm surprise 0.52, 73% right on new ones
```

## What to remember

![never forget the switch](images/what-to-remember.svg)

*never forget the switch*

To sum up. In a small network, these tricks change little. In a deep one, nothing works without a norm. Both know training and match, and the switch must be flipped by you. If you forget it, the network quietly gets bad. If you leave the players' switch on training on purpose, and ask many times, the network tells you how sure it is. And always test with several starting values before you believe in half a percent. Half of what looks like progress is only luck.

```text
switched to the match: 94% right; still in training, two at a time: 40%
```

## Everything the demo prints

```text
Few examples, many weights
  300 digits to learn from, 85,002 weights

Four teams
  nothing       known 100.0%, new 94.2%
  some at home  known 100.0%, new 94.3%
  batch norm    known 100.0%, new 95.1%
  both          known 99.9%, new 94.5%

A deep team
  10 layers, nothing    surprise 2.28, 9% right on new ones
  10 layers, batch norm surprise 0.36, 91% right on new ones
  10 layers, layer norm surprise 0.52, 73% right on new ones

The forgotten switch
  switched to the match: 94% right; still in training, two at a time: 40%

Ask the team for its doubts
  a clear digit: 97% on average, the favourite wins 100% of the votes
  pure noise:    47% on average, the favourite wins 56% of the votes
```

[Back to the project](../README.md)
