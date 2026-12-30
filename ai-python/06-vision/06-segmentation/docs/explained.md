# Segmentation: the story

**Is this point road or not? For every single point. Look from far away, and then draw exactly.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Where can I drive?

![a photo, and next to it what is road](images/where-can-i-drive.svg)

*a photo, and next to it what is road*

A car drives by itself. Its camera sees a road that winds into the distance, meadows on both sides, the sky above, and sometimes a lamp post. The car must know for each point: is this road, or not? A frame does not help here, for a road is long, bent and narrow at the far end. We need a picture that says yes or no at every point. For each photo, a human being has painted such a picture by hand. That is tiring, but the network can learn from it.

```text
400 photos of 32 x 32 points; 25% of all points are road
saying never road: 75% of the points right, but the fit is 0.00
```

## Brightness is not enough

![a grey point can be sky as well](images/brightness-is-not-enough.svg)

*a grey point can be sky as well*

Our first painter decides about each point only by its brightness. The road is grey, so everything grey is road. But the sky is just as grey! And the white lines on the road are not grey. So he paints half of the sky as road, or leaves out the road. He gets seventy-four percent of the points right. That sounds acceptable, until you notice something: if you always say no, you get seventy-five. Whether something is road depends on what is around it.

```text
only the brightness  points 74.3%, fit 0.19, at the edge of the road 61%
without bridges      points 97.2%, fit 0.90, at the edge of the road 79%
with bridges         points 99.3%, fit 0.97, at the edge of the road 95%
```

## Look from far away

![down to understand, up to draw](images/look-from-far-away.svg)

*down to understand, up to draw*

So the network must see the whole. How do you do that? You step back. The photo gets smaller and smaller: thirty-two points, sixteen, eight, and in the end only four. In such a tiny picture, a single window sees everything at once: sky above, meadow on the left and right, a road in the middle. Now it knows what is where, but only very roughly. Then it goes back up, and the picture gets larger again, until it is as large as the photo. If you draw this way, it looks like a large letter U.

```text
down 32 -> 16 -> 8 -> 4, and up again 4 -> 8 -> 16 -> 32; 53,217 weights
```

## The bridges

![from below: what, from the side: where](images/the-bridges.svg)

*from below: what, from the side: where*

But on the way down, the details got lost. The network knows that there is a road in the middle, but not exactly where its edge is. So we build bridges. On each level, the sharp picture from the way down is taken over to the way up. Now the painter has both: from below, he knows what it is, and from the side, where it is exactly. It is like painting a wall. First you decide from far away what goes where, and then you step up close with a fine brush.

```text
only the brightness  points 74.3%, fit 0.19, at the edge of the road 61%
without bridges      points 97.2%, fit 0.90, at the edge of the road 79%
with bridges         points 99.3%, fit 0.97, at the edge of the road 95%
```

## How well does it fit?

![at the edge, the difference is large](images/how-well-does-it-fit.svg)

*at the edge, the difference is large*

We compare. Without the bridges, ninety-seven percent of the points are right, and with them ninety-nine. Is that all? No, look at the edge of the road. There, it is seventy-nine percent without bridges, and ninety-five with them. And that is just where it matters, because at the edge is the ditch! We also measure the fit, as with the frames: the shared area divided by both together. Whoever never says road gets zero there. With bridges, it is zero point nine seven.

```text
only the brightness  points 74.3%, fit 0.19, at the edge of the road 61%
without bridges      points 97.2%, fit 0.90, at the edge of the road 79%
with bridges         points 99.3%, fit 0.97, at the edge of the road 95%
```

## Not only for roads

![the same shape for very different tasks](images/not-only-for-roads.svg)

*the same shape for very different tasks*

This network was not invented for cars at all, but for medicine. It was supposed to find cells under a microscope, with only thirty labelled pictures. Today it shows doctors exactly where a tumour ends. It counts trees on photos from space. It cuts you out of the background in a video call. And later in this course, you will meet it again in a surprising place: the programs that paint pictures out of a sentence have such a U inside them. First look from far away, and then draw exactly.

```text
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . ########. . . . . . . . . . . .    . . . . . . . . . . . . . . . . ########. . . . . . . . . . . .
. . . . . . . . . . . . . . . ############. . . . . . . . . . .    . . . . . . . . . . . . . . ##############. . . . . . . . . . .
. . . . . . . . . . . . . ##################. . . . . . . . . .    . . . . . . . . . . . . . ##################. . . . . . . . . .
. . . . . . . . . . . ##. ####################. . . . . . . . .    . . . . . . . . . . . ##. ####################. . . . . . . . .
. . . . . . . . . ######. ######################. . . . . . . .    . . . . . . . . . ######. ######################. . . . . . . .
. . . . . . . . ##################################. . . . . . .    . . . . . . . ####################################. . . . . . .
. . . . . . ########################################. . . . . .    . . . . . ##########################################. . . . . .
. . . . ############################################. . . . . .    . . . . ############################################. . . . . .
. . ##################################################. . . . .    . ######################################################. . . .
```

## What to remember

![look from far away, then draw exactly](images/what-to-remember.svg)

*look from far away, then draw exactly*

To sum up. In segmentation, every point of a photo gets an answer. For that, the network must know both what is there and exactly where. On the way down, the picture gets smaller, and it understands the whole. On the way up, it draws, and the bridges bring back the fine details. Do not only count the points that are right, but measure how well the areas fit, and look at the edge. Now our networks can see. Next, they are going to learn to read.

```text
down 32 -> 16 -> 8 -> 4, and up again 4 -> 8 -> 16 -> 32; 53,217 weights
```

## Everything the demo prints

```text
Through the windscreen
  400 photos of 32 x 32 points; 25% of all points are road
  saying never road: 75% of the points right, but the fit is 0.00

Three painters
  only the brightness  points 74.3%, fit 0.19, at the edge of the road 61%
  without bridges      points 97.2%, fit 0.90, at the edge of the road 79%
  with bridges         points 99.3%, fit 0.97, at the edge of the road 95%

A new photo
  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
  . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
  . . . . . . . . . . . . . . . . ########. . . . . . . . . . . .    . . . . . . . . . . . . . . . . ########. . . . . . . . . . . .
  . . . . . . . . . . . . . . . ############. . . . . . . . . . .    . . . . . . . . . . . . . . ##############. . . . . . . . . . .
  . . . . . . . . . . . . . ##################. . . . . . . . . .    . . . . . . . . . . . . . ##################. . . . . . . . . .
  . . . . . . . . . . . ##. ####################. . . . . . . . .    . . . . . . . . . . . ##. ####################. . . . . . . . .
  . . . . . . . . . ######. ######################. . . . . . . .    . . . . . . . . . ######. ######################. . . . . . . .
  . . . . . . . . ##################################. . . . . . .    . . . . . . . ####################################. . . . . . .
  . . . . . . ########################################. . . . . .    . . . . . ##########################################. . . . . .
  . . . . ############################################. . . . . .    . . . . ############################################. . . . . .
  . . ##################################################. . . . .    . ######################################################. . . .

The way through
  down 32 -> 16 -> 8 -> 4, and up again 4 -> 8 -> 16 -> 32; 53,217 weights
```

[Back to the project](../README.md)
