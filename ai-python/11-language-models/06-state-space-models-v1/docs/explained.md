# State-Space Models: the story

**One reader leafs back for every word. Another has only a small note in their hand. Who is quicker?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Two readers

![the note always costs the same](images/two-readers.svg)

*the note always costs the same*

Two people are reading a thick book. The first one leafs back to the beginning for every new word, and looks at everything again. That is what a transformer does. The second one never leafs back. They hold a small note in their hand, and change it a little with every word. After a million words, the first one needs sixty-four million multiplications for the next word. The second one needs two hundred and fifty-six, just as on the first page. That sounds like magic. But what must be on such a note, so that nothing important gets lost?

```text
after       100 words:      6,400 by looking back, 256 with the note
after    10,000 words:    640,000 by looking back, 256 with the note
after 1,000,000 words: 64,000,000 by looking back, 256 with the note
```

## One number as a note

![like the smell in a kitchen](images/one-number-as-a-note.svg)

*like the smell in a kitchen*

Let us begin very small, with a single number. With each word, the old fades a little, and the new comes in. It is like the smell in a kitchen. You still smell what was cooked just now, and hardly anything from yesterday. How fast it fades is up to us. If half of it stays each time, there are only three percent left after five words. If ninety-nine percent stay, there are still sixty-one percent after fifty. So one note can be good for what happened just now, and another one for what was long ago.

```text
keeps 50%: of one event, 3% are left after 5 words, and 0% after 50
keeps 90%: of one event, 59% are left after 5 words, and 1% after 50
keeps 99%: of one event, 95% are left after 5 words, and 61% after 50
```

## The whole past in a few numbers

![first roughly, then finer and finer](images/the-whole-past-in-a-few-numbers.svg)

*first roughly, then finer and finer*

Now it gets really clever. We take several numbers. The first one remembers the average of everything so far. The second one, whether it has risen or fallen on the whole. The third one, whether there was a hill in the middle, and so on, finer and finer. After each word, all of them are corrected a little. How this has to be done can be calculated exactly. With four numbers, the memory is still very rough. With thirty-two, it is almost perfect. Five thousand values are held in thirty-two numbers, and the error is only two thousandths!

```text
  500 values in  4 numbers: off by 0.749
  500 values in 16 numbers: off by 0.211
  500 values in 32 numbers: off by 0.017
5,000 values in  4 numbers: off by 0.749
5,000 values in 16 numbers: off by 0.208
5,000 values in 32 numbers: off by 0.002
```

## Read the note back

![a thousand values from twenty-four numbers](images/read-the-note-back.svg)

*a thousand values from twenty-four numbers*

Can we check that? We take a melody of a thousand values, and note it in twenty-four numbers. Then we throw the melody away, and only keep the note. Now we ask: what was there at the beginning, in the middle, and shortly before the end? The note says zero point four seven, and it really was zero point four seven. In the middle, it says zero point nine two, and in truth it was zero point nine three. We have never leafed back. The whole melody was in these few numbers, like a drawing with just a few lines.

```text
really there    0.47  -1.41   0.93  -0.60   1.84
from the note   0.47  -1.42   0.92  -0.62   1.84
```

## All at once

![fast in training, and cheap in reading](images/all-at-once.svg)

*fast in training, and cheap in reading*

There is one objection. If each note depends on the one before, you have to do one word after the other. And that is slow in the training. That was exactly the trouble with the older networks with a memory. But here, there is a way out. Every word leaves an echo that gets weaker and weaker. The note is simply the sum of all these echoes. And there is a very fast method for adding up echoes for all words at the same time. We have tried both, and the result is the same. So you train everything at once, and later read word by word.

```text
the same result: True
```

## What it cannot do

![chance does not fit on a small note](images/what-it-cannot-do.svg)

*chance does not fit on a small note*

Is there a catch? Of course. We take a thousand numbers without any order, thrown with dice, and note them in thirty-two. Then we read them back. The result is useless. It is almost as wrong as if we had written down nothing at all. A melody can be described briefly, because it has a pattern. Chance has none. It is the same with a telephone number from chapter one of a book. If you have not written it down, it is gone. Those who leaf back can still find it. So a note is wonderful for the course of things, but bad for exact details.

```text
1,000 numbers without any order: off by 0.97, and they are only about 1.00 large
```

## What to remember

![a small note, and no leafing back](images/what-to-remember.svg)

*a small note, and no leafing back*

To sum up. Instead of leafing back, you can carry a note that always stays the same size. Then the millionth word costs no more than the first. With the right table, a few numbers hold the whole course of the past, first roughly, and then more and more finely. In training, all words are calculated at once. But whatever has no pattern gets lost. Our reader has one more weakness. It writes everything down, whether it is important or not. In the next project, it learns to choose what is worth a note.

```text
after       100 words:      6,400 by looking back, 256 with the note
after    10,000 words:    640,000 by looking back, 256 with the note
after 1,000,000 words: 64,000,000 by looking back, 256 with the note
```

## Everything the demo prints

```text
One number as a note
  keeps 50%: of one event, 3% are left after 5 words, and 0% after 50
  keeps 90%: of one event, 59% are left after 5 words, and 1% after 50
  keeps 99%: of one event, 95% are left after 5 words, and 61% after 50

One after the other, or all at once
  the same result: True

The whole past in a few numbers
    500 values in  4 numbers: off by 0.749
    500 values in 16 numbers: off by 0.211
    500 values in 32 numbers: off by 0.017
  5,000 values in  4 numbers: off by 0.749
  5,000 values in 16 numbers: off by 0.208
  5,000 values in 32 numbers: off by 0.002

Read the note back
  really there    0.47  -1.41   0.93  -0.60   1.84
  from the note   0.47  -1.42   0.92  -0.62   1.84

What does the next word cost
  after       100 words:      6,400 by looking back, 256 with the note
  after    10,000 words:    640,000 by looking back, 256 with the note
  after 1,000,000 words: 64,000,000 by looking back, 256 with the note

What it cannot do
  1,000 numbers without any order: off by 0.97, and they are only about 1.00 large
```

[Back to the project](../README.md)
