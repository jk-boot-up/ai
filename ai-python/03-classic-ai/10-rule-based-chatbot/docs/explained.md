# Rule-Based Chatbot: the story

**A listener that only turns your words into questions. People told it their secrets all the same.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A good listener

![a talk with nobody](images/a-good-listener.svg)

*a talk with nobody*

Listen to this talk. A person says: I am sad today. The answer comes: how long have you been sad today? The person says: my boss does not like me. Tell me more about your boss, says the other one, though a little clumsily. Because I am always late, says the person. Is that the real reason? It sounds like somebody who listens patiently, and asks good questions. But there is nobody. It is a tiny program with eight patterns. In the nineteen sixties, a professor wrote one like it. People told it their secrets.

```text
person:   I am sad today.
listener: How long have you been sad today?
person:   My boss does not like me.
listener: Tell me more about your boss does not like you.
person:   Because I am always late.
listener: Is that the real reason?
```

## The trick is a blank

![what follows goes into the blank](images/the-trick-is-a-blank.svg)

*what follows goes into the blank*

How does it work? The program has a list of patterns. One of them says: I am, and then anything. Whatever comes after I am goes into a drawer. You say: I am sad today. Into the drawer goes: sad today. Beside each pattern there is an answer with a blank: how long have you been, blank? The program takes the words out of the drawer, and puts them into the blank. Done. It does not know what sad means. It would do just the same with any other word.

```text
the pattern: I am *
the sentence: I am sad today; the star is: sad today
the answer: How long have you been {}?
```

## My becomes your

![a dozen words, turned round](images/my-becomes-your.svg)

*a dozen words, turned round*

There is one more small trick. If you say: I am angry with my brother, the answer must not be: how long have you been angry with my brother? The program has no brother. So it turns the point of view round. My becomes your, me becomes you, and I becomes you. Afraid that you leave me becomes: afraid that I leave you. A list of a dozen words is enough. It is a small thing, but it is the reason why the answers sound as if somebody had understood.

```text
angry with my brother -> angry with your brother
afraid that you leave me -> afraid that I leave you
```

## When nothing fits

![a sentence that always fits](images/when-nothing-fits.svg)

*a sentence that always fits*

What does it say when no pattern fits? The person says: the weather was nice. There is no pattern for the weather. So the program takes a sentence that always fits: I see, please go on. Or: that is interesting, can you say more? Think about how often people do the same, when they have not been listening. It is not a lie, and it keeps the talk going. And if several patterns fit, the heaviest one wins. The word computer weighs more than I am, because it is a better thing to talk about.

```text
person:   The weather was nice.
listener: I see. Please go on.
person:   Yesterday it rained.
listener: That is interesting. Can you say more?
```

## Nobody is at home

![nobody has understood anything](images/nobody-is-at-home.svg)

*nobody has understood anything*

Now let us play a mean trick on it. I am a glass of water, says the person. Do you like being a glass of water, asks the program, in all seriousness. I am not sad, says the person. How long have you been not sad? And then: my name is Eve. What is my name? The program has no idea. It does not remember a single word. The answer is pure nonsense. Two or three strange sentences are enough, and the wise listener falls apart.

```text
person:   I am a glass of water.
listener: Do you like being a glass of water?
person:   I am not sad.
listener: How long have you been not sad?
person:   My name is Eve. What is my name?
listener: Tell me more about your name is Eve What is your name.
```

## Why people believed it

![we hear a person where there is none](images/why-people-believed-it.svg)

*we hear a person where there is none*

The professor was shocked. His own secretary knew that it was only a program. Still, she asked him to leave the room, so that she could talk to it alone. We people are made that way. When something answers us in sentences, we feel that there is somebody. This feeling has a name, after his program: the Eliza effect. Keep it in mind when you meet the large language models later in this course. They can do incomparably more. But a good sentence alone never proves that somebody has understood you.

```text
person:   I am sad today.
listener: How long have you been sad today?
person:   My boss does not like me.
listener: Tell me more about your boss does not like you.
person:   Because I am always late.
listener: Is that the real reason?
```

## What to remember

![words in, question out](images/what-to-remember.svg)

*words in, question out*

To sum up. A chatbot made of rules has patterns with a blank. What you say goes into the blank, my becomes your, and out comes a question. If nothing fits, it says something that always fits. It understands nothing, it remembers nothing, and it can still seem wise. For small and fixed jobs, that is enough. For real talks, we need programs that learn language from very many texts. We will build one, step by step.

```text
the pattern: I am *
the sentence: I am sad today; the star is: sad today
the answer: How long have you been {}?
```

## Everything the demo prints

```text
A good listener
  person:   I am sad today.
  listener: How long have you been sad today?
  person:   My boss does not like me.
  listener: Tell me more about your boss does not like you.
  person:   Because I am always late.
  listener: Is that the real reason?

The trick: a pattern with a blank
  the pattern: I am *
  the sentence: I am sad today; the star is: sad today
  the answer: How long have you been {}?

Turning the words round
  angry with my brother -> angry with your brother
  afraid that you leave me -> afraid that I leave you

When nothing fits
  person:   The weather was nice.
  listener: I see. Please go on.
  person:   Yesterday it rained.
  listener: That is interesting. Can you say more?

When several patterns fit
  person:   I am tired of my computer.
  listener: Do machines worry you?

Nobody is at home
  person:   I am a glass of water.
  listener: Do you like being a glass of water?
  person:   I am not sad.
  listener: How long have you been not sad?
  person:   My name is Eve. What is my name?
  listener: Tell me more about your name is Eve What is your name.
```

[Back to the project](../README.md)
