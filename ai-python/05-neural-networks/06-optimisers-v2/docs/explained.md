# Optimisers with PyTorch: the story

**The hikers race on a real mountain: a network that learns to read digits. Who wins depends on the shoes.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A race on a real mountain

![Adam starts fast, and the ball wins here](images/a-race-on-a-real-mountain.svg)

*Adam starts fast, and the ball wins here*

Our hikers have practised in a small valley. Now they go to a real mountain. A network should learn to read handwritten digits. It has almost nine thousand weights, so the mountain has nine thousand directions. All of them start at the same place, and see the same digits. Adam is off like a rocket, and after one round he is far ahead. But after ten rounds, the rolling ball has overtaken him! It reads almost ninety-eight percent correctly, and Adam about ninety-six. The plain steps come last, with ninety.

```text
plain steps   loss 2.26 after one round, 0.390 after ten; exam 90.2%
rolling ball  loss 1.31 after one round, 0.021 after ten; exam 97.8%
Adam          loss 0.82 after one round, 0.052 after ten; exam 95.6%
AdamW         loss 0.83 after one round, 0.057 after ten; exam 95.4%
```

## The size of the shoes

![each one needs his own step size](images/the-size-of-the-shoes.svg)

*each one needs his own step size*

Is Adam worse, then? Not so fast. Look at the size of the steps. With tiny steps, plain walking does not move at all, while Adam is already well on his way. With large ones, plain walking suddenly gets good, and Adam falls off the mountain. So each of them needs his own shoe size, and the race before was not quite fair. If you compare two methods, you must look for a good step size for each. In steps of ten, that is quickly done, and it matters more than the name of the method.

```text
loss after ten rounds    0.0003     0.003      0.03       0.3
plain steps               2.302     2.278     1.054     0.056
Adam                      0.482     0.052     0.032     2.322
```

## A plan for the steps

![warm up, walk briskly, and end carefully](images/a-plan-for-the-steps.svg)

*warm up, walk briskly, and end carefully*

Nobody has to walk at the same speed all day. In the morning, your legs are stiff, so you begin with small steps. Then you walk briskly. Towards the evening, close to the goal, you get more and more careful. In the library, that is a plan which sets the step size anew before each step. It begins small, rises quickly, and then sinks softly to zero. With this plan, Adam's loss is three times smaller than without it, and he reads almost ninety-seven percent. It costs nothing, just two lines.

```text
size of step 1, 10, 50 and 100: 0.0010, 0.0100, 0.0060, 0.0000
always 0.01  loss 0.0617, exam 95.4%
with a plan  loss 0.0197, exam 96.9%
```

## How many do you ask?

![many quick steps beat a few precise ones](images/how-many-do-you-ask.svg)

*many quick steps beat a few precise ones*

Before each step, the network looks at a handful of digits and asks them for the way. How large should this handful be? With eight digits, the advice is a bit shaky, but there are many steps in each round. With two hundred and fifty-six, the advice is precise, but there are only a few steps. After five rounds, those with eight have reached ninety-five percent, and those with two hundred and fifty-six only eighty-four. So it is better to ask a few people often than everybody only once. In practice, people take as many as the machine can handle at once, and then make the steps larger.

```text
  8 digits at once: loss 0.080 after five rounds, exam 95.4%
 32 digits at once: loss 0.120 after five rounds, exam 94.4%
256 digits at once: loss 0.832 after five rounds, exam 83.6%
```

## A small pull towards zero

![weights must be worth their size](images/a-small-pull-towards-zero.svg)

*weights must be worth their size*

There is a relative of Adam that is used for nearly all large models. It adds one small thing: after each step, all weights are pulled a tiny bit towards zero. You know this idea. Large weights must be worth it, or they shrink. In our small race, there is hardly any difference, because the training is so short. With models that learn for weeks, it helps them not to learn everything by heart. When you read that a large model was trained with Adam W, you now know what it means.

```text
plain steps   loss 2.26 after one round, 0.390 after ten; exam 90.2%
rolling ball  loss 1.31 after one round, 0.021 after ten; exam 97.8%
Adam          loss 0.82 after one round, 0.052 after ten; exam 95.6%
AdamW         loss 0.83 after one round, 0.057 after ten; exam 95.4%
```

## What to remember

![the step size matters more than the name](images/what-to-remember.svg)

*the step size matters more than the name*

To sum up. In the library, an optimiser is just one line. More important than its name is the size of the steps, so try a few, always ten times larger or smaller. Give the steps a plan: a short warm-up, and then smaller and smaller. Take handfuls that are not too large, or make the steps larger as well. If you do not know where to begin, take Adam with the small pull towards zero, and such a plan. And change only one thing at a time, or you will never know what helped.

```text
size of step 1, 10, 50 and 100: 0.0010, 0.0100, 0.0060, 0.0000
always 0.01  loss 0.0617, exam 95.4%
with a plan  loss 0.0197, exam 96.9%
```

## Everything the demo prints

```text
A real mountain
  a network with 8,970 weights, 1,297 digits to learn from

The same race for all
  plain steps   loss 2.26 after one round, 0.390 after ten; exam 90.2%
  rolling ball  loss 1.31 after one round, 0.021 after ten; exam 97.8%
  Adam          loss 0.82 after one round, 0.052 after ten; exam 95.6%
  AdamW         loss 0.83 after one round, 0.057 after ten; exam 95.4%

How large may a step be
  loss after ten rounds    0.0003     0.003      0.03       0.3
  plain steps               2.302     2.278     1.054     0.056
  Adam                      0.482     0.052     0.032     2.322

A plan for the steps
  size of step 1, 10, 50 and 100: 0.0010, 0.0100, 0.0060, 0.0000
  always 0.01  loss 0.0617, exam 95.4%
  with a plan  loss 0.0197, exam 96.9%

How large a handful
    8 digits at once: loss 0.080 after five rounds, exam 95.4%
   32 digits at once: loss 0.120 after five rounds, exam 94.4%
  256 digits at once: loss 0.832 after five rounds, exam 83.6%
```

[Back to the project](../README.md)
