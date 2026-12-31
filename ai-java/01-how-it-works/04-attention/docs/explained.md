# Attention in Java: the story

**The lamp does not fit into the box because it is too large. What is too large? A word finds out by looking at the others.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## What does it mean?

![one word changes, and the meaning flips](images/what-does-it-mean.svg)

*one word changes, and the meaning flips*

Listen to this sentence. The lamp does not fit into the box, because it is too large. What is too large? The lamp, of course. And now a tiny change. The lamp does not fit into the box, because it is too small. What is too small? Now it is the box! Only one word was different, and suddenly the little word it means something else. You solved that without any effort. For computers, this was an almost impossible riddle for decades. How can a word find out what it stands for?

```text
the lamp does not fit into the box because it is too large: what is too large?
the lamp does not fit into the box because it is too small: what is too small?
```

## A question and a label

![the best label gets the highest score](images/a-question-and-a-label.svg)

*the best label gets the highest score*

Imagine a party. Everybody wears a label that says what they are. You walk in with a question, and look for somebody who fits. This is how words do it. The word it asks: who is a thing, and can be too large? The lamp shows its label, and the box shows its own. Question and label are both just short lists of numbers. Multiply them place by place, and add everything up. The better they fit, the higher the score. The lamp gets fourteen points. The box gets eight, because it is also a thing. And a word like the gets nothing at all.

```text
it asks for a thing that can be too large: 2.0 2.0 0.0
label of lamp: 4.0 3.0 0.0, fits with 14
label of box:  4.0 0.0 3.0, fits with 8
label of the:  0.0 0.0 0.0, fits with 0
```

## Dividing the attention

![the same sentence, another question](images/dividing-the-attention.svg)

*the same sentence, another question*

Scores become shares, and all shares together make one hundred percent. In doing so, the highest one is rewarded very generously. So the word it looks at the lamp with ninety-seven percent, and at the box with three. All the other words get practically nothing. Now ask the other question: who is a thing, and can be too small to hold something? The picture turns around. Ninety-seven percent for the box, and three for the lamp. The riddle is solved. And nobody has written a rule for it. It was only a question that met the right label.

```text
too large: lamp 97%, box 3%, all the others together 0%
too small: lamp 3%, box 97%, all the others together 0%
```

## Taking something along

![the empty word has become a lamp](images/taking-something-along.svg)

*the empty word has become a lamp*

Looking alone is not enough. The word also wants to take something along. So everybody passes on a little of what they know, in proportion to how much they were looked at. Before, the word it was empty: zero, zero, zero. Afterwards, it carries four, two point nine, and zero point one. These are almost exactly the numbers of the lamp. The empty little word has become a lamp! When the model goes on reading, it no longer has to wonder. And in a real model, all words do this at the same time, layer after layer.

```text
before: 0.0 0.0 0.0
after:  4.0 2.9 0.1, almost the lamp
```

## No peeking

![everybody only looks back](images/no-peeking.svg)

*everybody only looks back*

One rule is still missing. A chat assistant guesses the next word. If it could already look at that word while practising, it would be like a pupil with the answers under the table. So we forbid looking ahead. The first word only sees itself. The second sees two words, each with fifty percent. The third sees three, and the fourth sees four. In Java, this is one small condition. The score of a later word becomes minus infinity, and its share becomes exactly zero.

```text
100%   0%   0%   0%
 50%  50%   0%   0%
 33%  33%  33%   0%
 25%  25%  25%  25%
```

## Why long texts are expensive

![ten times the text, a hundred times the work](images/why-long-texts-are-expensive.svg)

*ten times the text, a hundred times the work*

And what does all this cost? Every word looks at every word. With ten words, that makes a hundred looks. With a hundred words, it is already ten thousand. And with a thousand words, one million. Ten times as much text means a hundred times as much work. Now you know why models have a limit for the length of a conversation. And you know why it is wise to send only the pages that really matter, and not the whole folder. You will use this again and again in this course.

```text
  10 words:       100 looks
 100 words:    10,000 looks
1000 words: 1,000,000 looks
```

## What to remember

![ask, compare, take along](images/what-to-remember.svg)

*ask, compare, take along*

To sum up. Each word asks a question, and each word shows a label. What fits well gets a large share of the attention, and passes on what it knows. That is how a small word like it finds out what it stands for. While practising, nobody may look ahead. And because everybody looks at everybody, long texts quickly become expensive. This was the last piece of the inside view. From now on, we no longer build models. We call finished ones from Java, and make something useful with them.

```text
too large: lamp 97%, box 3%, all the others together 0%
too small: lamp 3%, box 97%, all the others together 0%
```

## Everything the demo prints

```text
The riddle
  the lamp does not fit into the box because it is too large: what is too large?
  the lamp does not fit into the box because it is too small: what is too small?

Question and label
  it asks for a thing that can be too large: 2.0 2.0 0.0
  label of lamp: 4.0 3.0 0.0, fits with 14
  label of box:  4.0 0.0 3.0, fits with 8
  label of the:  0.0 0.0 0.0, fits with 0

Where it looks
  too large: lamp 97%, box 3%, all the others together 0%
  too small: lamp 3%, box 97%, all the others together 0%

What it knows afterwards
  before: 0.0 0.0 0.0
  after:  4.0 2.9 0.1, almost the lamp

No looking ahead
  100%   0%   0%   0%
   50%  50%   0%   0%
   33%  33%  33%   0%
   25%  25%  25%  25%

The price
    10 words:       100 looks
   100 words:    10,000 looks
  1000 words: 1,000,000 looks
```

[Back to the project](../README.md)
