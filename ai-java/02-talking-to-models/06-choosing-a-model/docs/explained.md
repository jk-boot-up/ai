# Choosing a Model: the story

**A word list, a tiny model and a language model apply for the same job. All take the same exam, and the biggest one does not win.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Three candidates

![who gets the job?](images/three-candidates.svg)

*who gets the job?*

Your online shop is looking for somebody to sort the letters: delivery, damage, bill, or question. Three candidates apply. The first is a word list. If the letter says broken, it is damage. Simple as that. The second is a tiny model that cannot speak at all. It only puts sentences on a map of meanings. Then it looks for the nearest solved example, and takes its department. The third is a language model that can write whole letters itself. Whom would you hire? Most people point to the third one at once. Let us rather have an exam.

```text
word list        9 of 12 right
nearest         11 of 12 right
language model  10 of 12 right
```

## The same exam for everybody

![the biggest one does not win](images/the-same-exam-for-everybody.svg)

*the biggest one does not win*

All of them get the same eight solved examples, or their own words, to prepare. Then come twelve letters that nobody has seen before. The word list gets nine. Respect! That is the mark that the others have to beat. The language model gets ten. And the tiny model, which cannot speak a word? Eleven! Of course, one letter more or less is not a big difference. With twelve letters, that may be luck. But one thing is certain. The big one is not clearly better at this job, and most people would have bet on it.

```text
word list        9 of 12 right
nearest         11 of 12 right
language model  10 of 12 right
```

## What do they cost?

![fifteen times as long, thirty times as big](images/what-do-they-cost.svg)

*fifteen times as long, thirty times as big*

Now we ask about the salary. The word list needs practically nothing. The tiny model takes about seventeen thousandths of a second for a letter. The language model needs about a quarter of a second, so fifteen times as long. And then the size. The tiny one has forty-five megabytes, like a few photos. The big one has thirty times as much. On your computer, that is still fine. But if a million letters arrive, or if you have to pay for each call, then this difference suddenly becomes the most important one.

```text
word list          0 ms for a letter,    0 MB to download
nearest           17 ms for a letter,   45 MB to download
language model   260 ms for a letter, 1359 MB to download
```

## It knows when it is unsure

![doubt is a signal, and not a verdict](images/it-knows-when-it-is-unsure.svg)

*doubt is a signal, and not a verdict*

The tiny model has another nice quality. We can see how sure it is. How far is the best department ahead of the next one? With the cracked cup, it is far ahead. With the lamp for the bathroom, it is almost a tie, and that is exactly where it is wrong. So doubt is a useful signal! But be careful. With the wobbly table, it was just as unsure, and was right all the same. Being unsure does not mean being wrong. It only means: here, it would be worth asking somebody else.

```text
0.32 delivery  right My parcel was supposed to come on Monday. It is Friday.
0.33 damage    right The cup has a crack from top to bottom.
0.32 bill      right You took the money twice from my account.
0.18 question  right Do you also sell the blue one in large?
0.20 damage    right The driver left it in the rain, and now the book is a sponge.
0.12 delivery  right According to your page it is at my door. My door knows nothing about it.
0.08 bill      right Why do I pay for shipping if I collect it myself?
0.06 damage    wrong Is the lamp also suitable for a bathroom?
0.07 damage    right One leg is shorter than the others, the table wobbles.
0.10 delivery  right I moved. Please send it to the new address, it is still on its way.
0.16 bill      right The discount is missing on the invoice.
0.35 question  right Until when are you open on Saturday?
```

## The small one first

![passing on only helps if the other one knows more](images/the-small-one-first.svg)

*passing on only helps if the other one knows more*

That leads to an idea that is used a lot. The small one answers everything that it is sure about. Only the doubtful letters go to the big one. That is fast and cheap for most of them, and careful for the rest. We try it out. Four letters are passed on, and the result is eleven. The same as before! And if we pass on even more, it gets worse, only ten. Why? Because the big one is not better at this job. Asking a second person only helps if that person knows more. A nice idea is not enough, you have to measure it.

```text
sure from 0.05: 11 of 12 right,  0 passed on
sure from 0.10: 11 of 12 right,  4 passed on
sure from 0.20: 10 of 12 right,  8 passed on
```

## The questions that are not in the exam

![some questions are not answered by any number](images/the-questions-that-are-not-in-the-exam.svg)

*some questions are not answered by any number*

Quality, time and size can be measured. But there are more questions, and they often decide. May these letters leave your house at all? If not, the model has to run on your own computer. Which languages do your customers write in? What does the licence allow? And what happens if the provider switches the model off next year? If the rest of your program only knows a small Java interface, then changing is easy. All three of our candidates sit behind the same interface. Exchanging one for another takes a single line.

```text
word list          0 ms for a letter,    0 MB to download
nearest           17 ms for a letter,   45 MB to download
language model   260 ms for a letter, 1359 MB to download
```

## What to remember

![the smallest one that does the job](images/what-to-remember.svg)

*the smallest one that does the job*

To sum up. Do not begin with the biggest model, begin with an exam. Take your own tasks, and letters that no candidate knows. Let something very simple take part, too, because it is the mark to beat. Compare quality, time and size, and do not make too much of a small lead. A small model that knows its doubts can work together with a big one, but only if the big one is really better. And put everything behind one Java interface. Then you can simply repeat the exam when the next model comes along.

```text
word list        9 of 12 right
nearest         11 of 12 right
language model  10 of 12 right
```

## Everything the demo prints

```text
The exam
  word list        9 of 12 right
  nearest         11 of 12 right
  language model  10 of 12 right

What they need
  word list          0 ms for a letter,    0 MB to download
  nearest           17 ms for a letter,   45 MB to download
  language model   260 ms for a letter, 1359 MB to download

What the small one is unsure about
  0.32 delivery  right My parcel was supposed to come on Monday. It is Friday.
  0.33 damage    right The cup has a crack from top to bottom.
  0.32 bill      right You took the money twice from my account.
  0.18 question  right Do you also sell the blue one in large?
  0.20 damage    right The driver left it in the rain, and now the book is a sponge.
  0.12 delivery  right According to your page it is at my door. My door knows nothing about it.
  0.08 bill      right Why do I pay for shipping if I collect it myself?
  0.06 damage    wrong Is the lamp also suitable for a bathroom?
  0.07 damage    right One leg is shorter than the others, the table wobbles.
  0.10 delivery  right I moved. Please send it to the new address, it is still on its way.
  0.16 bill      right The discount is missing on the invoice.
  0.35 question  right Until when are you open on Saturday?

The small one first
  sure from 0.05: 11 of 12 right,  0 passed on
  sure from 0.10: 11 of 12 right,  4 passed on
  sure from 0.20: 10 of 12 right,  8 passed on
```

[Back to the project](../README.md)
