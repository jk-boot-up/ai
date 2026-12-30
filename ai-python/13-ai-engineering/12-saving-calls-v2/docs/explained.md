# Saving Calls: the story

**In the evening, the library switches off its computer. In the morning, it still knows every answer. And twenty people who ask at once are served with one single call.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## It survives the night

![what is written down survives the night](images/it-survives-the-night.svg)

*what is written down survives the night*

In the evening, somebody asks at the library: when are you open? The program asks the paid model, and remembers the answer. Then the light goes out, and the computer is switched off. In the version by hand, everything would now be forgotten, because the memory was only in the program. This time, we write each answer into a small database, which is one single file. In the morning, the computer starts again. The same question comes, and there is not one new call. Several programs can also share this file. What one of them has paid for, all of them know.

```text
in the evening: 1 call for: When are you open?
switched off and on again, the same question: 0 calls
```

## Twenty at the same moment

![one goes into the kitchen, and the others wait](images/twenty-at-the-same-moment.svg)

*one goes into the kitchen, and the others wait*

At nine o'clock, the doors open, and twenty people ask the same new question at the same moment. The memory does not know it yet. Without precautions, all twenty would send off a call, and pay twenty times for one answer. So we do it like a family that wants to know when dinner is ready. One goes into the kitchen and asks, and the others wait at the door. The first question sets off, and the program notes that somebody is on their way. Everybody else waits for a moment, and gets the same answer. Twenty people, and one single call.

```text
20 people ask the same thing at once: 1 call
```

## Alike by meaning

![like twins: do not be in a hurry](images/alike-by-meaning.svg)

*like twins: do not be in a hurry*

In the version by hand, we counted common words. That could not tell extend a book from return a book. Now a real model compares the meaning. When are you open, and, what are your opening hours? They have hardly a word in common, and still get zero point seven three. How can I extend a book, and, can I keep it for longer? Zero point six nine. And extending and returning? Zero point five five. That is lower, as it should be. But the distance is not large. It is like with twins. If you look closely, you can tell them apart, but you should not be in a hurry.

```text
When are you open? / What are your opening hours? 0.73
How can I extend a book? / Can I keep my book longer? 0.69
How can I extend a book? / How can I return a book? 0.55
```

## How strict should it be?

![the more is saved, the more goes wrong](images/how-strict-should-it-be.svg)

*the more is saved, the more goes wrong*

From what point on do we say, that is the same question? Twenty-four people ask about six different things, each in their own words. If we are very strict, there are twenty-four calls, and nothing is saved. With a limit of zero point seven, it is nineteen, but one person gets a wrong answer. With zero point five, thirteen calls, and two wrong answers. That is much better than counting words, where every second one was misled. But two out of twenty-four is still a lot. If you ask how to extend your book, and are told where to return it, you will be annoyed.

```text
limit   calls   wrong answers
  0.9      24               0
  0.7      19               1
  0.6      16               2
  0.5      13               2
24 questions, and 6 different things that people want to know
```

## Have a second look

![careful, but so careful that nothing is saved](images/have-a-second-look.svg)

*careful, but so careful that nothing is saved*

Can we have both, few calls and no mistakes? We try a second look. If two questions seem similar, a small free model at home is asked: would both people be satisfied with the same answer? For extending and returning, it says no. Correct! With that, there is not one wrong answer left. But there are twenty-three calls again, out of twenty-four. Our little helper is so careful that it says no nearly every time. So we have saved almost nothing. That happens. An idea can sound good, and be useless in the end. Without counting, we would have been proud of it.

```text
How can I extend a book? / How can I return a book? the same? no
limit 0.5 with a check by the small model at home: 23 calls, 0 wrong answers
```

## What to remember

![saving is good, as long as nobody is misled](images/what-to-remember.svg)

*saving is good, as long as nobody is misled*

To sum up. Write the answers into a file, so that they survive a restart. If many people ask for the same new thing, send only one, and let the others wait. Both of these are always right, and never lead to a wrong answer. Comparing by meaning saves more, but there is a price. So count the wrong answers for several limits, with your own questions, before you decide. And if in doubt, be strict. A call costs a fraction of a cent, but a customer who has been misled costs more. One question is left in this chapter: when is it better to train a model yourself?

```text
limit   calls   wrong answers
  0.9      24               0
  0.7      19               1
  0.6      16               2
  0.5      13               2
24 questions, and 6 different things that people want to know
```

## Everything the demo prints

```text
It survives the night
  in the evening: 1 call for: When are you open?
  switched off and on again, the same question: 0 calls

Twenty at the same moment
  20 people ask the same thing at once: 1 call

Alike by meaning
  When are you open? / What are your opening hours? 0.73
  How can I extend a book? / Can I keep my book longer? 0.69
  How can I extend a book? / How can I return a book? 0.55

How strict should it be
  limit   calls   wrong answers
    0.9      24               0
    0.7      19               1
    0.6      16               2
    0.5      13               2
  24 questions, and 6 different things that people want to know

Have a second look
  How can I extend a book? / How can I return a book? the same? no
  limit 0.5 with a check by the small model at home: 23 calls, 0 wrong answers
```

[Back to the project](../README.md)
