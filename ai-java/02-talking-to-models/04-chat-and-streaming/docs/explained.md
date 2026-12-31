# Chat and Streaming: the story

**A travel desk answers word by word, so nobody has to wait. And it remembers who is asking, without reading the whole conversation each time.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Word by word

![the reader starts, while the model is still writing](images/word-by-word.svg)

*the reader starts, while the model is still writing*

You are building a travel desk for a website. A customer asks what Rome is famous for. The answer takes two or three seconds. That is not long, but in front of an empty page, it feels like forever. People begin to click around, or they leave. But a model writes its answer piece by piece anyway. So why wait for the end? With streaming, your program gets each piece at once. Rome, is, famous, for. The first one is there almost immediately, and the reader can start. The whole answer is not ready any sooner. It only feels that way, and that is what matters here.

```text
the pieces: R|ome| is| famous| for| its| ancient| ruins| ...
26 pieces, and the first one can be shown at once
complete: Rome is famous for its ancient ruins, iconic landmarks like the Colosseum and Vatican City, and its rich history.
```

## Call me when there is something

![three agreements, and the last one is easily forgotten](images/call-me-when-there-is-something.svg)

*three agreements, and the last one is easily forgotten*

In Java, this works with a small agreement. You do not wait for a result. You hand over a method, and say: call it whenever a piece arrives. Call this other one when everything is finished. And a third one if something breaks. The third is the one that many people forget. A line can be cut in the middle of a sentence. Then the customer has only half an answer, and your program has to say what happened. When all is well, the complete text goes into the memory. And with that, we come to the harder part.

```text
the pieces: R|ome| is| famous| for| its| ancient| ruins| ...
26 pieces, and the first one can be shown at once
complete: Rome is famous for its ancient ruins, iconic landmarks like the Colosseum and Vatican City, and its rich history.
```

## Everything is sent along

![it grows with every question](images/everything-is-sent-along.svg)

*it grows with every question*

Ida writes to us. She is afraid of flying, and would like to go to Rome. Then she asks for the train, for the food, the best month, and a park. At the end, she tests us. What is my name, and what am I afraid of? If we send the whole conversation each time, the answer is right. Your name is Ida, and you are afraid of flying. But look at what has to be read. Fifty-three pieces for the first question, and two hundred and twenty-four for the last. And that was only a short chat. After an hour, it is slow and expensive, and at some point it no longer fits.

```text
pieces read: 53, 89, 122, 157, 181, 224
at the end: Your name is Ida, and you are afraid of flying.
```

## Forgetting is cheap

![it keeps what is new, not what is important](images/forgetting-is-cheap.svg)

*it keeps what is new, not what is important*

So we cut. Only the last question and its answer stay, and everything older goes in the bin. Now about seventy pieces are read, no matter how long the conversation is. Wonderful! Then Ida asks for her name. And the desk says: I do not have access to your personal information. She told us, in her very first sentence. But that sentence was the first to go. This is the trouble with such a window. It keeps what is new, and not what is important. And people like to say the important things at the beginning.

```text
pieces read: 53, 89, 75, 73, 65, 72
at the end: I don't have access to your personal information.
```

## A note, as at a good hotel

![short, and still she is remembered](images/a-note-as-at-a-good-hotel.svg)

*short, and still she is remembered*

What does a good hotel do? It does not write down every conversation. It keeps a card. Guest Ida, does not like flying, wants to go to Rome. We do the same. Before an old message is thrown away, the model makes one short sentence out of it. This note stands with the rules, before each question. And now, at the end, the answer is: you are Ida, and you are afraid of flying. Only one hundred and seven pieces were read for it, less than half. The conversation can go on for hours now, and it hardly becomes longer.

```text
pieces read: 53, 89, 101, 110, 94, 107
at the end: You are Ida, and you are afraid of flying.
the note: Ida is afraid of flying, wants to go to Rome, and asks how long the train takes from Vienna.
```

## What belongs on the card?

![a note is for talking, not for the truth](images/what-belongs-on-the-card.svg)

*a note is for talking, not for the truth*

It did not work at once, by the way. At first, we also let the model note down its own answers. Then the card was suddenly full of pasta with basil and fresh fish, and soon it was muddled. Now it only gets what the customer has said, and that is much better. But a note is written by a model, and it can leave something out. So for anything that really matters, an allergy or a booking number, do not rely on it. Such things belong in a proper field of your database. The note is for the conversation, and not for the truth.

```text
pieces read: 53, 89, 101, 110, 94, 107
at the end: You are Ida, and you are afraid of flying.
the note: Ida is afraid of flying, wants to go to Rome, and asks how long the train takes from Vienna.
```

## What to remember

![what the model gets to read each time](images/what-to-remember.svg)

*what the model gets to read each time*

To sum up. With streaming, the reader starts while the model is still writing. It is not faster, but it feels faster. Handle the end, and handle the break in the middle. For the memory, you have three choices. Send everything along, which is right and becomes expensive. Keep only the last messages, which is cheap and forgetful. Or keep the last messages and a short note about everything before. Put into it what the customer said, and not what you said. And store the really important things where they are safe.

```text
pieces read: 53, 89, 122, 157, 181, 224
at the end: Your name is Ida, and you are afraid of flying.
```

## Everything the demo prints

```text
Word by word
  the pieces: R|ome| is| famous| for| its| ancient| ruins| ...
  26 pieces, and the first one can be shown at once
  complete: Rome is famous for its ancient ruins, iconic landmarks like the Colosseum and Vatican City, and its rich history.

Everything is sent along
  pieces read: 53, 89, 122, 157, 181, 224
  at the end: Your name is Ida, and you are afraid of flying.

Only the last two
  pieces read: 53, 89, 75, 73, 65, 72
  at the end: I don't have access to your personal information.

The last two, and a note
  pieces read: 53, 89, 101, 110, 94, 107
  at the end: You are Ida, and you are afraid of flying.
  the note: Ida is afraid of flying, wants to go to Rome, and asks how long the train takes from Vienna.
```

[Back to the project](../README.md)
