# Vision Transformer: the story

**Cut a picture into tiles, lay them in a row, and read them like the words of a sentence.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Cut a picture into tiles

![sixteen tiles are like sixteen words](images/cut-a-picture-into-tiles.svg)

*sixteen tiles are like sixteen words*

Until now, our words were looking at each other. Then somebody had a bold idea: what if we treat a picture like a sentence? Let us try it with a handwritten six. It has eight by eight points. We cut it into little tiles, each two by two points. That makes sixteen tiles. Now we lay them in a row, line by line, as you read a page. And every tile becomes a row of numbers, just as each word did. From here on, the machine no longer knows that it is a picture. For it, this is a sentence with sixteen words.

```text
      OOOO
    ::##..
    ##oo
  ..##oo
  ::####::
  ..####OOoo
    OO##OO##OO
      oo####..
a 6: 8 by 8 points become 16 tiles with 4 points each
```

## Read it like a sentence

![the same plan reads handwriting](images/read-it-like-a-sentence.svg)

*the same plan reads handwriting*

The rest is what you already know. The tiles look at each other, with the same bricks as before. An empty tile at the front goes along with them. It has nothing to show, but it collects what the others have found. In the end, only this one is asked: which digit is it? Before the training, ten percent are right, so it is only guessing. Afterwards, it is ninety-six percent of the new pictures. We did not have to invent anything for that. The same building plan that wrote stories can now read handwriting.

```text
39,610 weights; right before 10%, after 96.2% of 450 new pictures
```

## Shake the picture

![without places, it is only a heap](images/shake-the-picture.svg)

*without places, it is only a heap*

Do the tiles have to know where they come from? We train two networks for a short time, one with places and one without. With them, it is ninety-two percent, and without, only sixty. And now we do something mean. We shake the pictures so that all the tiles are mixed up. The network with places is completely confused, with only four percent. The other one still gets sixty, exactly as before. It did not notice anything at all! For it, a picture was never more than a heap of tiles. For seeing, it is important where something is.

```text
after 12 rounds: with places 92.0%, without 60.0%
tiles mixed up: with places 4.2%, without 60.0%
```

## Large or small tiles?

![small tiles are expensive](images/large-or-small-tiles.svg)

*small tiles are expensive*

How large should a tile be? With large tiles, there are only four of them, and they are quickly done. But each one contains so much that the details get lost. If we take every single point as a tile, there are sixty-four. Then each brick needs more than four thousand looks in place of twenty-five. For a real photo with many thousands of points, that would be hopeless. So people take tiles of about sixteen by sixteen points. A photo then has around two hundred of them, as many as a short text has words.

```text
4 by 4 points:  4 tiles,    25 looks in each brick
2 by 2 points: 16 tiles,   289 looks in each brick
1 by 1 points: 64 tiles, 4,225 looks in each brick
```

## Where does it look?

![the middle is important, and the edge is not](images/where-does-it-look.svg)

*the middle is important, and the edge is not*

What is important to the network in a picture? We cover up one tile after the other, and count how many more pictures it gets wrong. For the tiles at the left and right edge, almost nothing happens. There is never anything there. In the middle, it is a different story. If one certain tile at the bottom is missing, forty-four percent more go wrong! That is where a two has its foot, and a nine has only a thin line. With such a test, you can check whether a network looks at the right thing. In medicine, that can be vital.

```text
  0%   4%  32%   0%
  0%  26%  30%   0%
  2%   7%  16%   0%
  0%  14%  44%   0%
```

## It has to learn to see first

![with few pictures, simple methods win](images/it-has-to-learn-to-see-first.svg)

*with few pictures, simple methods win*

Is this the best way to deal with pictures, then? Not always. With only a hundred examples, our transformer reaches seventy-nine percent. The simplest method of all, take the most similar picture that you know, reaches eighty-nine! And even with all the pictures, it is no better. The reason: this network does not know that neighbouring points belong together. It has to find that out for itself. Networks with little windows have it built in. Only with millions of pictures does the transformer overtake them. Then the freedom to look anywhere becomes an advantage.

```text
  100 pictures: transformer 79%, simply the most similar one 89%
1,300 pictures: transformer 97%, simply the most similar one 98%
```

## What to remember

![words and pictures in one model](images/what-to-remember.svg)

*words and pictures in one model*

To sum up. Cut a picture into tiles, lay them in a row, and the same machine that reads sentences can also read pictures. The tiles need their places, or the picture is only a heap. Small tiles show more, but cost much more. And with few pictures, other methods are better. The greatest thing about it is something else, though. If pictures and words can be read in the same way, a single model can do both. So far, our networks have read and recognised. In the next chapter, they create pictures that have never existed.

```text
39,610 weights; right before 10%, after 96.2% of 450 new pictures
```

## Everything the demo prints

```text
Cut a picture into tiles
        OOOO
      ::##..
      ##oo
    ..##oo
    ::####::
    ..####OOoo
      OO##OO##OO
        oo####..
  a 6: 8 by 8 points become 16 tiles with 4 points each

Read it like a sentence
  39,610 weights; right before 10%, after 96.2% of 450 new pictures

Do the places matter
  after 12 rounds: with places 92.0%, without 60.0%
  tiles mixed up: with places 4.2%, without 60.0%

Large or small tiles
  4 by 4 points:  4 tiles,    25 looks in each brick
  2 by 2 points: 16 tiles,   289 looks in each brick
  1 by 1 points: 64 tiles, 4,225 looks in each brick

Which tiles are important
    0%   4%  32%   0%
    0%  26%  30%   0%
    2%   7%  16%   0%
    0%  14%  44%   0%

With few pictures
    100 pictures: transformer 79%, simply the most similar one 89%
  1,300 pictures: transformer 97%, simply the most similar one 98%
```

[Back to the project](../README.md)
