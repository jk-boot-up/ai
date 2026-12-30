# Scaling Laws: the story

**Bigger model, or more text? The errors of small models follow a straight line. With it, you can look into the future.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## An expensive question

![is there a rule in it?](images/an-expensive-question.svg)

*is there a rule in it?*

Imagine that you may train one large model, just once. It costs as much as a new school. You have to decide beforehand how large it should be, and how much it should read. You cannot simply try it out! What do you do? You build small models first, many of them, and look for a pattern. In our tiny world, a model has to learn a wavy line. With eight weights, the error is about zero point zero eight. With sixteen, less than half of that. With thirty-two, it is one hundredth. Is there a rule in that?

```text
  8 weights: error 0.0791
 16 weights: error 0.0278
 32 weights: error 0.0101
 64 weights: error 0.0036
128 weights: error 0.0030
```

## A straight line

![put a ruler on it, and go on](images/a-straight-line.svg)

*put a ruler on it, and go on*

If you simply draw these errors, you get a curve that is hard to read. But there is a trick. You do not count one, two, three on the edges, but one, two, four, eight. Each step means twice as much. And suddenly, all the points lie on a straight line! In words: twice as many weights always mean sixty-four percent less error, no matter where you begin. That is a gift. You can put a ruler on a straight line, and simply go on. So you can say something about models that nobody has built yet.

```text
from the first four: error = 1.7 / weights^1.48; twice as large means 64% less error
the rule says 0.0013 for 128 weights, and it really is 0.0030
```

## And then it bends

![now something else is scarce](images/and-then-it-bends.svg)

*now something else is scarce*

We try it out. From the first four models, the rule predicts for one hundred and twenty-eight weights: zero point zero zero one three. In truth, it is zero point zero zero three, more than twice as much. What went wrong? The large model had the same number of examples as all the others. So now it is no longer the size that is missing, but the reading! It is like in a kitchen. Twice as many cooks make twice as many soups, until there are no more pots. A rule only holds as long as nothing else becomes scarce.

```text
from the first four: error = 1.7 / weights^1.48; twice as large means 64% less error
the rule says 0.0013 for 128 weights, and it really is 0.0030
```

## Small or large?

![each has its own time](images/small-or-large.svg)

*each has its own time*

So let us look at the examples. With only one hundred of them, the small model is much better than the large one. The large one has more weights than examples, and learns every little accident by heart. With four hundred, it catches up. With sixteen hundred, it is far ahead. And the small one? It hardly gets any better, no matter how much it reads. It is simply full. So neither of them is always right. A large model with little text is a waste, and so is a small model with a lot of text.

```text
  100 examples: small model 0.053, large model 0.237
  400 examples: small model 0.034, large model 0.049
1,600 examples: small model 0.029, large model 0.009
6,400 examples: small model 0.028, large model 0.003
```

## How to spend the budget

![too small, too large, and just right](images/how-to-spend-the-budget.svg)

*too small, too large, and just right*

Now to the real question. Calculating costs money, and every example has to go through all the weights. So the budget is weights times examples. If you take a larger model, it can read less. With a budget of forty thousand, we try out everything. Eight weights: too stupid. One hundred and twenty-eight weights: they have hardly read anything. In the middle, with thirty-two weights, the error is smallest. There is always such a best place in the middle. If you miss it, you throw money out of the window.

```text
  4,000: 8 weights 0.081, 16 weights 0.035, 32 weights 0.042, 64 weights 0.184, 128 weights 0.545
 40,000: 8 weights 0.079, 16 weights 0.028, 32 weights 0.012, 64 weights 0.013, 128 weights 0.070
400,000: 8 weights 0.079, 16 weights 0.028, 32 weights 0.010, 64 weights 0.004, 128 weights 0.005
```

## Both have to grow

![a bigger model, and more reading](images/both-have-to-grow.svg)

*a bigger model, and more reading*

What if the budget grows ten times? Then the best model has twice as many weights, and also five times as many examples. And ten times more, the same again. So you should never make just one of them larger. Both have to grow together. For a while, the large companies got this wrong. They built bigger and bigger models, and let them read too little. Then researchers measured carefully, as we have just done. After that, a model with fewer weights, but with more reading, beat others that were several times its size.

```text
  4,000: best with  16 weights and   250 examples, error 0.035
 40,000: best with  32 weights and 1,250 examples, error 0.012
400,000: best with  64 weights and 6,250 examples, error 0.004
```

## What to remember

![measure small, and then build large](images/what-to-remember.svg)

*measure small, and then build large*

To sum up. Before you do something expensive, try it out on a small scale. The errors follow a simple rule: each doubling brings the same share less. Drawn in the right way, that is a straight line, and you can go on with it. But it bends as soon as something else becomes scarce. For every budget, there is a best size, and with more money, both the model and the text have to grow. We have found this in a toy world. Does it also hold for real language? We will test that next.

```text
from the first four: error = 1.7 / weights^1.48; twice as large means 64% less error
the rule says 0.0013 for 128 weights, and it really is 0.0030
```

## Everything the demo prints

```text
Larger and larger models
    8 weights: error 0.0791
   16 weights: error 0.0278
   32 weights: error 0.0101
   64 weights: error 0.0036
  128 weights: error 0.0030

A straight line
  from the first four: error = 1.7 / weights^1.48; twice as large means 64% less error
  the rule says 0.0013 for 128 weights, and it really is 0.0030

More and more examples
    100 examples: small model 0.053, large model 0.237
    400 examples: small model 0.034, large model 0.049
  1,600 examples: small model 0.029, large model 0.009
  6,400 examples: small model 0.028, large model 0.003

How to spend the budget
    4,000: 8 weights 0.081, 16 weights 0.035, 32 weights 0.042, 64 weights 0.184, 128 weights 0.545
   40,000: 8 weights 0.079, 16 weights 0.028, 32 weights 0.012, 64 weights 0.013, 128 weights 0.070
  400,000: 8 weights 0.079, 16 weights 0.028, 32 weights 0.010, 64 weights 0.004, 128 weights 0.005

Both have to grow
    4,000: best with  16 weights and   250 examples, error 0.035
   40,000: best with  32 weights and 1,250 examples, error 0.012
  400,000: best with  64 weights and 6,250 examples, error 0.004
```

[Back to the project](../README.md)
