# Attention: the story

**A question looks at all the labels, and takes most from where it fits best. This idea changed everything.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The librarian

![question, label, content](images/the-librarian.svg)

*question, label, content*

You come into a library, and say: I am looking for something about food. The librarian does not know all the books by heart. She does not need to. On each shelf, there is a label: cooking, baking, travel, maps, poems. She compares your question with every label, and goes where it fits best. There are three things here, so remember them well. The question, which you have brought. The label, which says what is on the shelf. And the content, which is what you get in the end.

```text
cooking  label [1.0, 0.0, 0.2], 24 books
baking   label [0.9, 0.1, 0.1], 18 books
travel   label [0.0, 1.0, 0.3], 40 books
maps     label [0.1, 0.9, 0.0], 12 books
poems    label [0.1, 0.1, 1.0], 9 books
```

## Points for every shelf

![sharing out one hundred percent of attention](images/points-for-every-shelf.svg)

*sharing out one hundred percent of attention*

In the computer, the question and the labels are lists of numbers. The librarian multiplies them place by place, and adds up. That gives points, and the better they fit, the more points there are. For food, cooking gets one point zero, baking zero point nine, and travel nothing. Then she turns the points into shares, which together make one hundred percent. Cooking gets sixty-one percent, and baking thirty-seven. The others get almost nothing. So she does not choose a single shelf. She shares out her attention.

```text
something about food
  points cooking 1.00, baking 0.90, travel 0.00, maps 0.10, poems 0.10
  shares cooking 61%, baking 37%, travel 0%, maps 1%, poems 1%
  a mix of the contents: 21.7 books
travel, and a little poetry
  points cooking 0.10, baking 0.13, travel 0.95, maps 0.72, poems 0.58
  shares cooking 1%, baking 1%, travel 66%, maps 21%, poems 10%
  a mix of the contents: 30.5 books
```

## A mix of the contents

![a mix can be learned, a hard choice cannot](images/a-mix-of-the-contents.svg)

*a mix can be learned, a hard choice cannot*

What do you get now? A mix. Sixty-one percent of what is in cooking, thirty-seven percent of baking, and a pinch of the rest. That sounds odd, for you cannot mix books. But numbers can be mixed easily. And it has a great advantage. If she decided for one single shelf, a tiny change in the question would change nothing at all, or everything at once. With a mix, everything changes smoothly. And whatever changes smoothly has a slope, so it can be learned! That is why a mix is better than a hard choice.

```text
something about food
  points cooking 1.00, baking 0.90, travel 0.00, maps 0.10, poems 0.10
  shares cooking 61%, baking 37%, travel 0%, maps 1%, poems 1%
  a mix of the contents: 21.7 books
travel, and a little poetry
  points cooking 0.10, baking 0.13, travel 0.95, maps 0.72, poems 0.58
  shares cooking 1%, baking 1%, travel 66%, maps 21%, poems 10%
  a mix of the contents: 30.5 books
```

## How sharply does it look?

![neither blurred nor too sharp](images/how-sharply-does-it-look.svg)

*neither blurred nor too sharp*

You can set how sharply she looks. With zero, all labels are the same to her, and each shelf gets twenty percent. With a little sharpness, the right ones are ahead. With a lot, only one single shelf is left. Too blurred is useless, and too sharp makes learning difficult, for then the others are never tried again. If the lists of numbers are long, the points get large by themselves, and she looks too sharply. That is why they are divided by a fixed number, which depends on the length.

```text
sharpness   0: 20%, 20%, 20%, 20%, 20%
sharpness   1: 32%, 29%, 12%, 13%, 13%
sharpness   5: 61%, 37%, 0%, 1%, 1%
sharpness 100: 100%, 0%, 0%, 0%, 0%
```

## Learn where to look

![where does it look?](images/learn-where-to-look.svg)

*where does it look?*

