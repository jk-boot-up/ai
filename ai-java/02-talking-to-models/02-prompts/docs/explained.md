# Prompts: the story

**The same model sorts one letter correctly, or eleven of twelve. The only difference is what you tell it, and only counting shows what helps.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A pile of letters

![four departments, and one pile](images/a-pile-of-letters.svg)

*four departments, and one pile*

You run an online shop, and every morning there is a pile of letters. My parcel is late. The cup has a crack. You took the money twice. Do you also have it in blue? Four departments could take care of them: delivery, damage, bill, and questions. Only, somebody has to sort. A rule with words does not get you far. The driver left it in the rain, and now the book is a sponge. There is no word like broken in it, and still everybody knows what is meant. That is a job for a language model.

```text
delivery  My parcel was supposed to come on Monday. It is Friday.
damage    The cup has a crack from top to bottom.
bill      You took the money twice from my account.
question  Do you also sell the blue one in large?
damage    The driver left it in the rain, and now the book is a sponge.
```

## Sort this letter!

![it cannot know what you know](images/sort-this-letter.svg)

*it cannot know what you know*

We begin as people often do, with a short wish. Sort this letter. The model reads about the book in the rain, and replies: the sentence you provided is a bit of a riddle, let us break it down. And then it begins to explain the art of words. It is not being silly. It does not know what you want! Sort, but into what? You know your four departments, and the model does not. Imagine that you had said that to a new colleague on the first morning, and then left the room. A prompt is a letter to somebody who knows nothing about you.

```text
The driver left it in the rain, and now the book is a sponge.
the model writes: The sentence you provided is a bit of a riddle or a play on words. Let's break it down: -- ...
```

## A clear task

![three things that belong in every prompt](images/a-clear-task.svg)

*three things that belong in every prompt*

So, once more, and clearly. You sort letters to an online shop. Answer with exactly one word: delivery, damage, bill, or question. Now it knows who it is, what it has to do, and what the answer looks like. And it obeys. One word comes back, and a Java program can work with that. For the book in the rain, it says: delivery. Hm. That is not completely stupid, since the driver is to blame. But the customer needs a new book, so it should have been damage. Is this prompt good, then? From a single letter, nobody can tell.

```text
the model writes: delivery
```

## Count, do not guess

![explaining did not help, showing did](images/count-do-not-guess.svg)

*explaining did not help, showing did*

Now we do what most people leave out. We take twelve letters, sort them by hand, and count. The vague wish gets one right, and that by accident. The clear task gets five. So we explain each department in a full sentence, carefully and in detail. And the result? Five again. All this effort for nothing! Then we try something else. No explanation, but four solved examples, one for each department. And suddenly, eleven of twelve are right. For small models especially, showing is often better than explaining. But you only know it because you have counted.

```text
vague           1 of 12 right, 11 unusable,   3 words of instructions
clear           5 of 12 right,  0 unusable,  17 words of instructions
explained       5 of 12 right,  1 unusable,  58 words of instructions
with examples  11 of 12 right,  0 unusable,  96 words of instructions
```

## Look at the mistakes

![each prompt makes mistakes of its own](images/look-at-the-mistakes.svg)

*each prompt makes mistakes of its own*

The number says how good it is. Only the mistakes say why. With the clear task, the model sends almost everything to the bill, even the lamp for the bathroom. With the long explanation, it is suddenly in love with another department. Now almost everything is a question. So the explanation did have an effect, only not the right one. With the examples, one mistake is left: the table that wobbles, because one leg is too short. It is a question, says the model. Perhaps one more example would help. But then you have to count again. Otherwise something else quietly gets worse.

