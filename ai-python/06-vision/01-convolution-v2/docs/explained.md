# Convolution with PyTorch: the story

**Sixteen windows slide over a colour photo at the same time. And one secret window is found out.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Sixteen windows at once

![small windows, used everywhere](images/sixteen-windows-at-once.svg)

*small windows, used everywhere*

One window asks one question. But a photo raises many questions! So we let sixteen windows slide at the same time. Each of them looks at all three colours, red, green and blue, and gives its own answers. A photo with three layers becomes a stack with sixteen. For all of that, four hundred and forty-eight weights are enough. If we joined every point with every other point, as in an ordinary network, we would need almost fourteen billion. No computer at home could hold them. The small window makes seeing possible in the first place.

```text
in: [1, 3, 106, 160], out: [1, 16, 106, 160]; 448 weights
a layer that joins every point with every point would need 13,807,068,160
```

## How large is the result?

![work out the size before you build](images/how-large-is-the-result.svg)

*work out the size before you build*

If you build such networks, you will ask one question all the time. How large is what comes out? A window that is three points wide cannot stand on the very edge, so one hundred and sixty columns become one hundred and fifty-eight. If you put a border of zeros around the photo, it stays the same. If the window takes steps of two, only half of it is left. There are also windows with gaps, which see further with the same number of weights. If a program complains, it is nearly always because of these sizes.

```text
plain               160 columns become 158 (the library says 158)
a border of one     160 columns become 160 (the library says 160)
steps of two        160 columns become 80 (the library says 80)
a window with gaps  160 columns become 156 (the library says 156)
```

## A secret window

![learned from the photo before and after](images/a-secret-window.svg)

*learned from the photo before and after*

Now comes the most important step. Somebody has changed a photo with a secret window. We have the photo before and after, but we do not know the weights. Can we find them out? We begin with random weights, slide, compare with the finished photo, and take a small step against the mistake. You know this from all the other networks. After three hundred steps, the window is there: minus one, zero, one, and in the middle row minus two, zero, two. That was the one that finds edges! Nobody has told the network that.

```text
 -1.1   0.1   1.0
 -1.8  -0.1   1.9
 -1.1   0.0   1.1
mistake that is left: 0.00009
```

## How far does it see?

![from edges to eyes to faces](images/how-far-does-it-see.svg)

*from edges to eyes to faces*

One small window only sees three points. How could it ever recognise a face? The trick is to put several in a row. The next one looks at the answers of the first, and so it sees five points of the photo. With four, there are nine. It gets much faster if you make the picture smaller in between. Then four windows already see forty-six points. So the first layers see edges, the next ones corners and circles, and later ones an eye, and at the end a whole face. Each builds on what those before have found.

```text
1 small windows in a row: 3 points wide; with shrinking in between: 4
2 small windows in a row: 5 points wide; with shrinking in between: 10
4 small windows in a row: 9 points wide; with shrinking in between: 46
```

## The same with fewer weights

![look first, then mix](images/the-same-with-fewer-weights.svg)

*look first, then mix*

On a phone, every weight counts. So people split the work in two. First, each window looks at only one layer. After that, a tiny window of one single point mixes the layers with each other. In the large step, there would have been eighteen thousand weights. In two steps, there are two and a half thousand, about an eighth. The results are nearly as good. That is why your phone can recognise faces without sending the photo anywhere. A small idea, and suddenly it fits into your pocket.

```text
one large step: 18,496 weights; first each layer alone, then mix them: 2,432
```

## What to remember

![windows that are learned, one after another](images/what-to-remember.svg)

*windows that are learned, one after another*

To sum up. In a real network, many windows slide at the same time, and each makes its own layer of answers. The number of weights does not depend on the size of the photo. The weights are not set by a human being, but learned from examples, and often windows for edges come out by themselves. If you put several in a row and make the picture smaller in between, they see further and further. And if you split the work, you save most of the weights. Now we have everything that we need to learn to see.

```text
 -1.1   0.1   1.0
 -1.8  -0.1   1.9
 -1.1   0.0   1.1
mistake that is left: 0.00009
```

## Everything the demo prints

```text
Sixteen windows at once
  in: [1, 3, 106, 160], out: [1, 16, 106, 160]; 448 weights
  a layer that joins every point with every point would need 13,807,068,160

How large is the result
  plain               160 columns become 158 (the library says 158)
  a border of one     160 columns become 160 (the library says 160)
  steps of two        160 columns become 80 (the library says 80)
  a window with gaps  160 columns become 156 (the library says 156)

A secret window
   -1.1   0.1   1.0
   -1.8  -0.1   1.9
   -1.1   0.0   1.1
  mistake that is left: 0.00009

How far does one answer see
  1 small windows in a row: 3 points wide; with shrinking in between: 4
  2 small windows in a row: 5 points wide; with shrinking in between: 10
  4 small windows in a row: 9 points wide; with shrinking in between: 46

The same with fewer weights
  one large step: 18,496 weights; first each layer alone, then mix them: 2,432
```

[Back to the project](../README.md)
