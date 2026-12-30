# Evaluation: the story

**A language model marks the answers of a help desk. That is quick and cheap. But who marks the examiner?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Twenty answers

![only somebody who understands language can mark that](images/twenty-answers.svg)

*only somebody who understands language can mark that*

How long can I return a shoe? The solution says, fourteen days. The help desk answers: you have two weeks to send it back. Is that right? Of course it is, you say. But for a simple rule, fourteen days and two weeks are quite different. Only somebody who understands language can mark this. We have twenty such answers. A person has marked them all, and ten are right, and ten are wrong. That took a few minutes. But tomorrow, there will be two thousand, and nobody has time for that. So we would like to hand the job over to a language model.

```text
How long can I return a shoe? You have two weeks to send it back.
the solution says: 14 days
a person has marked all 20: 10 are right, 10 are wrong
```

## An examiner with a feeling

![a stopped clock is right twice a day](images/an-examiner-with-a-feeling.svg)

*a stopped clock is right twice a day*

We show the model a question and an answer, and ask: is that right or wrong? It says wrong. And the next one? Wrong. All twenty are wrong! So it agrees with the person in ten of twenty cases. Half of them, that does not sound so bad, does it? But a stopped clock is also right twice a day. There is a number for this that takes away pure chance. Zero means no better than guessing, and one means complete agreement. Our examiner gets exactly zero. And that is no wonder. How should it know how long this shop takes back its shoes?

```text
agrees with the person in 10 of 20, beyond chance: 0.00
it calls 0 answers right, and 20 wrong
```

## Give it the solution

![compare, and do not guess](images/give-it-the-solution.svg)

*compare, and do not guess*

So we do what every teacher does, and put the solution next to it. Now the model no longer has to know anything. It only has to compare. And it agrees with the person in seventeen of twenty cases. Beyond chance, that is zero point seven, a good value. We look at the three mistakes. It has not recognised the two weeks as fourteen days. And it let through the sentence, yes, we have all sizes, although the largest one is forty-six. So you now know how far you can trust it, and where to be careful. You could not have found that out without the marks of the person.

```text
agrees with the person in 17 of 20, beyond chance: 0.70
  says wrong: You have two weeks to send it back.
  says wrong: Our largest size is 46.
  says right: Yes, we have all sizes.
```

## The favourite place

![it likes whatever it has read last](images/the-favourite-place.svg)

*it likes whatever it has read last*

Often, you want to know which of two answers is better. So we show the model eight pairs. We open at nine. The shop opens at nine o'clock. They are equally good. To be fair, we show each pair twice, the second time the other way round. What should come out? About half and half. But the first place wins only three times out of sixteen, and the second one thirteen times! The model simply likes what it has read last. In five of the eight pairs, it even contradicts itself. If you had only asked once, you would have thought that it had a reason.

```text
8 pairs of equally good answers, each shown both ways round
the first place wins 3 of 16 times
the same answer wins both times in 3 of 8 pairs
```

## Ready-made statistics

![twelve to eight is no reason to celebrate](images/ready-made-statistics.svg)

*twelve to eight is no reason to celebrate*

And at the end, there is the old question: progress, or luck? By hand, we tossed ten thousand coins. A library does it with one line, and exactly. One hundred and fifty-three to ninety-six is luck in less than one of a thousand cases. So that is real progress. Twelve to eight also sounds like a win. But it would be luck in every second case! So if somebody shows you such a result, and wants to celebrate, ask for more questions. A good examiner is of no use if you then draw the wrong conclusions from its marks.

```text
only the new one right 153 times, only the old one 96 times: luck in 0.04% of all cases
only the new one right 12 times, only the old one 8 times: luck in 50.34% of all cases
```

## What to remember

![first examine the examiner](images/what-to-remember.svg)

*first examine the examiner*

To sum up. A language model can mark answers, but first, you have to examine the examiner. Mark a few dozen yourself, and compare, beyond pure chance. Give it the solution, so that it only has to compare. If it is to choose between two, show them both ways round. Look at its mistakes one by one. And at the end, ask whether it might have been luck. With such an exam in your pocket, you can improve your program every day without breaking anything. But every exam also costs calls. So it is time to save some of them.

```text
agrees with the person in 10 of 20, beyond chance: 0.00
it calls 0 answers right, and 20 wrong
```

## Everything the demo prints

```text
Twenty answers
  How long can I return a shoe? You have two weeks to send it back.
  the solution says: 14 days
  a person has marked all 20: 10 are right, 10 are wrong

An examiner with a good feeling
  agrees with the person in 10 of 20, beyond chance: 0.00
  it calls 0 answers right, and 20 wrong

Give it the solution
  agrees with the person in 17 of 20, beyond chance: 0.70
    says wrong: You have two weeks to send it back.
    says wrong: Our largest size is 46.
    says right: Yes, we have all sizes.

Whoever comes first
  8 pairs of equally good answers, each shown both ways round
  the first place wins 3 of 16 times
  the same answer wins both times in 3 of 8 pairs

Ready-made statistics
  only the new one right 153 times, only the old one 96 times: luck in 0.04% of all cases
  only the new one right 12 times, only the old one 8 times: luck in 50.34% of all cases
```

[Back to the project](../README.md)
