# Saving Calls: the story

**At the counter, forty people ask about the opening hours. Nobody would look them up forty times. So why should a program pay for the same answer again and again?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Forty times the same question

![whoever remembers pays only once](images/forty-times-the-same-question.svg)

*whoever remembers pays only once*

You are sitting at the counter of a library. In the morning, somebody asks when you are open. You look it up. A minute later, the next person asks. Do you look it up again? Of course not, you still know it. A program that asks a paid model does look it up again, every single time, and it pays each time. So we give it a memory. A thousand questions arrive in one day. If a question comes again, letter by letter, we take the old answer. In place of a thousand calls, there are only two hundred and twenty-one. And not one answer is wrong.

```text
1,000 questions in one day, for example: what do i need for a new card
remember them letter by letter: 221 calls, 0 wrong answers
```

## Tidy up first

![small letters, no signs](images/tidy-up-first.svg)

*small letters, no signs*

We can save much more. One person writes, where can I park, with a question mark. The next one shouts it in capitals. A third one forgets the question mark. For a strict memory, these are three different questions. For you, they are one. So we tidy up first. We make all the letters small, and remove signs and double spaces. Only then do we look into the memory. Now there are only forty calls left out of a thousand. And still, not one answer is wrong. This costs nothing, and it is not risky. So always do it first.

```text
WHERE CAN I PARK and Where can i park? both become: where can i park
remember them tidied up: 40 calls, 0 wrong answers
```

## When saving becomes a mistake

![six calls saved, and 88 people misled](images/when-saving-becomes-a-mistake.svg)

*six calls saved, and 88 people misled*

Can we go even further? How can I extend a book, and how do I extend a book: those mean the same. So let us also take the answer if two questions are similar. We count how many words they share. If we are strict, nothing changes. If we are more generous, we save six more calls. But suddenly, eighty-eight people get a wrong answer! Why? How can I extend a book, and how can I return a book. Only one word is different, but it is the most important one. For the computer, both pairs are equally similar.

```text
how can i extend a book, how do i extend a book: 0.71 alike
how can i extend a book, how can i return a book: 0.71 alike
limit   calls   wrong answers
  0.9      40               0
  0.7      34              88
  0.5      25             185
```

## Answers can go off

![write a last day of use on it](images/answers-can-go-off.svg)

*write a last day of use on it*

There is one more danger. At noon, the library changes its opening hours. The memory knows nothing about that. It still gives the old answer, one hundred and sixty-three times until the evening. People are standing in front of a closed door. Answers are like milk, they go off. So we write a last day of use on each of them. Here, an answer may be used for the next fifty questions, and after that, we ask again. Now only two people get the old hours. In return, we have almost four hundred calls in place of forty. So keep things that never change for a long time, and prices only briefly.

```text
kept for ever           40 calls, the old opening hours were given 163 times
kept for 50 questions  389 calls, the old opening hours were given 2 times
```

## The same beginning

![what never changes comes first](images/the-same-beginning.svg)

*what never changes comes first*

What if every question is really new? Even then, you can save. In front of each question, there is usually a long introduction. You are a friendly assistant at a library, these are our rules, and so on. In our example, it has two thousand words, and the question itself only twenty. You pay for this introduction every time. Many services can remember the beginning. Then it costs only a small part, here a tenth. In place of two million words, we pay for about two hundred thousand. But it has to be exactly the same beginning. If you put the time of day at the very top, you lose everything.

```text
paid in full each time   2,020,000 words to pay for
beginning remembered       221,800 words to pay for
```

## What to remember

![ask your memory first](images/what-to-remember.svg)

*ask your memory first*

To sum up. Before you ask a model, look whether you already have the answer. Tidy up the question first, because that saves the most, and it is safe. Be careful with questions that are only similar. One single word can change everything. Give every answer a last day of use, and never mix up the answers of different people. And put whatever is always the same at the beginning. We have written this memory ourselves, in a few lines. In practice, it has to survive a restart, and many programs share it. For that, there are finished tools, and they come next.

```text
how can i extend a book, how do i extend a book: 0.71 alike
how can i extend a book, how can i return a book: 0.71 alike
limit   calls   wrong answers
  0.9      40               0
  0.7      34              88
  0.5      25             185
```

## Everything the demo prints

```text
The same question again
  1,000 questions in one day, for example: what do i need for a new card
  remember them letter by letter: 221 calls, 0 wrong answers

Written a little differently
  WHERE CAN I PARK and Where can i park? both become: where can i park
  remember them tidied up: 40 calls, 0 wrong answers

Meant the same
  how can i extend a book, how do i extend a book: 0.71 alike
  how can i extend a book, how can i return a book: 0.71 alike
  limit   calls   wrong answers
    0.9      40               0
    0.7      34              88
    0.5      25             185

An answer can go off
  kept for ever           40 calls, the old opening hours were given 163 times
  kept for 50 questions  389 calls, the old opening hours were given 2 times

The same beginning
  paid in full each time   2,020,000 words to pay for
  beginning remembered       221,800 words to pay for
```

[Back to the project](../README.md)
