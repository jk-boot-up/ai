# Training on Many Machines: the story

**Two real programs learn together, as if they were one. Then one of them disappears without a word. What now?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Two programs meet

![everybody brings something, and everybody knows the sum](images/two-programs-meet.svg)

*everybody brings something, and everybody knows the sum*

Two programs start on the same computer. They are like two people in two rooms without a window. Neither knows what the other one is thinking. So they agree on a meeting point, say their number, and wait until everybody is there. Then they do the smallest exercise in the world. Program A brings the number ten, and program B brings twenty. They put them together, and afterwards, both of them know the sum: thirty. That sounds ridiculously simple. But with this one trick, the largest models in the world are trained. Everybody brings something, and everybody takes the sum back home.

```text
program A brings 10, and afterwards it knows the sum: 30
program B brings 20, and afterwards it knows the sum: 30
```

## Train together

![different examples, and the same step](images/train-together.svg)

*different examples, and the same step*

Now they train a small network together. Both have the whole network, and both begin with the same weights. The five hundred and twelve examples are dealt out like cards: one for you, one for me. Each of them works through its own half, and finds out how the weights should change. Before they take the step, the library puts both opinions together, just like the ten and the twenty. So both take exactly the same step. After sixty rounds, we compare all five thousand weights. There is not the slightest difference. They have never seen each other's examples, and still know the same things.

```text
512 examples, 256 for each program, 5,313 weights
error before 1.534, after 60 rounds 0.419
both have the same weights: yes
```

## The same as alone

![shared, and nothing is lost](images/the-same-as-alone.svg)

*shared, and nothing is lost*

Is something lost through sharing? To find out, we let one single program learn with all the examples. Its error in the end is zero point four one nine. And that of the two together? Zero point four one nine. The weights differ by less than a hundred-thousandth, and that is only from rounding. So you do not get a worse network if you share the work. You only get it sooner, if the network is large enough. With our tiny one, it is not worth it. They would spend more time talking than calculating. You know that from meetings about small things.

```text
one program with all the examples: error 0.419
largest difference between the weights: less than a hundred-thousandth
```

## One of them disappears

![one is missing, and all of them stand still](images/one-of-them-disappears.svg)

*one is missing, and all of them stand still*

And now we do something mean. In round fifty, program B simply disappears. No goodbye, no message, as if somebody had pulled out the plug. What does A do? It waits for the opinion of B, which will never come. Without it, there is no sum, and no next step. So the whole training breaks off, although A is perfectly healthy. With two programs, that is rare. But if ten thousand chips work together for weeks, one of them fails nearly every day. The larger the crew, the more certain it is that somebody will be missing.

```text
program B is gone in round 50, and the others get through: no
what is left: saved.pt
```

## Go on from the last save

![a save, as in a computer game](images/go-on-from-the-last-save.svg)

*a save, as in a computer game*

Fortunately, we thought ahead. After every twenty rounds, program A wrote the weights into a file, like a save in a computer game. That is all that is left now. We start both of them again. They find the file, and see: the last save was after round forty. So they go on from there. Ten rounds were in vain, but not forty. In the end, the error is zero point four one nine again, just as if nothing had happened. How often should you save? Often enough that a loss does not hurt, and not so often that you do nothing but save.

```text
both begin again after round 40
error after 60 rounds: 0.419
```

## What to remember

![add up, take the same step, and save](images/what-to-remember.svg)

*add up, take the same step, and save*

To sum up. Several programs can train one network together. Each has the whole network, and its own part of the examples. After every round, a library puts together what they have learned, and all of them take the same step. The result is the same as with a single one. But the crew is only as reliable as its weakest member, so save regularly, and be able to go on from there. The same few lines work on two processes, and on thousands of chips. In the end, you have a very big model. And then the next question comes: how do a thousand people use it at the same time?

```text
512 examples, 256 for each program, 5,313 weights
error before 1.534, after 60 rounds 0.419
both have the same weights: yes
```

## Everything the demo prints

```text
Two programs meet
  program A brings 10, and afterwards it knows the sum: 30
  program B brings 20, and afterwards it knows the sum: 30

Train together
  512 examples, 256 for each program, 5,313 weights
  error before 1.534, after 60 rounds 0.419
  both have the same weights: yes

The same as alone
  one program with all the examples: error 0.419
  largest difference between the weights: less than a hundred-thousandth

One of them disappears
  program B is gone in round 50, and the others get through: no
  what is left: saved.pt

Go on from the last save
  both begin again after round 40
  error after 60 rounds: 0.419
```

[Back to the project](../README.md)
