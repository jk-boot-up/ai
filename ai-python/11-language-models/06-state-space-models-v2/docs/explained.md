# State-Space Models with PyTorch: the story

**Whoever writes everything down soon has a full note. Whoever chooses can read for ever.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A diary full of small talk

![only what follows the bell counts](images/a-diary-full-of-small-talk.svg)

*only what follows the bell counts*

You are reading a very long diary. What there was for lunch, what the weather was like, whom somebody met on the stairs. And every now and then, there is something really important. In our diary, a bell rings before each important word. That happens three times. At the end, you have to say what these three words were. The mean thing is that the same words also occur in the small talk, without a bell. So you cannot simply remember certain words. You have to notice when it matters. How would you do it, with only one small note?

```text
12 15 5 0 3 11 BELL 5 9 3 5 2 4 7 6 8 BELL 6 10 1 BELL 7 7 14
what follows the bell is important: [5, 6, 7]
```

## Note everything, or choose

![hardly any difference, it seems](images/note-everything-or-choose.svg)

*hardly any difference, it seems*

We train two readers. The first one has a fixed rule: with every word, a certain share of the old fades, and the new comes in. It is always the same, whether it is small talk or a treasure. The second one may choose. For each word, it decides for itself: do I keep my note as it is, or do I open the door and let the new in? After the training, the first one is right in ninety-eight percent, and the second one in one hundred. That is hardly a difference. So is all this choosing not worth it at all?

```text
notes everything  98% right
chooses           100% right
```

## And now a longer diary

![with small talk, the door stays shut](images/and-now-a-longer-diary.svg)

*with small talk, the door stays shut*

Then we give both a longer diary. They have practised with twenty-four words. With forty-eight, the first one falls to eighty-three percent. With ninety-six, to fifty. And with four hundred words, it is down to fifteen, and that is almost pure guessing. All the small talk has washed away what was important. And the second one? One hundred percent, with forty-eight, with ninety-six, and also with four hundred! With small talk, it simply keeps its door shut. So nothing can blur, no matter how long somebody goes on chatting.

```text
 24 words: chooses 100%, notes everything 98%
 48 words: chooses 100%, notes everything 83%
 96 words: chooses 100%, notes everything 50%
400 words: chooses 100%, notes everything 15%
```

## The size of the note

![the note never grows](images/the-size-of-the-note.svg)

*the note never grows*

How much does the reader carry around? After twenty-four words, it is two hundred and fifty-six numbers. After four hundred words, it is still two hundred and fifty-six. A transformer of the same size has to keep something for every single word. After four hundred words, that would be over a hundred thousand numbers. And with a whole book, it would be millions. That is why such readers are interesting for small devices, and for everything that never ends, such as sound, or the values of a sensor. They never have to stop and tidy up.

```text
after  24 words: 256 numbers; a transformer of this size would keep 6,144
after 400 words: 256 numbers; a transformer of this size would keep 102,400
```

## Take a break

![everything it knows is on the note](images/take-a-break.svg)

*everything it knows is on the note*

And there is one more nice thing. You can stop at any time. We let the reader read seventeen words, and put the note into a drawer. Later, we take it out again, and read the rest. The answer is exactly the same as without a break. Because everything it knows about the past is on this note, and on nothing else. Only one little thing had to be put with it: the very last word, because the bell might just have rung. You could even copy the note, and go on with two different endings of the story.

```text
the first part, a break, and then the rest: the same answer True
```

## What to remember

![choose what is worth a note](images/what-to-remember.svg)

*choose what is worth a note*

To sum up. A small note is quick, and never grows. But what is on it has to be chosen well. If everything is noted, small talk slowly washes away what is important. If each word decides for itself whether it gets in, the memory lasts almost for ever. For exact details from far back, looking back is still better, though. That is why many new models mix both kinds of floors. So far, all our models can only go on with a text. How do they learn to answer when somebody asks them something?

```text
 24 words: chooses 100%, notes everything 98%
 48 words: chooses 100%, notes everything 83%
 96 words: chooses 100%, notes everything 50%
400 words: chooses 100%, notes everything 15%
```

## Everything the demo prints

```text
A diary full of small talk
  12 15 5 0 3 11 BELL 5 9 3 5 2 4 7 6 8 BELL 6 10 1 BELL 7 7 14
  what follows the bell is important: [5, 6, 7]

Note everything, or choose
  notes everything  98% right
  chooses           100% right

Longer than in training
   24 words: chooses 100%, notes everything 98%
   48 words: chooses 100%, notes everything 83%
   96 words: chooses 100%, notes everything 50%
  400 words: chooses 100%, notes everything 15%

The size of the note
  after  24 words: 256 numbers; a transformer of this size would keep 6,144
  after 400 words: 256 numbers; a transformer of this size would keep 102,400

Read in two parts
  the first part, a break, and then the rest: the same answer True
```

[Back to the project](../README.md)
