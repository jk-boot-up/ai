# Sequence to Sequence: the story

**One network reads, and another writes. So "29 february 2024" becomes "2024-02-29", and one language becomes another.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A mess of dates

![different length, different order](images/a-mess-of-dates.svg)

*different length, different order*

In an office, letters arrive from everywhere. One says: february fifteen, twenty nineteen. Another: seven, dot, april, nineteen fifty-seven. Others just write numbers with dots. For the computer, all of them should have the same form: first the year, then the month, then the day. What goes in is sometimes eleven letters long, and sometimes eighteen. What comes out always has ten. And the order is different, because the year is at the back in the letter, and at the front in the result. Translating between languages is just the same.

```text
feb 15 2019          -> 2019-02-15
7. apr 1957          -> 1957-04-07
sep 26 2041          -> 2041-09-26
28. aug 2022         -> 2022-08-28
the network sees numbers: [19, 18, 15, 40, 4, 8, 40, 5] ..., from 43 signs
```

## One reads, and one writes

![listen to the end, then speak](images/one-reads-and-one-writes.svg)

*listen to the end, then speak*

We take two networks. The first is the reader. It goes through the date letter by letter, and at the end, its memory contains everything that it has read. We call that a thought: one hundred and twenty-eight numbers. Nobody knows what each single number means. Then the reader hands the thought to the writer. The writer has never seen the letter itself. It only knows the thought. From that, it writes: two, zero, one, nine, and so on, until it says finished. That is like an interpreter, who first listens to the end, and then speaks.

```text
180,491 weights; one thought of 128 numbers between reader and writer
before learning: feb 15 2019 -> '--4444444'
```

## A helping hand

![while learning, it sees the right letters](images/a-helping-hand.svg)

*while learning, it sees the right letters*

There is one difficulty when learning. The writer reads its own last letter each time, to know where it is. But at the beginning, it writes only nonsense, so it would learn from nonsense. Therefore, we give it a helping hand. While it is learning, we always show it the right letters up to this place, even if it would have written something else. It is like learning to ride a bicycle, when somebody holds the saddle. Later, in real use, it has to do it alone, and reads its own letters.

```text
180,491 weights; one thought of 128 numbers between reader and writer
before learning: feb 15 2019 -> '--4444444'
```

## Right to the last letter

![all of these are right](images/right-to-the-last-letter.svg)

*all of these are right*

The network practises with five thousand dates. Then come five hundred new ones. We are strict: only if every single letter is right does it count. It gets ninety-nine point eight percent! Even the twenty-ninth of February comes out right. Nobody ever told it that february is the number zero two. Nobody explained that the year belongs at the front, or that a one-digit day gets a zero in front. It worked all of that out from examples. That is impressive.

```text
surprise for each letter 2.62 -> 0.011
99.8% of 500 new dates right to the last letter
```

## And what it cannot do

![tidy, convincing, and wrong](images/and-what-it-cannot-do.svg)

*tidy, convincing, and wrong*

But now we write: twenty twenty-six, may one. The year is in front, for once. It has never seen that, and it answers with the twenty-second of May nineteen fifty. Complete nonsense! And for a date in eighteen fifty, it claims nineteen eighty, because it only knows years from nineteen fifty on. The worst thing is that it does not say: I am not sure. It lies with a perfectly straight face, in a perfectly tidy form. Remember this. You will meet the same thing again with the large language models, and there it is harder to notice.

```text
2026, may 1          -> 1950-05-22
the 1st of may 2026  -> 2026-01-13
1 may 1850           -> 1980-05-13
```

## The narrow place

![everything has to fit through here](images/the-narrow-place.svg)

*everything has to fit through here*

There is another weak point. Everything that the reader has read must fit into one single thought of fixed size. For a date, that is enough. But what if it is a long sentence, or a whole page? Then the interpreter has to listen for an hour, and afterwards say everything from memory. That cannot go well. The beginning would be long forgotten. This narrow place between reading and writing slowed everybody down for years. The way out is very human: let the writer look at the text again while writing.

```text
180,491 weights; one thought of 128 numbers between reader and writer
before learning: feb 15 2019 -> '--4444444'
```

## What to remember

![read, think, write](images/what-to-remember.svg)

*read, think, write*

To sum up. If something should be rewritten, take two networks. The reader turns it into a thought, and the writer turns the thought into something new. The two sides may have different lengths and another order. While learning, the writer sees the right letters, and later its own. It can work out the rules from examples, but if something comes that it does not know, it makes up something that looks right. And a long text does not fit into one thought. For that, there is a famous idea that is waiting for us.

```text
180,491 weights; one thought of 128 numbers between reader and writer
before learning: feb 15 2019 -> '--4444444'
```

## Everything the demo prints

```text
Dates from everywhere
  feb 15 2019          -> 2019-02-15
  7. apr 1957          -> 1957-04-07
  sep 26 2041          -> 2041-09-26
  28. aug 2022         -> 2022-08-28
  the network sees numbers: [19, 18, 15, 40, 4, 8, 40, 5] ..., from 43 signs

Two networks
  180,491 weights; one thought of 128 numbers between reader and writer
  before learning: feb 15 2019 -> '--4444444'

It learns
  surprise for each letter 2.62 -> 0.011
  99.8% of 500 new dates right to the last letter

New dates
  29 february 2024     -> 2024-02-29
  may 1, 2026          -> 2026-05-01
  31.12.1999           -> 1999-12-31
  3. oct 2010          -> 2010-10-03

What it has never learned
  2026, may 1          -> 1950-05-22
  the 1st of may 2026  -> 2026-01-13
  1 may 1850           -> 1980-05-13
```

[Back to the project](../README.md)