But who writes the questions and the labels? Nobody, they are learned. We take a small game. Six cards lie in a row, and somebody asks: what is on the card in place number four? The network does not know that the place matters. At first, it gets twenty-one percent right, so it is guessing. After learning, one hundred! And we can watch where it looks. If you ask for place four, it looks there with sixty-nine percent, and spreads the rest. It has learned to look at the right place.

```text
six cards in a row, which one was on place k? before learning 21% right
after learning 100% right
asked for place 1: looks  75%   5%   3%   6%   4%   7%
asked for place 4: looks   6%   8%   5%  69%   6%   6%
asked for place 6: looks   6%   3%   7%   4%   2%  77%
```

## Why this changed everything

![always just one look away](images/why-this-changed-everything.svg)

*always just one look away*

Why is this so great? Think of the memory that forgets, and of the diary with its doors. They had to carry everything along, step by step, through the whole text. Attention carries nothing. It just looks. Whether something is two or two thousand words back does not matter, for it is always exactly one look away. And because nobody has to wait for anybody, a graphics chip can do all the looks at the same time. Two years after this idea came the network that all of today's language models are built on.

```text
six cards in a row, which one was on place k? before learning 21% right
after learning 100% right
asked for place 1: looks  75%   5%   3%   6%   4%   7%
asked for place 4: looks   6%   8%   5%  69%   6%   6%
asked for place 6: looks   6%   3%   7%   4%   2%  77%
```

## What to remember

![compare, share out, mix](images/what-to-remember.svg)

*compare, share out, mix*

To sum up. Attention has three parts: a question, labels, and contents. The question is compared with each label, and that gives points. The points become shares that add up to one hundred percent. In the end, there is a mix of the contents, mostly from where it fits best. Questions and labels are not given, but learned. In place of remembering everything, the network looks back at what it needs right now. Keep this picture of the librarian in mind. You will need it for everything that comes next.

```text
something about food
  points cooking 1.00, baking 0.90, travel 0.00, maps 0.10, poems 0.10
  shares cooking 61%, baking 37%, travel 0%, maps 1%, poems 1%
  a mix of the contents: 21.7 books
travel, and a little poetry
  points cooking 0.10, baking 0.13, travel 0.95, maps 0.72, poems 0.58
  shares cooking 1%, baking 1%, travel 66%, maps 21%, poems 10%
  a mix of the contents: 30.5 books
```

## Everything the demo prints

```text
A library with five shelves
  cooking  label [1.0, 0.0, 0.2], 24 books
  baking   label [0.9, 0.1, 0.1], 18 books
  travel   label [0.0, 1.0, 0.3], 40 books
  maps     label [0.1, 0.9, 0.0], 12 books
  poems    label [0.1, 0.1, 1.0], 9 books

A question for the shelves
  something about food
    points cooking 1.00, baking 0.90, travel 0.00, maps 0.10, poems 0.10
    shares cooking 61%, baking 37%, travel 0%, maps 1%, poems 1%
    a mix of the contents: 21.7 books
  travel, and a little poetry
    points cooking 0.10, baking 0.13, travel 0.95, maps 0.72, poems 0.58
    shares cooking 1%, baking 1%, travel 66%, maps 21%, poems 10%
    a mix of the contents: 30.5 books

How sharply does it look
  sharpness   0: 20%, 20%, 20%, 20%, 20%
  sharpness   1: 32%, 29%, 12%, 13%, 13%
  sharpness   5: 61%, 37%, 0%, 1%, 1%
  sharpness 100: 100%, 0%, 0%, 0%, 0%

Learn where to look
  six cards in a row, which one was on place k? before learning 21% right
  after learning 100% right
  asked for place 1: looks  75%   5%   3%   6%   4%   7%
  asked for place 4: looks   6%   8%   5%  69%   6%   6%
  asked for place 6: looks   6%   3%   7%   4%   2%  77%
```

[Back to the project](../README.md)
