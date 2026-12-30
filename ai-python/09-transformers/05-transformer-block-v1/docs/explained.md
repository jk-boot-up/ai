# Transformer Block: the story

**Look around, think it over, tidy up, and never throw the old away. One brick, stacked again and again.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## One brick

![the same shape goes in and comes out](images/one-brick.svg)

*the same shape goes in and comes out*

If you want to build a house, you do not need a thousand different parts. You need one good brick, many times. That is how language models are built. Today, we put this brick together. Six words go in, each with thirty-two numbers. Six words come out, again with thirty-two numbers each. From the outside, it looks as if nothing had happened. But every word now knows more than before. And because the same shape comes out as went in, you can put the next brick straight on top of it.

```text
in: 6 words with 32 numbers each; out: 6 words with 32 numbers each
```

## First look around

![a meeting, and then quiet work](images/first-look-around.svg)

*a meeting, and then quiet work*

There are two main parts in the brick. The first one you know well by now: the words look at each other. It is the only place where they can talk. After that comes the second part. Now each word thinks for itself about what it has just heard. For that, there is a small network of its own, the same one for every word. It is like a meeting. First, everybody listens to the others. Then they all go back to their desks, and work it out in peace. The thinking has twice as many weights as the looking.

```text
weights for looking 4,096, for thinking 8,352, for tidying 128
if the first word changes, 6 of 6 words change
```

## Tidy up

![the same order, but a normal volume](images/tidy-up.svg)

*the same order, but a normal volume*

After so many calculations, the numbers can get out of hand. Some words have huge ones, and others tiny ones. So we tidy up before each part. We take the numbers of one word, for example one hundred, three hundred, two hundred and four hundred. We subtract the average, and divide by how far they are apart. Then they are small numbers around zero. What was large before is still the largest. Only the volume has been turned down. It is like a good sound engineer, who makes sure that nobody is too loud or too quiet.

```text
[100, 300, 200, 400] -> [-1.34, 0.45, -0.45, 1.34]
```

## Never throw the old away

![everybody adds a note](images/never-throw-the-old-away.svg)

*everybody adds a note*

The last part is the simplest and perhaps the most important. What a part has found out does not replace the word. It is added to it. So a word goes straight through the brick on a shortcut, and only picks something up on the way. Afterwards, it is still sixty-five percent like before. Without this shortcut, only two percent are left. The word has practically been forgotten. You could compare it with a document that goes through an office. Everybody writes a note on it, but nobody tears it up.

```text
with the shortcut, the word is still 65% like before; without it 2%
```

## A tower of bricks

![the message has to arrive at the bottom](images/a-tower-of-bricks.svg)

*the message has to arrive at the bottom*

Now we put twelve of them on top of each other. With all its parts, the numbers stay in a healthy range up to the top. Then we send a message back down, as in training: do this better next time. It arrives at the bottom loud and clear. Without the shortcuts, less than a fifth of it arrives. And without tidying up, it goes the other way. The numbers grow and grow, and the message arrives more than two thousand times too loud. In both cases, the tower can hardly learn. It needs all of its parts.

```text
complete           size of the numbers: floor 1 1.1, floor 12 2.9; a message from the top arrives with 3.7
without shortcuts  size of the numbers: floor 1 0.65, floor 12 0.51; a message from the top arrives with 0.19
without tidying    size of the numbers: floor 1 1.1, floor 12 1.7e+02; a message from the top arrives with 2.6e+03
```

## What to remember

![two parts, and a shortcut around each](images/what-to-remember.svg)

*two parts, and a shortcut around each*

To sum up. The brick has two main parts. First, the words look at each other. Then each one thinks for itself. Before both of them, we tidy up, so that no number gets too large or too small. And everything is only added, so the old is never lost. What comes out has the same shape as what went in. Therefore, you can stack as many of them as you like. The largest models in the world are nothing but a tower of these bricks. In the next project, we take the parts out one by one.

```text
in: 6 words with 32 numbers each; out: 6 words with 32 numbers each
```

## Everything the demo prints

```text
One brick
  in: 6 words with 32 numbers each; out: 6 words with 32 numbers each

Look around, then think it over
  weights for looking 4,096, for thinking 8,352, for tidying 128
  if the first word changes, 6 of 6 words change

Tidy up
  [100, 300, 200, 400] -> [-1.34, 0.45, -0.45, 1.34]

Only add something
  with the shortcut, the word is still 65% like before; without it 2%

A tower of bricks
  complete           size of the numbers: floor 1 1.1, floor 12 2.9; a message from the top arrives with 3.7
  without shortcuts  size of the numbers: floor 1 0.65, floor 12 0.51; a message from the top arrives with 0.19
  without tidying    size of the numbers: floor 1 1.1, floor 12 1.7e+02; a message from the top arrives with 2.6e+03
```

[Back to the project](../README.md)
