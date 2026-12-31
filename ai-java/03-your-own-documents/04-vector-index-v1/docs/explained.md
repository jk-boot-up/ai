# Vector Index: the story

**Among a hundred thousand photos, somebody looks for similar ones. With drawers, 1,668 comparisons are enough instead of a hundred thousand, and hardly anything is missed.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A hundred thousand holidays

![the certain way, and the long way](images/a-hundred-thousand-holidays.svg)

*the certain way, and the long way*

You have a website with holiday photos, a hundred thousand of them. Each one has a place on a map of meanings. Beaches lie near beaches, and mountains near mountains. Somebody clicks on a picture, and wants to see ten similar ones. So your program compares it with all the others, a hundred thousand times. For one visitor, that still works. For a thousand visitors at the same time, or with a hundred million photos, it does not. Does somebody who is looking for a beach really have to look through all the mountains as well?

```text
100000 photos, 100000 comparisons for one question
```

## A cabinet with drawers

![the drawers find themselves](images/a-cabinet-with-drawers.svg)

*the drawers find themselves*

At home, you would never do that. You would have a cabinet with drawers. Beaches here, mountains there. We build the same in Java. But who writes the labels? With so many photos, nobody wants to. So we let the computer find them. We begin with three hundred photos, picked at regular intervals, as labels. Every photo goes into the drawer whose label is nearest. Then each label is moved to the middle of its drawer. And again, sort, and move. After a few rounds, similar things lie together. In each drawer, there are about three hundred and thirty photos.

```text
300 drawers, with 333 photos on average, the fullest with 1004
```

## Open only a few

![a lot of speed, for a tiny loss](images/open-only-a-few.svg)

*a lot of speed, for a tiny loss*

Now the visitor comes with a photo. First, we read only the labels. Three hundred comparisons, that is quick. Then we open the best drawer, and look at what is in it. Altogether, that is six hundred and eighty-one comparisons instead of a hundred thousand! And how good is the result? We compare with the certain way. Of the ten best photos, ninety-three percent are found. A few are missing. They lie near the border, in the drawer next to it. So we open four drawers. Now it takes about seventeen hundred comparisons, and ninety-eight percent are there.

```text
  1 open:    681 comparisons,  92.6 percent of the best ten found
  2 open:   1003 comparisons,  96.7 percent of the best ten found
  4 open:   1668 comparisons,  98.1 percent of the best ten found
  8 open:   2989 comparisons,  99.2 percent of the best ten found
 16 open:   5619 comparisons,  99.9 percent of the best ten found
300 open: 100300 comparisons, 100.0 percent of the best ten found
```

## A good deal?

![a knob between fast and certain](images/a-good-deal.svg)

*a knob between fast and certain*

So this is a deal. You give away a little certainty, and get a lot of speed. With holiday photos, it is wonderful. If one of ten beaches is only the eleventh best, nobody will ever notice. With other things, it is different. If a lawyer is looking for the one contract that counts, or a doctor for a warning, then two percent are too many. The nice thing is that you do not have to decide for ever. The number of open drawers is a knob. You can turn it for each question, more towards fast, or more towards certain. If you open them all, it is exact again.

```text
  1 open:    681 comparisons,  92.6 percent of the best ten found
  2 open:   1003 comparisons,  96.7 percent of the best ten found
  4 open:   1668 comparisons,  98.1 percent of the best ten found
  8 open:   2989 comparisons,  99.2 percent of the best ten found
 16 open:   5619 comparisons,  99.9 percent of the best ten found
300 open: 100300 comparisons, 100.0 percent of the best ten found
```

## How many drawers?

![not too few, and not too many](images/how-many-drawers.svg)

*not too few, and not too many*

If drawers are so good, why not take a thousand of them? We try it. With only thirty, each drawer is overfull, and we need more than three thousand comparisons. With three hundred, it is six hundred and eighty-one. And with a thousand, it goes up again! Why? Because the labels have to be read as well. A thousand labels are a thousand comparisons, before you have even opened a drawer. A good rule of thumb is the square root of the number of photos. For a hundred thousand, that is a little more than three hundred.

```text
  30 drawers, one open:  3367 comparisons
 300 drawers, one open:   681 comparisons
1000 drawers, one open:  1138 comparisons
```

## The best ten, without sorting

![keep ten, do not sort a hundred thousand](images/the-best-ten-without-sorting.svg)

*keep ten, do not sort a hundred thousand*

A small story from our workshop. The certain search was terribly slow at first, and we had to stop the program after a minute. It was not because of the comparing. We had sorted all hundred thousand results, only to take the first ten! That is like putting a whole crowd in order of height, to find the ten tallest. It is better to walk along once, and to keep only ten. If somebody comes who is taller than the smallest of them, they swap. Java has a structure for that, called a priority queue. Then it was suddenly fast.

```text
100000 photos, 100000 comparisons for one question
```

## What to remember

![look in the right place, not everywhere](images/what-to-remember.svg)

*look in the right place, not everywhere*

To sum up. Comparing a question with everything is exact, and too slow at some point. An index sorts the places on the map into drawers that it finds by itself. A search reads the labels, and opens only the nearest drawers. So a few comparisons do the work of a hundred thousand, and nearly everything is found. How many you open is up to you. Always measure what is missed, against the certain way. And as long as you have only a few thousand texts, leave it. The simplest search is then the best one.

```text
  1 open:    681 comparisons,  92.6 percent of the best ten found
  2 open:   1003 comparisons,  96.7 percent of the best ten found
  4 open:   1668 comparisons,  98.1 percent of the best ten found
  8 open:   2989 comparisons,  99.2 percent of the best ten found
 16 open:   5619 comparisons,  99.9 percent of the best ten found
300 open: 100300 comparisons, 100.0 percent of the best ten found
```

## Everything the demo prints

```text
Looking at everything
  100000 photos, 100000 comparisons for one question

Drawers
  300 drawers, with 333 photos on average, the fullest with 1004

Opening only some
    1 open:    681 comparisons,  92.6 percent of the best ten found
    2 open:   1003 comparisons,  96.7 percent of the best ten found
    4 open:   1668 comparisons,  98.1 percent of the best ten found
    8 open:   2989 comparisons,  99.2 percent of the best ten found
   16 open:   5619 comparisons,  99.9 percent of the best ten found
  300 open: 100300 comparisons, 100.0 percent of the best ten found

How many drawers?
    30 drawers, one open:  3367 comparisons
   300 drawers, one open:   681 comparisons
  1000 drawers, one open:  1138 comparisons
```

[Back to the project](../README.md)
