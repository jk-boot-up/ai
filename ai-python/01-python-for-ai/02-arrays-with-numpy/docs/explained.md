# Arrays with NumPy: the story

**A photo is a grid of numbers. Change them all at once, cut a piece out, ask every dot a question.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## What does a computer see?

![40 is dark, 200 is bright](images/what-does-a-computer-see.svg)

*40 is dark, 200 is bright*

You look at a photo of a house at night, and you see a dark wall and a bright window. What does a computer see? Only numbers. The photo is made of small dots, in rows and columns. Each dot has one number for its brightness. Zero is black, and two hundred and fifty-five is white. Our photo is tiny: four rows with six dots each. The wall has the number forty in every dot, which is quite dark. The window has two hundred, which is bright. Such a grid of numbers is called an array.

```text
 40  40  40  40  40  40
 40  40 200 200 200  40
 40  40 200 200 200  40
 40  40  40  40  40  40
shape: 4 rows and 6 columns, so 24 numbers
```

## Brighter, all at once

![one number is added to all dots](images/brighter-all-at-once.svg)

*one number is added to all dots*

The photo is too dark, so we want to add sixty to every dot. We could take one dot after another. But the library for arrays, called NumPy, lets us say it in one short sentence: photo plus sixty. The one number sixty is used for all twenty-four dots. The dark wall goes from forty to one hundred. The window should become two hundred and sixty. But nothing is whiter than white, and white is two hundred and fifty-five. So we stop the sum there. Without that care, small numbers run over and start again from zero, and the window would turn black.

```text
100 100 100 100 100 100
100 100 255 255 255 100
100 100 255 255 255 100
100 100 100 100 100 100
the window had 200, and 200 + 60 is 260, but white is 255: 255
```

## Cutting a piece out

![two rows and three columns](images/cutting-a-piece-out.svg)

*two rows and three columns*

Now we only want the window. We name the rows and the columns that we want to keep. Counting starts at zero, so the window lies in rows one and two, and in columns two, three and four. In the code we write where to start and where to stop, and the stop itself is left out. It is like saying: from page ten up to page twenty, without page twenty. Out comes a small array of two rows and three columns. Such a piece is called a slice. And NumPy copies nothing. The slice looks at the same numbers as the photo, so if you change one, you change both.

```text
200 200 200
200 200 200
shape: 2 rows and 3 columns
the cut shares its numbers with the photo: True
```

## Asking every dot

![one for yes, zero for no](images/asking-every-dot.svg)

*one for yes, zero for no*

We can also ask a question instead of doing a sum: which dots are brighter than one hundred? NumPy asks all twenty-four dots at once, and each one answers yes or no. Yes counts as one, and no counts as zero. So if we add up the answers, we know how many said yes. It is six, all of them in the window. Six of twenty-four is one quarter. You will meet this trick again and again. Later we will ask in the same way: how many answers of our model were right?

```text
  0   0   0   0   0   0
  0   0   1   1   1   0
  0   0   1   1   1   0
  0   0   0   0   0   0
bright dots: 6 of 24, or 25%
```

## One answer for each row

![the average of each row](images/one-answer-for-each-row.svg)

*the average of each row*

Often we want one number that stands for many, such as the average. We can take it for the whole photo, for each row, or for each column. The top row is all wall, so its average is forty. The second row has three dots of wall and three of window, so its average is one hundred and twenty. The direction in which we go is called the axis. When you are not sure about the direction, ask yourself: what do I want one answer for? For each row, or for each column?

```text
the average of each row:    [40.0, 120.0, 120.0, 40.0]
the average of each column: [40.0, 40.0, 120.0, 120.0, 120.0, 40.0]
the second row, from 0 to 1: [0.0, 0.0, 1.0, 1.0, 1.0, 0.0]
```

## Why not one after another?

![the same result, in a small part of the time](images/why-not-one-after-another.svg)

*the same result, in a small part of the time*

Does it matter whether we say it once, or go from dot to dot? For our tiny photo, no. But a real photo has millions of dots. Our demo takes one with almost half a million, does it both ways, and the results are the same. But all at once is more than ten times as fast. The amount of work is the same. The difference is that a loop in Python thinks about each number again, while NumPy hands the whole grid to a fast machine that knows only one job. Memory counts too. As a small number, each dot takes one byte. As a large number it takes eight.

```text
a photo with 480,000 dots, the same result: True
all at once is more than ten times as fast: True
one dot takes 1 byte as a small number, and 8 bytes as a large one: 480,000 or 3,840,000 bytes
```

## What to remember

![a picture, a sound or a text: all become numbers](images/what-to-remember.svg)

*a picture, a sound or a text: all become numbers*

To sum up. An array is a grid of numbers, and its shape says how many rows and columns it has. You change all numbers with one short sentence. You cut out a slice by saying where to start and where to stop. You ask every number a question, and add up the answers. And you sum up along the rows or along the columns. Pictures, sounds and words all become arrays, and a neural network is nothing but arrays. So with these few moves, you already hold the main tool of the whole field.

```text
 40  40  40  40  40  40
 40  40 200 200 200  40
 40  40 200 200 200  40
 40  40  40  40  40  40
shape: 4 rows and 6 columns, so 24 numbers
```

## Everything the demo prints

```text
A photo is a grid of numbers
   40  40  40  40  40  40
   40  40 200 200 200  40
   40  40 200 200 200  40
   40  40  40  40  40  40
  shape: 4 rows and 6 columns, so 24 numbers

Brighter, all at once
  100 100 100 100 100 100
  100 100 255 255 255 100
  100 100 255 255 255 100
  100 100 100 100 100 100
  the window had 200, and 200 + 60 is 260, but white is 255: 255

Cutting out the window
  200 200 200
  200 200 200
  shape: 2 rows and 3 columns
  the cut shares its numbers with the photo: True

A question for every dot
    0   0   0   0   0   0
    0   0   1   1   1   0
    0   0   1   1   1   0
    0   0   0   0   0   0
  bright dots: 6 of 24, or 25%

One answer for each row
  the average of each row:    [40.0, 120.0, 120.0, 40.0]
  the average of each column: [40.0, 40.0, 120.0, 120.0, 120.0, 40.0]
  the second row, from 0 to 1: [0.0, 0.0, 1.0, 1.0, 1.0, 0.0]

Why not a loop
  a photo with 480,000 dots, the same result: True
  all at once is more than ten times as fast: True
  one dot takes 1 byte as a small number, and 8 bytes as a large one: 480,000 or 3,840,000 bytes
```

[Back to the project](../README.md)