```text
clear          says bill      for: My parcel was supposed to come on Monday. It is Friday.
clear          says bill      for: Do you also sell the blue one in large?
clear          says delivery  for: The driver left it in the rain, and now the book is a sponge.
clear          says bill      for: According to your page it is at my door. My door knows nothing about it.
clear          says bill      for: Is the lamp also suitable for a bathroom?
clear          says delivery  for: One leg is shorter than the others, the table wobbles.
clear          says bill      for: I moved. Please send it to the new address, it is still on its way.
explained      says unusable  for: The cup has a crack from top to bottom.
explained      says question  for: You took the money twice from my account.
explained      says question  for: According to your page it is at my door. My door knows nothing about it.
explained      says question  for: Why do I pay for shipping if I collect it myself?
explained      says question  for: One leg is shorter than the others, the table wobbles.
explained      says question  for: I moved. Please send it to the new address, it is still on its way.
explained      says question  for: The discount is missing on the invoice.
with examples  says question  for: One leg is shorter than the others, the table wobbles.
```

## Reading generously

![generous about the form, strict about the content](images/reading-generously.svg)

*generous about the form, strict about the content*

There is a small thing in the Java code that saves a lot of trouble. We asked for exactly one word. Mostly it comes, but sometimes the model writes: answer, colon, damage. A strict program would throw that away. Ours looks whether exactly one of the four departments is named, and takes it. And if two are named? Then it does not guess, but says: unusable. A person has a look at this letter. That is a good rule for every program with a model inside. Be generous about the form, and strict about the content.

```text
vague           1 of 12 right, 11 unusable,   3 words of instructions
clear           5 of 12 right,  0 unusable,  17 words of instructions
explained       5 of 12 right,  1 unusable,  58 words of instructions
with examples  11 of 12 right,  0 unusable,  96 words of instructions
```

## What to remember

![a prompt is tested like code](images/what-to-remember.svg)

*a prompt is tested like code*

To sum up. A prompt tells somebody who knows nothing about you who they are, what to do, and how to answer. Examples often help more than explanations, especially with small models. Longer is not better by itself. Collect letters with known answers, and count, before and after every change. Look at the mistakes, because they tell you what to try next. And keep the examples and the test apart. So a prompt is not a magic spell. It is a piece of your program, and it is tested like every other piece.

```text
vague           1 of 12 right, 11 unusable,   3 words of instructions
clear           5 of 12 right,  0 unusable,  17 words of instructions
explained       5 of 12 right,  1 unusable,  58 words of instructions
with examples  11 of 12 right,  0 unusable,  96 words of instructions
```

## Everything the demo prints

```text
The letters
  delivery  My parcel was supposed to come on Monday. It is Friday.
  damage    The cup has a crack from top to bottom.
  bill      You took the money twice from my account.
  question  Do you also sell the blue one in large?
  damage    The driver left it in the rain, and now the book is a sponge.

A vague wish
  The driver left it in the rain, and now the book is a sponge.
  the model writes: The sentence you provided is a bit of a riddle or a play on words. Let's break it down: -- ...

A clear task
  the model writes: delivery

Counting instead of guessing
  vague           1 of 12 right, 11 unusable,   3 words of instructions
  clear           5 of 12 right,  0 unusable,  17 words of instructions
  explained       5 of 12 right,  1 unusable,  58 words of instructions
  with examples  11 of 12 right,  0 unusable,  96 words of instructions

What is still wrong
  clear          says bill      for: My parcel was supposed to come on Monday. It is Friday.
  clear          says bill      for: Do you also sell the blue one in large?
  clear          says delivery  for: The driver left it in the rain, and now the book is a sponge.
  clear          says bill      for: According to your page it is at my door. My door knows nothing about it.
  clear          says bill      for: Is the lamp also suitable for a bathroom?
  clear          says delivery  for: One leg is shorter than the others, the table wobbles.
  clear          says bill      for: I moved. Please send it to the new address, it is still on its way.
  explained      says unusable  for: The cup has a crack from top to bottom.
  explained      says question  for: You took the money twice from my account.
  explained      says question  for: According to your page it is at my door. My door knows nothing about it.
  explained      says question  for: Why do I pay for shipping if I collect it myself?
  explained      says question  for: One leg is shorter than the others, the table wobbles.
  explained      says question  for: I moved. Please send it to the new address, it is still on its way.
  explained      says question  for: The discount is missing on the invoice.
  with examples  says question  for: One leg is shorter than the others, the table wobbles.
```

[Back to the project](../README.md)
