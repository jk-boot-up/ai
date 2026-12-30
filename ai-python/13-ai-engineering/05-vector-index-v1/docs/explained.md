# Vector Index: the story

**In a large library, you do not walk past every book. You go to the right shelf. A search by meaning can do that, too.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Walking past every book

![every question walks past everything](images/walking-past-every-book.svg)

*every question walks past everything*

Imagine a library with a million books. You are looking for something about bees. Would you begin at the door and take every single book into your hand? Of course not. But that is exactly what our search by meaning has done so far. It compared the question with every text. With eighteen recipes, nobody notices. With a million texts, one single question costs thirty-two million multiplications. If a thousand people ask at the same time, even a fast computer begins to sweat. So how do we find the right books without looking at all of them?

```text
1,000,000 places with 32 numbers each, 128 MB
looking at all of them takes 32,000,000 multiplications for a single question
```

## A thousand drawers

![each text goes to the nearest flag](images/a-thousand-drawers.svg)

*each text goes to the nearest flag*

We do what every library does, and sort. But by what? There are no headings such as animals or cooking, only places on a map. So we let the computer find its own drawers. It puts a thousand flags somewhere on the map. Each text goes to the nearest flag. Then each flag moves to the middle of its texts, and the whole thing starts again. After a few rounds, the flags stand in good places. Each one is now a drawer, with about a thousand texts in it. This is a lot of work, but it is done only once.

```text
1,000 drawers, with 1,000 places each on average
the emptiest has 477, and the fullest 1,930
```

## Open only the nearest

![992 drawers stay closed](images/open-only-the-nearest.svg)

*992 drawers stay closed*

Now somebody asks a question. First, we compare it only with the thousand flags. Then we open the eight nearest drawers, and look only at what is in there. All the other drawers stay closed. In place of a million texts, we look at about nine thousand. That is less than one in a hundred! And what did we find? Eight of the ten true neighbours. Two are missing. They were in a drawer that we did not open. Perhaps the question was close to the edge, and its neighbour was just on the other side of the border.

```text
8 drawers opened: 9,100 places looked at, in place of 1,000,000
8 of the 10 true neighbours found
```

## How many drawers do we open?

![a knob between quick and thorough](images/how-many-drawers-do-we-open.svg)

*a knob between quick and thorough*

How many drawers should we open? That is for you to decide. We try it with a hundred questions. With one single drawer, we already find seventy-six percent of the true neighbours. With four, it is eighty-eight percent, and with sixteen, ninety-six. With sixty-four, we find practically all of them, and we have still looked at less than seven percent of the texts. So there is a knob. Turned to one side, it is quicker, and to the other side, more thorough. Nobody can tell you the right setting. It depends on how bad it is if something is missing.

```text
opened   found   looked at
     1     76%        0.2%
     4     88%        0.5%
    16     96%        1.7%
    64    100%        6.5%
```

## A new subject

![it gets worse without telling you](images/a-new-subject.svg)

*it gets worse without telling you*

The library is growing. A hundred thousand new texts arrive, about something that did not exist before. Each one goes into the nearest drawer. That is quick, but the flags are still standing where they stood for the old books. For the new subject, there is no drawer of its own. So its texts are scattered over many drawers, and some of these become very full. If we now ask about the new subject, and open four drawers, we find only sixty-one percent, in place of eighty-eight. There is no error message. It just gets worse, quietly. From time to time, the flags have to be set anew.

```text
100,000 new places, all of a kind that nobody has seen before
the fullest drawer now has 2,571
4 drawers opened: 61% found, 0.6% looked at
```

## What to remember

![do not walk past every book](images/what-to-remember.svg)

*do not walk past every book*

To sum up. Comparing a question with everything is honest, but expensive. So we sort all the texts into drawers once, and open only the nearest ones. That saves nearly all of the work. In return, a neighbour is missed now and then. How often, that depends on how many drawers you open, and you should measure it. And when new subjects arrive, the drawers have to be sorted again. There are other clever orders, too, for example a net of paths from neighbour to neighbour. A finished library offers them all, and we will use one next.

```text
8 drawers opened: 9,100 places looked at, in place of 1,000,000
8 of the 10 true neighbours found
```

## Everything the demo prints

```text
A million places
  1,000,000 places with 32 numbers each, 128 MB
  looking at all of them takes 32,000,000 multiplications for a single question

Sorted into drawers
  1,000 drawers, with 1,000 places each on average
  the emptiest has 477, and the fullest 1,930

Open only the nearest
  8 drawers opened: 9,100 places looked at, in place of 1,000,000
  8 of the 10 true neighbours found

How many drawers
  opened   found   looked at
       1     76%        0.2%
       4     88%        0.5%
      16     96%        1.7%
      64    100%        6.5%

Something new arrives
  100,000 new places, all of a kind that nobody has seen before
  the fullest drawer now has 2,571
  4 drawers opened: 61% found, 0.6% looked at
```

[Back to the project](../README.md)
