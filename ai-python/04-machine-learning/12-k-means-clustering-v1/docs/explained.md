# k-means Clustering: the story

**Where should a baker put three stalls in a town? Send everybody to the nearest one, move the stalls, and repeat.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Three stalls for a town

![sixty houses, and no labels](images/three-stalls-for-a-town.svg)

*sixty houses, and no labels*

A baker wants to put up three stalls in a small town. There are sixty houses, and nobody should have to walk far. Where do the stalls go? If you look at the map, you see it at once: there are three quarters, and each should get a stall. But how does the computer see it? This time, nobody can tell it the right answer. No house has a sign that says, I belong to this quarter. There are only the places. Learning without right answers is called unsupervised learning.

```text
the stalls begin at three houses next to each other: (2.3, 2.7), (2.3, 1.0), (2.7, 2.4)
```

## Everybody goes to the nearest stall

![the stalls are close together, and the ways are long](images/everybody-goes-to-the-nearest-stall.svg)

*the stalls are close together, and the ways are long*

The baker simply begins somewhere. He puts all three stalls in front of three houses in the south-west, right next to each other. That is a silly start, but it does not matter. Now comes the first move. Everybody goes to the nearest stall. So each stall gets its own customers. Twenty-seven houses belong to one, eight to another, and twenty-five to the third. Many people have to walk through the whole town. If we square all the ways and add them up, we get one thousand and sixty-three.

```text
at the start stalls at (2.3, 2.7), (2.3, 1.0), (2.7, 2.4); houses [27, 8, 25]; total 1063
round 1      stalls at (3.7, 6.1), (1.8, 1.3), (6.6, 2.9); houses [20, 20, 20]; total 133
round 2      stalls at (4.5, 7.5), (2.0, 2.0), (7.5, 2.8); houses [20, 20, 20]; total 54
```

## Each stall goes to its people

![after one round](images/each-stall-goes-to-its-people.svg)

*after one round*

Now the second move. Each stall goes to the middle of its own customers. That is just the average of their places. And then the first move again: everybody looks which stall is nearest now. For some people, it is a different one than before. After this single round, the total has fallen from one thousand and sixty-three to one hundred and thirty-three. The stalls have wandered apart, as if they had noticed that they were in each other's way. But nobody has told them to!

```text
at the start stalls at (2.3, 2.7), (2.3, 1.0), (2.7, 2.4); houses [27, 8, 25]; total 1063
round 1      stalls at (3.7, 6.1), (1.8, 1.3), (6.6, 2.9); houses [20, 20, 20]; total 133
round 2      stalls at (4.5, 7.5), (2.0, 2.0), (7.5, 2.8); houses [20, 20, 20]; total 54
```

## Until nobody moves

![three quarters, found without any help](images/until-nobody-moves.svg)

*three quarters, found without any help*

We repeat these two moves. People go to the nearest stall, and stalls go to the middle of their people. After the next round, the total is only fifty-four. Then nothing changes any more, and we are done. Each stall stands in the middle of a quarter with twenty houses. The computer has discovered the three quarters by itself. This method is called k-means. The k stands for the number of groups, and the mean is the average, to which each stall moves.

```text
at the start stalls at (2.3, 2.7), (2.3, 1.0), (2.7, 2.4); houses [27, 8, 25]; total 1063
round 1      stalls at (3.7, 6.1), (1.8, 1.3), (6.6, 2.9); houses [20, 20, 20]; total 133
round 2      stalls at (4.5, 7.5), (2.0, 2.0), (7.5, 2.8); houses [20, 20, 20]; total 54
```

## Bad luck

![nobody moves any more, and still it is bad](images/bad-luck.svg)

*nobody moves any more, and still it is bad*

Does this always work? Unfortunately not. Suppose that two stalls begin in the eastern quarter. They share it between them, and the third one has to serve both of the others. It stands in the middle of nowhere. No stall wants to move, because each one is already in the middle of its people. The total stays at four hundred and thirteen, eight times too much. What helps? Try it several times with different starts, and take the best. And choose the starting places so that they are far away from each other.

```text
stalls at (7.2, 2.4), (7.8, 3.3), (3.2, 4.8); houses [11, 9, 40]; total 413
the best of ten tries: total 54
```

## How many stalls?

![the bend is at three](images/how-many-stalls.svg)

*the bend is at three*

How did we know that there should be three? We try it out. With one stall, the total is seven hundred and eight. With two, it is three hundred and fifty-seven, and with three, only fifty-four. With four, five or six, it gets a bit smaller, but not by much. Of course: with a stall for each house, nobody would have to walk at all! So do not look for the smallest number. Look for the bend, where it suddenly stops falling steeply. It looks like an elbow, and it is at three.

```text
1 stall : total 708
2 stalls: total 357
3 stalls: total 54
4 stalls: total 46
5 stalls: total 40
6 stalls: total 34
```

## What to remember

![two moves, again and again](images/what-to-remember.svg)

*two moves, again and again*

To sum up. k-means finds groups without anybody knowing the right answers. It repeats two moves: everybody goes to the nearest centre, and each centre goes to the middle of its people. When nobody moves any more, it is done. Because it can get stuck, start several times and keep the best. You choose the number of groups, and the bend in the curve helps you. A new house simply goes to the nearest stall. And remember that the method always finds groups, even where there are none.

```text
the house at (6.0, 5.0) goes to the stall at (7.5, 2.8)
```

## Everything the demo prints

```text
Sixty houses, three stalls
  the stalls begin at three houses next to each other: (2.3, 2.7), (2.3, 1.0), (2.7, 2.4)

Round by round
  at the start stalls at (2.3, 2.7), (2.3, 1.0), (2.7, 2.4); houses [27, 8, 25]; total 1063
  round 1      stalls at (3.7, 6.1), (1.8, 1.3), (6.6, 2.9); houses [20, 20, 20]; total 133
  round 2      stalls at (4.5, 7.5), (2.0, 2.0), (7.5, 2.8); houses [20, 20, 20]; total 54

An unlucky start
  stalls at (7.2, 2.4), (7.8, 3.3), (3.2, 4.8); houses [11, 9, 40]; total 413
  the best of ten tries: total 54

How many stalls
  1 stall : total 708
  2 stalls: total 357
  3 stalls: total 54
  4 stalls: total 46
  5 stalls: total 40
  6 stalls: total 34

A new house
  the house at (6.0, 5.0) goes to the stall at (7.5, 2.8)
```

[Back to the project](../README.md)
