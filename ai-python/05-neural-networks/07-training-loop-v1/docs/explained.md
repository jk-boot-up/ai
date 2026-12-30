# Training Loop: the story

**A network goes to school. After a few seconds, it can read handwritten digits, and knows when to stop.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The first day at school

![each digit has eight times eight points](images/the-first-day-at-school.svg)

*each digit has eight times eight points*

A small network comes to school. It should learn to read handwritten digits. Each one is a tiny picture of eight times eight points, and each point is lighter or darker. The teacher has made three piles. From the large pile, the network may learn. The second one is only for watching, to see whether it is making progress. The third is for the exam at the end, and it stays locked away until then. Nobody may look into it earlier, or the result would be worthless.

```text
1,197 to learn from, 300 to watch the progress, 300 for the exam
```

## It knows nothing

![ten shares, and none is much larger than the others](images/it-knows-nothing.svg)

*ten shares, and none is much larger than the others*

Before school, all weights are random. We show it a six and ask what it is. It gives ten answers at once, one share for each digit, and together they make one hundred percent. But none of them gets more than eighteen. It does not have a clue! It is right in thirteen percent of all cases, and with pure guessing it would be ten. Its surprise about the truth is two point three. Remember this number: with ten possible answers, that is what somebody has who knows nothing at all.

```text
2,410 weights, 13% right, surprise 2.32
its first answer for a 6: at most 18% for any digit
```

## One handful

![four things, over and over again](images/one-handful.svg)

*four things, over and over again*

Now the lesson begins. The teacher takes a handful of thirty-two digits. First, forwards: the network says what it thinks. Then we look at how surprised it is by the right answers. Then back: the blame walks through all weights. And at the end, one small step. The surprise falls from two point three one to two point two six. That is tiny, but it is a start. These four things are the heart of every training: forwards, how wrong, back, and a small step. Nothing else ever happens, not even in the largest models.

```text
32 digits, forwards, back, one small step: surprise 2.31 becomes 2.26
```

## Round after round

![fast at first, then more and more slowly](images/round-after-round.svg)

*fast at first, then more and more slowly*

When all handfuls have been used, one round is over. The digits are mixed like cards, and it goes on. After the first round, the surprise is at one point seven, and after five, at zero point four. After twenty, it is close to zero point one. At the beginning, everything goes fast, and later more and more slowly, just as when you learn a language. After each round, we also look at the digits that are only watched. There, too, the surprise gets smaller. So the network is not only learning by heart, it really understands.

```text
round   1: surprise 1.724 on known digits, 1.706 on watched ones
round   5: surprise 0.426 on known digits, 0.400 on watched ones
round  20: surprise 0.125 on known digits, 0.150 on watched ones
round  78: surprise 0.039 on known digits, 0.094 on watched ones
stopped after 78 rounds, and took the weights of round 68
```

## When is school over?

![keep the best, not the last](images/when-is-school-over.svg)

*keep the best, not the last*

When should we stop? If you go on for ever, the network starts to learn its digits by heart, and gets worse with new ones. So we keep an eye on the watched pile. If nothing has improved there for ten rounds, it is over. Here, that was after seventy-eight rounds. And we do not take the last weights, but the best, which were from round sixty-eight. It is like taking photos: you take many, and keep the most beautiful one. This saves time, and at the same time it protects against learning by heart.

```text
round   1: surprise 1.724 on known digits, 1.706 on watched ones
round   5: surprise 0.426 on known digits, 0.400 on watched ones
round  20: surprise 0.125 on known digits, 0.150 on watched ones
round  78: surprise 0.039 on known digits, 0.094 on watched ones
stopped after 78 rounds, and took the weights of round 68
```

## The exam

![the more examples, the better it reads](images/the-exam.svg)

*the more examples, the better it reads*

Now we open the third pile. Three hundred digits that it has never seen. It reads almost ninety-nine percent of them correctly! There are only a few mistakes. A four was read as a seven, but with only sixty-one percent, so it was in doubt. A one was read as an eight, and there it was quite sure, and still wrong. And how much does practice matter? With fifty digits to learn from, it gets eighty-three percent. With two hundred, ninety-three. More examples are often better than a cleverer network.

```text
98.7% right
a 4 was read as a 7, with 61%
a 1 was read as a 8, with 85%
a 6 was read as a 8, with 82%
```

## What to remember

![the same loop for small and large networks](images/what-to-remember.svg)

*the same loop for small and large networks*

To sum up. A training is a loop. Take a handful, go forwards, look at how wrong it is, walk back with the blame, and take a small step. When all of them have been seen, mix them and begin again. After each round, look at examples that are only watched. Keep the best weights, and stop when nothing gets better any more. Only then comes the exam, exactly once. With this loop, you can train everything: a reader of digits, a translator, and a model that talks to you.

```text
32 digits, forwards, back, one small step: surprise 2.31 becomes 2.26
```

## Everything the demo prints

```text
Three piles of digits
  1,197 to learn from, 300 to watch the progress, 300 for the exam

Before school
  2,410 weights, 13% right, surprise 2.32
  its first answer for a 6: at most 18% for any digit

One handful
  32 digits, forwards, back, one small step: surprise 2.31 becomes 2.26

Round after round
  round   1: surprise 1.724 on known digits, 1.706 on watched ones
  round   5: surprise 0.426 on known digits, 0.400 on watched ones
  round  20: surprise 0.125 on known digits, 0.150 on watched ones
  round  78: surprise 0.039 on known digits, 0.094 on watched ones
  stopped after 78 rounds, and took the weights of round 68

The exam
  98.7% right
  a 4 was read as a 7, with 61%
  a 1 was read as a 8, with 85%
  a 6 was read as a 8, with 82%

Too few examples
     50 digits to learn from: 83% right
    200 digits to learn from: 93% right
  1,197 digits to learn from: 99% right
```

[Back to the project](../README.md)
