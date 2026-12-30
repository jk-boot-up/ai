# Agent Memory: the story

**On Monday, you tell your assistant about your allergy. A week later, it suggests a nut cake. Unless it has kept a diary.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A conversation on Monday

![a friend would know what matters](images/a-conversation-on-monday.svg)

*a friend would know what matters*

It is Monday evening. Nora is chatting with her assistant. She tells it her name, and that she is allergic to nuts. She lives in Bergen. It has been raining all day. Her dog is called Milo, and he has eaten her slipper. Ten sentences, as people just chat. Some of it will still be important in a year, and some of it will already be forgotten by tomorrow. A good friend would know the difference. They would forget the slipper, but never the nuts. Does the assistant know that, too? We will ask it, once on the same evening, and once a week later.

```text
Hello, my name is Nora.
I am allergic to nuts.
I live in Bergen.
It was raining all day.
10 sentences in all
```

## Only a short memory

![every day, it gets to know you all over again](images/only-a-short-memory.svg)

*every day, it gets to know you all over again*

At first, the assistant has only a short memory. It keeps the last four sentences. That is quite realistic, because a model, too, can only take in so much at a time. If something new comes in, the oldest thing drops out. So on the same evening, we ask: what is my name? I do not know that. What cake can I eat? I do not know that. Of five questions, it can answer one, about the colour, because that was almost at the end. And a week later, after a restart, it is zero. It is like talking to a goldfish. Every day, it gets to know you all over again.

```text
it still knows the last 4 sentences
What is my name? I do not know that.
What cake can I eat? I do not know that.
on the same evening: 1 of 5 right
a week later, after a restart: 0 of 5 right
```

## Write down what matters

![a long story, and one line in the file](images/write-down-what-matters.svg)

*a long story, and one line in the file*

So it gets a diary, a small file on the disk. But what goes into it? If it wrote down everything, the diary would soon be as thick as a telephone book, and nobody would find anything. So it listens for certain things: a name, a town, a pet, an allergy. I am allergic to nuts: that goes under allergy. I live in Bergen: under town. It was raining all day: nothing. In the end, ten sentences have become five short notes. That is like at the doctor's. They listen to your whole story, and in the file, there is one line.

```text
I am allergic to nuts. -> allergy: nuts
I live in Bergen. -> town: Bergen
It was raining all day. -> nothing to remember
10 sentences, and 5 notes
```

## One week later

![the talker forgets, but the diary does not](images/one-week-later.svg)

*the talker forgets, but the diary does not*

A week has gone by. The computer was switched off in the meantime. Nora comes back, and asks: what cake can I eat? The short memory is empty. But the assistant looks into its diary, and says: careful, you cannot have nuts. It knows her name, her town, and her dog as well. Five out of five. And she had to tell it only once. Look at what has happened. The part that talks has stayed the same. It still forgets everything. But next to it, there is now a file that it writes into, and reads from. Nearly every assistant that remembers you works like that.

```text
What is my name? You are Nora.
What cake can I eat? Careful, you cannot have nuts.
Where do I live? You live in Bergen.
5 of 5 right
```

## When something changes

![the new one counts, and the old one is only history](images/when-something-changes.svg)

*the new one counts, and the old one is only history*

People change. Nora says: I moved to Porto. Now both are in her story, Bergen and Porto. If the diary simply collected everything, there would be two towns in it, and the assistant would have to guess. So the new entry takes the place of the old one. Where do I live? In Porto. The old one is still kept below it, with the date, but it no longer counts. That is useful if somebody has made a mistake. A memory that only adds things gets worse over the years. A good one also tidies up.

```text
I moved to Porto. Where do I live? You live in Porto.
in the diary: Bergen, then Porto
```

## Forget it

![build the eraser along with it](images/forget-it.svg)

*build the eraser along with it*

And there is one more thing that a memory has to be able to do, and many cannot: forget. An allergy is a private matter. If Nora says, please forget that, then it has to be gone. Not just hidden, and not just crossed out. We take the entry out, and write the file again. Then we look for the word nuts in the file, and it is no longer there. Only now is the promise kept. In many countries, this is not just polite, but the law. So whenever you build a memory, build the eraser along with it.

```text
What cake can I eat? I do not know that.
the word nuts is still in the file: False
```

## What to remember

![remember what matters, and be able to forget](images/what-to-remember.svg)

*remember what matters, and be able to forget*

To sum up. A model remembers nothing by itself. For the conversation, there is a short memory that sends along the last few sentences. For everything that should last, there is a diary in a file. Write down only what will still matter in a month. Let new things replace old ones. And make sure that something can really be deleted. Our diary only notices sentences that follow a pattern. If Nora says, nuts make my throat swell up, it hears nothing. For that, one has to understand the meaning, and that is what a real model does in the next version.

```text
What is my name? You are Nora.
What cake can I eat? Careful, you cannot have nuts.
Where do I live? You live in Bergen.
5 of 5 right
```

## Everything the demo prints

```text
A conversation on Monday
  Hello, my name is Nora.
  I am allergic to nuts.
  I live in Bergen.
  It was raining all day.
  10 sentences in all

Only a short memory
  it still knows the last 4 sentences
  What is my name? I do not know that.
  What cake can I eat? I do not know that.
  on the same evening: 1 of 5 right
  a week later, after a restart: 0 of 5 right

Write down what matters
  I am allergic to nuts. -> allergy: nuts
  I live in Bergen. -> town: Bergen
  It was raining all day. -> nothing to remember
  10 sentences, and 5 notes

One week later
  What is my name? You are Nora.
  What cake can I eat? Careful, you cannot have nuts.
  Where do I live? You live in Bergen.
  5 of 5 right

When something changes
  I moved to Porto. Where do I live? You live in Porto.
  in the diary: Bergen, then Porto

Forget it
  What cake can I eat? I do not know that.
  the word nuts is still in the file: False
```

[Back to the project](../README.md)
