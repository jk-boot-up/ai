# Training Loop with PyTorch: the story

**Five lines for each handful, and a power cut in the middle. The training goes on as if nothing had happened.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A well-equipped school

![you only bring the parts together](images/a-well-equipped-school.svg)

*you only bring the parts together*

We have trained a network by hand, and it could read digits. Now we get a well-equipped school. There is a helper who mixes the digits and deals them in handfuls of thirty-two. There is a network that knows all its weights by itself, almost nine thousand of them. And there is somebody who takes the steps. You only have to bring them together. That leaves you time for the important questions: is it learning, where does it make mistakes, and what happens if something breaks in the middle of the night?

```text
1,197 digits in 38 handfuls; a network with 8,970 weights
one handful: [32, 64] points, [32] answers
```

## Five lines

![five lines for each handful](images/five-lines.svg)

*five lines for each handful*

The heart of it is five lines, and you should know them by heart. Clear the old slopes. Go forwards, and measure the surprise. Walk back. Take a step. And make a note of how it went. That is done for each handful. After the first round, it already reads eighty-four percent of the watched digits. After the next, ninety-two, and after ten rounds, ninety-six. You will meet these five lines in almost every program for learning, no matter whether it is about pictures, language or music.

```text
round  1: surprise 1.798 while learning, 0.913 on watched digits, 84% right
round  2: surprise 0.528 while learning, 0.325 on watched digits, 92% right
round  5: surprise 0.157 while learning, 0.229 on watched digits, 92% right
round 10: surprise 0.078 while learning, 0.151 on watched digits, 96% right
```

## A power cut

![nothing is lost](images/a-power-cut.svg)

*nothing is lost*

After ten rounds, the light goes out. A power cut! With us, that would be no disaster, because everything takes only seconds. But a large training runs for weeks, and there something always breaks. So everything is stored from time to time. We build a new network, and it reads fourteen percent, as if it had never been to school. Then we load what we have stored, and it is back at ninety-six percent. It goes on with round eleven, as if nothing had happened.

```text
stored after round 10: 115 kB
a new network reads 14%
after loading: 96%, and it goes on with round 11
```

## What must be stored?

![the weights alone are not enough](images/what-must-be-stored.svg)

*the weights alone are not enough*

What do you have to store? The weights, of course. But that is not enough. The optimiser has a memory, too: how fast it was rolling, and how steep it usually was for each weight. If this is missing, it stumbles at first when it goes on. Then the number of the round, and the notes so far. In our tests, we checked it exactly. One training runs through, and the other is stored in the middle, and loaded again. In the end, all weights are the same, down to the last digit.

```text
stored after round 10: 115 kB
a new network reads 14%
after loading: 96%, and it goes on with round 11
```

## Where does it go wrong?

![look at which digits are mixed up](images/where-does-it-go-wrong.svg)

*look at which digits are mixed up*

In the exam, it reads ninety-six percent correctly. But a single number does not tell you much. So we make a table: in each row is the true digit, and in each column what was read. On the diagonal is everything that was right. Everything beside it is a mistake. The most common one: a five is read as a nine, three times. Now you know where to look. Perhaps the fives were written badly, or there were too few of them. Such a table is often worth more than a better network.

```text
96.3% right after 20 rounds
the most common mistake: a 5 read as a 9, 3 times
```

## The forgotten line

![no error message, just a bad result](images/the-forgotten-line.svg)

*no error message, just a bad result*

Finally, a mistake that everybody makes once. Leave out the first of the five lines, the one that clears the old slopes. There is no error message. The program runs, and everything looks normal. But the slopes of all handfuls pile up, and the steps go in the wrong direction. After three rounds, it reads only twenty-two percent, while the careful one is at ninety-two. This is typical for learning machines: they do not crash, they just quietly get bad. So always compare with something that you know.

```text
after three rounds: 92% right; if the slopes are never cleared: 22%
```

## What to remember

![five lines, and a safe place for everything](images/what-to-remember.svg)

*five lines, and a safe place for everything*

To sum up. With a library, a training has five lines for each handful: clear, forwards, back, step, and make a note. A helper deals the cards. Store everything from time to time, not only the weights, but also the memory of the optimiser. Then you can go on after every power cut. Do not only look at one number, but at which things are mixed up. And if the result is strangely bad without any error message, look first at whether the old slopes were cleared.

```text
round  1: surprise 1.798 while learning, 0.913 on watched digits, 84% right
round  2: surprise 0.528 while learning, 0.325 on watched digits, 92% right
round  5: surprise 0.157 while learning, 0.229 on watched digits, 92% right
round 10: surprise 0.078 while learning, 0.151 on watched digits, 96% right
```

## Everything the demo prints

```text
The parts
  1,197 digits in 38 handfuls; a network with 8,970 weights
  one handful: [32, 64] points, [32] answers

Round after round
  round  1: surprise 1.798 while learning, 0.913 on watched digits, 84% right
  round  2: surprise 0.528 while learning, 0.325 on watched digits, 92% right
  round  5: surprise 0.157 while learning, 0.229 on watched digits, 92% right
  round 10: surprise 0.078 while learning, 0.151 on watched digits, 96% right

A power cut
  stored after round 10: 115 kB
  a new network reads 14%
  after loading: 96%, and it goes on with round 11

The exam
  96.3% right after 20 rounds
  the most common mistake: a 5 read as a 9, 3 times

The forgotten line
  after three rounds: 92% right; if the slopes are never cleared: 22%
```

[Back to the project](../README.md)
