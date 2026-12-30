# Convolution: the story

**A small window slides over a photo and asks the same question everywhere: is there an edge here?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## What the computer sees

![a palace, as a table of numbers](images/what-the-computer-sees.svg)

*a palace, as a table of numbers*

You see a palace, with roofs, trees and a sky above. What does a computer see? Only numbers. Every point of the photo has one: zero is black, one is white, and everything in between is grey. A photo is nothing but a large table. If you make it a bit smaller, there are fifty-three rows and eighty columns, more than four thousand numbers. Nowhere does it say: here is a roof. So how do you find something in such a table?

```text
53 rows, 80 columns; the darkest point is 0.01, the brightest 0.99
```

## The small window

![the window on the left, a piece of a photo on the right](images/the-small-window.svg)

*the window on the left, a piece of a photo on the right*

Take a small window, three by three points large. In it are nine weights: minus on the left, zero in the middle, and plus on the right. Put it on a place of the photo. Now multiply each point by the weight that lies on it, and add everything up. If it is dark on the left and bright on the right, you get four, a loud answer. If it is equally bright everywhere, minus and plus cancel out, and the answer is zero. So this window asks a question: does it get brighter here from left to right?

```text
dark on the left, bright on the right: 4
bright everywhere: 0
```

## Slide it over the photo

![the photo, and the answers of the window](images/slide-it-over-the-photo.svg)

*the photo, and the answers of the window*

Now the window slides. First along the top row, one step at a time, then one row further down, as if you were reading a page. At every place it asks the same question, and we write down the answer. So a new picture is made out of the answers. Our photo is a wall that is dark on the left and bright on the right. The answers are: four, four, zero. Loud at the edge, and silent on the plain wall. The wonderful thing is that nine weights are enough for the whole photo, no matter how large it is.

```text
4 4 0
4 4 0
```

## Other windows, other questions

![with noise, and after the average window](images/other-windows-other-questions.svg)

*with noise, and after the average window*

If you change the weights, the window asks something else. If all nine are the same, it takes the average of the neighbours. That makes the picture softer, and noise almost halves, from zero point zero eight to zero point zero four five. The other window, turned on its side, finds lying edges. In our palace there are more of those than upright ones, because it has so many wide roofs. The photo editor on your phone works like that, too. Every time you make a picture softer or sharper, a small window slides over it.

```text
the average window: noise 0.080 becomes 0.045
upright edges 0.20, lying edges 0.28 on average
in the sky (top five rows) 0.08, in the palace below 0.42
```

## The edges of the palace

![brightness becomes shape](images/the-edges-of-the-palace.svg)

*brightness becomes shape*

Now let us take the upright and the lying window together, and combine their answers. What comes out is a drawing of all the edges. The sky is almost silent, because nothing changes there. But in the palace, the edges are five times as strong. Look at what has happened: a table of brightness has become a table of shapes. It no longer matters whether the photo was taken in the sun or in the shade. That is just what a computer needs, if it should recognise things later on.

```text
the average window: noise 0.080 becomes 0.045
upright edges 0.20, lying edges 0.28 on average
in the sky (top five rows) 0.08, in the palace below 0.42
```

## Keep only the strongest

![smaller, but the edges are still there](images/keep-only-the-strongest.svg)

*smaller, but the edges are still there*

The answers can be made smaller without losing much. We take little squares of two by two, and keep only the largest number in each of them. Fifty-one rows become twenty-five, and then twelve. The exact place gets a little blurred, but the important thing stays: here was an edge. That saves work, and it has another advantage. If the palace moves one point to the side, hardly anything changes in the small picture. And we do not want to be confused by such trifles.

```text
(51, 78) becomes (25, 39), and again (12, 19)
```

## Find a piece of the photo

![the window answers loudest where it fits](images/find-a-piece-of-the-photo.svg)

*the window answers loudest where it fits*

A window can also look for something quite particular. We cut a small piece out of the photo, and use the piece itself as the window. It slides over the whole photo, and answers loudest where everything fits. We even add noise to the photo first. Still, it finds exactly the right place: row thirty, column forty. So a window can find edges, but also a corner, an eye or a wheel. You only need the right weights. And who sets them? You can guess it already: they can be learned.

```text
cut out at row 30, column 40; found in the noisy photo at row 30, column 40
```

## What to remember

![the same question at every place](images/what-to-remember.svg)

*the same question at every place*

To sum up. A photo is a table of numbers. A small window slides over it, multiplies, adds up, and asks the same question everywhere. The answers form a new picture. Depending on the weights, the window finds edges, makes things softer, or searches for a certain pattern. With a border of zeros, the size stays the same. With larger steps, or by keeping only the strongest, it gets smaller. And because the same few weights are used everywhere, it does not matter where in the photo something is.

```text
4 4 0
4 4 0
```

## Everything the demo prints

```text
A photo is a table
  53 rows, 80 columns; the darkest point is 0.01, the brightest 0.99

One place of the window
  dark on the left, bright on the right: 4
  bright everywhere: 0

Slide over the wall
  4 4 0
  4 4 0

Different windows, different questions
  the average window: noise 0.080 becomes 0.045
  upright edges 0.20, lying edges 0.28 on average
  in the sky (top five rows) 0.08, in the palace below 0.42

Borders and steps
  photo (53, 80), after the window (51, 78)
  with a border of zeros (53, 80), in steps of two (27, 40)

Keep only the strongest
  (51, 78) becomes (25, 39), and again (12, 19)

Find a piece of the photo
  cut out at row 30, column 40; found in the noisy photo at row 30, column 40
```

[Back to the project](../README.md)
