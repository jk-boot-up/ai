# Object Detection: the story

**Not only whether there is a car, but where, how large, and how many. In one single look.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## What, where, and how many?

![cars, bins and trees](images/what-where-and-how-many.svg)

*cars, bins and trees*

A camera hangs above a street, and counts the cars. Until now, our networks could only say: there is a car in the photo. That is not enough here. There can be one car or three, large or small, on the left or on the right. For each of them, we want a frame: where is the middle, how wide is it, and how high? Bins and trees also stand at the roadside, and they must not be counted. For a child, this is easy. How do you ask a network such a question?

```text
1,200 photos with 1,883 cars; every photo is cut into 6 x 6 cells
only 4.4% of the cells hold the middle of a car
```

## Five questions for each square

![in which square is the middle of a car?](images/five-questions-for-each-square.svg)

*in which square is the middle of a car?*

The idea: we lay a grid over the photo, with six times six squares. Each square gets the same five questions. Is the middle of a car inside you? If so, where exactly, further left or right, higher or lower? And how wide and how high is the car? That makes five numbers for each square. The network looks at the photo once, and answers all of them at the same time. It does not have to search from place to place. That is why it is fast enough for a video, thirty pictures in every second.

```text
1,200 photos with 1,883 cars; every photo is cut into 6 x 6 cells
only 4.4% of the cells hold the middle of a car
```

## How well does it fit?

![the shared area, divided by both together](images/how-well-does-it-fit.svg)

*the shared area, divided by both together*

When is a frame right? It will never fit exactly to the point. So we measure how well two frames fit. We take the area that both of them share, and divide it by the area that they cover together. The same frame gives one. If it is moved by a fifth, it is zero point six seven. If it is moved by half, only zero point three three. If they do not touch, it is zero. Usually, people say: from one half on, the car counts as found. This measure is strict, and you will meet it again and again.

```text
the same box      1.00
moved by a fifth  0.67
moved by half     0.33
somewhere else    0.00
```

## Careful, nearly everything is empty

![rare things must count more](images/careful-nearly-everything-is-empty.svg)

*rare things must count more*

There is a trap in the training. Only four of a hundred squares contain the middle of a car. All the others are empty. A lazy network would simply always say: no car here. Then it would be right in ninety-six percent of all squares, and completely useless. So squares with a car count three times as much. And an empty square is not asked how large its car is, because there is no sensible answer. After twelve rounds, the mistake is almost gone.

```text
39,893 weights; mistake 0.48 -> 0.006
```

## Two frames, one car

![of several frames, only the surest stays](images/two-frames-one-car.svg)

*of several frames, only the surest stays*

Now it finds cars. But sometimes two squares next to each other report the same car, because its middle lies right on the line. In two hundred streets, there are three hundred and seventeen frames, but only three hundred and eight cars. So we tidy up. We take the frame of which the network is most sure. Everything that overlaps with it strongly must be the same car, and is thrown away. Then we take the next one. After that, there are three hundred and three left. It is not perfect, but very close.

```text
317 boxes in 200 streets; after keeping only the best on each car 303; true cars 308
```

## How sure must it be?

![the stricter, the more are missed](images/how-sure-must-it-be.svg)

*the stricter, the more are missed*

The network says for each frame how sure it is. From what point do we believe it? If we only take what is ninety-five percent sure, everything reported is really a car. But one in six cars is missed. If we already believe it at ten percent, it finds practically all of them. In our simple streets, there are hardly any false alarms even then, but in the real world there would be. So it depends on the task. An emergency brake should rather brake once too often. A camera that sends out fines should be very sure.

```text
at least 10% sure: 100% of the reports are cars, 100% of the cars were found
at least 50% sure: 100% of the reports are cars, 98% of the cars were found
at least 95% sure: 100% of the reports are cars, 84% of the cars were found
```

## What to remember

![one look for the whole street](images/what-to-remember.svg)

*one look for the whole street*

To sum up. To find things in a photo, lay a grid over it, and ask each square: is a middle inside you, where exactly, and how large is the thing? The network answers everything in one look. How well a frame fits is told by the shared area divided by both together. If several frames lie on one thing, only the surest one stays. And how sure it has to be depends on what is worse for you: a false alarm, or a car that was missed.

```text
1,200 photos with 1,883 cars; every photo is cut into 6 x 6 cells
only 4.4% of the cells hold the middle of a car
```

## Everything the demo prints

```text
A camera above the street
  1,200 photos with 1,883 cars; every photo is cut into 6 x 6 cells
  only 4.4% of the cells hold the middle of a car

How well do two boxes fit
  the same box      1.00
  moved by a fifth  0.67
  moved by half     0.33
  somewhere else    0.00

It learns
  39,893 weights; mistake 0.48 -> 0.006

A new street
  there are 3 cars
  found: middle (11, 20), 16 wide, 9 high, 100% sure, fits 0.74
  found: middle (15, 38), 14 wide, 9 high, 100% sure, fits 0.84
  found: middle (37, 32), 18 wide, 11 high, 97% sure, fits 0.86

Several boxes for one car
  317 boxes in 200 streets; after keeping only the best on each car 303; true cars 308

How sure must it be
  at least 10% sure: 100% of the reports are cars, 100% of the cars were found
  at least 50% sure: 100% of the reports are cars, 98% of the cars were found
  at least 95% sure: 100% of the reports are cars, 84% of the cars were found
```

[Back to the project](../README.md)
