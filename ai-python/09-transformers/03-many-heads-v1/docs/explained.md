# Many Heads: the story

**Several readers go through the same sentence, and each looks for something else. Together, they see more.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## One reader is not enough

![three questions, but only one look](images/one-reader-is-not-enough.svg)

*three questions, but only one look*

The old man throws the red ball. Take the word red. It would like to know several things. Which word stands before me? Which thing do I describe? And what is happening here at all? With only one look, it has to share its attention between all of them. Then each gets only a third, and everything is mixed into one mash. It is as if you had to listen to three people at once. You would catch a little of each of them, and understand none. What would help? More ears.

```text
the old man throws the red ball
one reader who wants three things at once gives each only 33%
```

## Three readers

![each reader has one simple task](images/three-readers.svg)

*each reader has one simple task*

So we send three readers through the same sentence. The first one always looks at the word before. The second one looks for the thing that belongs to it. And the third one looks for the action. The first reader goes from ball to red, and from red to the. The second one goes from old to man, and from red to ball. For the third one, every word leads to throws. We set up these readers by hand here, so that you can follow them. Each of them has only one simple task, and does it well.

```text
the word before  the -> the, old -> the, man -> old, throws -> man, the -> throws, red -> the, ball -> red
the thing        the -> man, old -> man, man -> man, throws -> man, the -> ball, red -> ball, ball -> ball
the action       the -> throws, old -> throws, man -> throws, throws -> throws, the -> throws, red -> throws, ball -> throws
```

## One word, three views

![three answers side by side](images/one-word-three-views.svg)

*three answers side by side*

Let us stay with the word red. The first reader gives one hundred percent to the word before it. The second one gives eighty-four percent to the ball, and sixteen to the man. It is not quite sure, but it is right. The third one gives everything to throws. In the end, the word red knows three things at the same time: an article stands before me, I describe a ball, and it is being thrown. None of these answers had to push the others aside. That is the whole trick of having many heads.

```text
red, the word before    0%   0%   0%   0% 100%   0%   0%
red, the thing          0%   0%  16%   0%   0%   0%  84%
red, the action         0%   0%   0% 100%   0%   0%   0%
```

## It costs nothing extra

![a different cut, but the same cake](images/it-costs-nothing-extra.svg)

*a different cut, but the same cake*

Three readers sound like three times the work. But it is not! Each word has a row of numbers, here forty-eight. We simply cut it into parts. With four heads, each gets twelve of them. With twelve heads, each gets four. So every reader has less to work with, but together it is just as much as before. The number of weights is always the same, a little more than nine thousand. It is like a cake: you can cut it into four pieces or into twelve, and it does not get any larger.

```text
 1 heads of 48 numbers: 1 tables of shares, result (7, 48), 9,216 weights
 4 heads of 12 numbers: 4 tables of shares, result (7, 48), 9,216 weights
12 heads of  4 numbers: 12 tables of shares, result (7, 48), 9,216 weights
```

## Bring it together again

![a team reports its results](images/bring-it-together-again.svg)

*a team reports its results*

At the end, each reader has written its own notes. They are lying side by side, and nobody knows about the others. So there is one last table that mixes everything. It takes a little from each reader, and makes a new row of numbers for the word. It is like a team after its work. Everybody reports what they have found, and then there is one common result. Without this last step, each finding would stay in its own corner. The table learns by itself which reader is important for what.

```text
without the last table, the parts stay apart; with it, each number comes from all heads: True
```

## What to remember

![several readers see more than one](images/what-to-remember.svg)

*several readers see more than one*

To sum up. A word wants to know several things at once, so several readers look at the sentence. We cut the numbers of each word into parts, and each part gets its own question, its own label and its own content. In the end, everything is put side by side and mixed. That needs no more weights than one single reader. In our example, we set up the readers by hand. But in a real network, nobody tells them what to do. Will they share the work by themselves? We will find that out in the next project.

```text
the word before  the -> the, old -> the, man -> old, throws -> man, the -> throws, red -> the, ball -> red
the thing        the -> man, old -> man, man -> man, throws -> man, the -> ball, red -> ball, ball -> ball
the action       the -> throws, old -> throws, man -> throws, throws -> throws, the -> throws, red -> throws, ball -> throws
```

## Everything the demo prints

```text
One reader is not enough
  the old man throws the red ball
  one reader who wants three things at once gives each only 33%

Three readers
  the word before  the -> the, old -> the, man -> old, throws -> man, the -> throws, red -> the, ball -> red
  the thing        the -> man, old -> man, man -> man, throws -> man, the -> ball, red -> ball, ball -> ball
  the action       the -> throws, old -> throws, man -> throws, throws -> throws, the -> throws, red -> throws, ball -> throws

One word, three views
  red, the word before    0%   0%   0%   0% 100%   0%   0%
  red, the thing          0%   0%  16%   0%   0%   0%  84%
  red, the action         0%   0%   0% 100%   0%   0%   0%

Cut into parts
   1 heads of 48 numbers: 1 tables of shares, result (7, 48), 9,216 weights
   4 heads of 12 numbers: 4 tables of shares, result (7, 48), 9,216 weights
  12 heads of  4 numbers: 12 tables of shares, result (7, 48), 9,216 weights

Mix at the end
  without the last table, the parts stay apart; with it, each number comes from all heads: True
```

[Back to the project](../README.md)
