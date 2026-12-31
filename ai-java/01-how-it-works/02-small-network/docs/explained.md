# A Small Network in Java: the story

**A coupon helps, a letter helps, and both together annoy people. One neuron never understands that. Three more in between do.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Too much of a good thing

![both together are worse than one](images/too-much-of-a-good-thing.svg)

*both together are worse than one*

A small shop writes to its customers. Some get a coupon, and they buy something. Some get a friendly letter, and they buy, too. So the owner has a bright idea. Let us send both! And nobody buys anything. Too much advertising, people say, and throw it away. For you, this is easy to understand. A coupon is good, a letter is good, and both together are bad. For a machine that only adds things up, it is a nightmare. Two good things should be twice as good, shouldn't they?

```text
nothing   did not buy
a coupon  bought something
a letter  bought something
both      did not buy
```

## One neuron gives up

![after five thousand rounds, still a coin](images/one-neuron-gives-up.svg)

*after five thousand rounds, still a coin*

First we ask a single neuron. It gives the coupon a weight, the letter a weight, and adds them up. It learns for five thousand rounds. And then it says: fifty percent. For nothing, fifty. For the coupon, fifty. For the letter, fifty, and for both, fifty. It has not become stupid. This is really the best that it can do. If it gives the coupon more, then the case with both gets worse. Every step forward is also a step back. More practice does not help. It needs a different shape.

```text
nothing   50%
a coupon  50%
a letter  50%
both      50%
```

## Company in between

![three remarks, and one that decides](images/company-in-between.svg)

*three remarks, and one that decides*

So we put three more neurons in between. They look at the coupon and the letter, and each makes its own remark. The last neuron no longer sees the post at all. It only hears these three remarks, and decides. Altogether, the network has thirteen numbers that can be adjusted. At the start, they are drawn by chance, so the answers are nonsense. By chance, and not zero? Yes, and that is important. If all three began in the same way, they would learn the same, and stay triplets for ever.

```text
13 adjustable numbers
before learning: nothing 79%, a coupon 67%, a letter 78%, both 65%
```

## Whose fault was it?

![each neuron gets its own share](images/whose-fault-was-it.svg)

*each neuron gets its own share*

Now comes the idea that has made all of today's AI possible. A letter was sent, and the truth is a clear yes. The network says seventy-eight percent, so something was missing. Whose fault was it? We go backwards. The last neuron knows how wrong it was. It asks each of the three: how loudly did you speak, and how much did I listen to you? From that, each one gets its share of the blame, some with a plus and some with a minus. And is this calculation right? We can check it. Move one weight a tiny bit, and measure what happens. Both ways give the same number.

```text
the letter: the truth is yes, the network says 78%
blame of the hidden neurons: +0.010, -0.036, +0.006
one weight, calculated +0.009813, measured +0.009813
```

## The knot comes undone

![first nothing happens, and then everything](images/the-knot-comes-undone.svg)

*first nothing happens, and then everything*

With this blame, every number can take its small step, and the network practises. After a hundred rounds, it still looks bad. Everything is close to fifty percent, just like before. It would be easy to give up now. But after a thousand rounds, the knot has come undone. Nothing sent: zero percent. The coupon: ninety-nine. The letter: ninety-nine. And both: one percent. It has understood that two good things can be bad together. Networks often learn like this. For a long time, nothing happens, and then it goes quickly.

```text
after  100 rounds: nothing 40%, a coupon 52%, a letter 52%, both 54%
after 1000 rounds: nothing 0%, a coupon 99%, a letter 99%, both 1%
after 5000 rounds: nothing 0%, a coupon 100%, a letter 100%, both 0%
```

## What did they find?

![each has found its own job](images/what-did-they-find.svg)

*each has found its own job*

What do the three in between do now? We look inside. The first one only reacts to a coupon without a letter. The second one reacts when nothing was sent. And the third one, to a letter without a coupon. When both arrive, all three stay silent. Nobody gave them these jobs! They divided the work among themselves, because this was useful. And now the last neuron has an easy life. Somebody reports a coupon alone or a letter alone, so it says yes. In large networks the same thing happens with edges, faces and words.

```text
nothing   off on  off
a coupon  on  off off
a letter  off off on 
both      off off off
```

## Good luck and bad luck

![a little more room makes learning easier](images/good-luck-and-bad-luck.svg)

*a little more room makes learning easier*

One last question. Was that luck? The beginning is drawn by chance, after all. So we let the network start fifty times. With one neuron in between, it never works. With two, it works forty-four times, and six times it gets stuck. Two would be enough in theory, but there is no room for a bad start. With three, it works every single time. This is a surprising lesson, and it also holds for the giants. A network that is larger than necessary is often easier to train.

```text
1 in between: learned from  0 of 50 different starts
2 in between: learned from 44 of 50 different starts
3 in between: learned from 50 of 50 different starts
8 in between: learned from 50 of 50 different starts
```

## What to remember

![forwards, backwards, one small step](images/what-to-remember.svg)

*forwards, backwards, one small step*

To sum up. One neuron can only add things up. If two things mean something else together, it is lost. Neurons in between make their own remarks, and the last one decides with their help. They learn because the mistake travels backwards, and everybody gets a fair share of the blame. The start has to be different for each of them, and a little more room than necessary helps. This is how every large model learns, too. Only that it has billions of numbers instead of thirteen, and that this is done in Python, on special chips.

```text
after  100 rounds: nothing 40%, a coupon 52%, a letter 52%, both 54%
after 1000 rounds: nothing 0%, a coupon 99%, a letter 99%, both 1%
after 5000 rounds: nothing 0%, a coupon 100%, a letter 100%, both 0%
```

## Everything the demo prints

```text
What the customers did
  nothing   did not buy
  a coupon  bought something
  a letter  bought something
  both      did not buy

One neuron tries
  nothing   50%
  a coupon  50%
  a letter  50%
  both      50%

Three neurons in between
  13 adjustable numbers
  before learning: nothing 79%, a coupon 67%, a letter 78%, both 65%

The blame goes backwards
  the letter: the truth is yes, the network says 78%
  blame of the hidden neurons: +0.010, -0.036, +0.006
  one weight, calculated +0.009813, measured +0.009813

Learning
  after  100 rounds: nothing 40%, a coupon 52%, a letter 52%, both 54%
  after 1000 rounds: nothing 0%, a coupon 99%, a letter 99%, both 1%
  after 5000 rounds: nothing 0%, a coupon 100%, a letter 100%, both 0%

What the neurons in between look for
  nothing   off on  off
  a coupon  on  off off
  a letter  off off on 
  both      off off off

Does it always work
  1 in between: learned from  0 of 50 different starts
  2 in between: learned from 44 of 50 different starts
  3 in between: learned from 50 of 50 different starts
  8 in between: learned from 50 of 50 different starts
```

[Back to the project](../README.md)
