# State Space Search: the story

**A mouse finds its way out of a maze. Early AI believed that thinking is just this: searching through possibilities.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A mouse, a maze, a piece of cheese

![thirty-four free places, and walls between them](images/a-mouse-a-maze-a-piece-of-cheese.svg)

*thirty-four free places, and walls between them*

A mouse sits in the top left corner of a maze. In the bottom right corner lies a piece of cheese. There are walls in between, and the mouse cannot see over them. How does it find the way? Before we can program that, we have to say two things. First: what is a situation? Here it is simply the place where the mouse stands. This is called a state. And second: which moves are possible? One step up, right, down or left, as long as there is no wall. More is not needed. The very first AI programs believed that thinking is just this: looking for a way through many states.

```text
S . . . . . .
. # # . # # .
. # . . . # .
. # . # . # .
. . . # . . .
. # # # . # .
. . . . . # G
from the start, the mouse can go to 2 places
```

## Search in rings

![the shortest way, 12 steps](images/search-in-rings.svg)

*the shortest way, 12 steps*

Here is the first idea. The mouse looks at all places that are one step away. Then at all places that are two steps away, then three, and so on. It is like a stone thrown into a pond: the wave grows in rings. To do this, we keep a list of open places. We always take the one that has waited the longest, and put its new neighbours at the end of the list. When the wave reaches the cheese, we are done. Because it comes in rings, nothing nearer was missed. So the way that we find is the shortest: twelve steps. But the wave had to look at all thirty-four places.

```text
S o o o o o o
. # # . # # o
. # . . . # o
. # . # . # o
. . . # . . o
. # # # . # o
. . . . . # G
looked at 34 places, the way has 12 steps
```

## Follow one corridor to the end

![a way, but not the shortest: 16 steps](images/follow-one-corridor-to-the-end.svg)

*a way, but not the shortest: 16 steps*

Now we change one single word in the program. We take not the oldest open place, but the newest. What happens? The mouse runs along one corridor as far as it can. Only at a dead end does it go back to the last open junction, and try the other way. This time it was lucky, and found the cheese after only seventeen places. But the way has sixteen steps, four more than needed. That is the bargain. Wide search always finds the shortest way, but has to remember a lot. Deep search finds some way, sometimes fast, and sometimes after a very long detour.

```text
S . . . . . .
o # # . # # .
o # . . . # .
o # . # . # .
o . . # o o o
o # # # o # o
o o o o o # G
looked at 17 places, the way has 16 steps
```

## The mouse writes notes

![reading the notes backwards](images/the-mouse-writes-notes.svg)

*reading the notes backwards*

How does the mouse avoid running in circles? In every place it comes to, it leaves a note: I came here from there. If a place already has a note, it does not go there again. So no place is looked at more than once, and the search always comes to an end. The notes have another use. When the mouse finds the cheese, it only knows that it is there. To get the whole way, it reads the notes backwards, from the cheese to the start, and then turns the list round.

```text
the maze has 34 free places, and none is looked at more than once: True
```

## What if there is no way?

![four places looked at, and none left](images/what-if-there-is-no-way.svg)

*four places looked at, and none left*

Sometimes there is no way at all, because a wall closes everything off. How does the mouse find out? At some moment, the list of open places is empty. Everything that can be reached has been looked at, and the cheese was not there. So the program can say with certainty: there is no way. That is worth more than it seems. A person who runs around in a maze never knows whether to give up. The search knows, because it leaves nothing out.

```text
looked at 4 places, then none was left: the way is []
```

## Why this is not enough

![three choices at each step](images/why-this-is-not-enough.svg)

*three choices at each step*

If searching is so certain, why is AI not finished? Because the choices grow so terribly fast. Say you have three choices at each step. After five steps there are two hundred and forty-three different ways. After ten steps there are almost sixty thousand. After twenty steps there are more than three billion! A maze is small, but for a game of chess or a day full of appointments, no computer can look at everything. So we need an idea of where to look first. That is what the next project is about.

```text
3 choices at each step,  5 steps: 243 different ways
3 choices at each step, 10 steps: 59,049 different ways
3 choices at each step, 20 steps: 3,486,784,401 different ways
```

## What to remember

![oldest first: rings; newest first: corridors](images/what-to-remember.svg)

*oldest first: rings; newest first: corridors*

To sum up. Describe a problem by its states, and by the moves between them. Then solving it means finding a way from the start to the goal. Wide search takes the oldest open place, spreads in rings, and finds the shortest way. Deep search takes the newest one, follows a corridor to its end, and finds some way. Notes keep you from running in circles, and lead you back at the end. And the number of ways grows so fast that blind searching only works for small problems.

```text
S o o o o o o
. # # . # # o
. # . . . # o
. # . # . # o
. . . # . . o
. # # # . # o
. . . . . # G
looked at 34 places, the way has 12 steps
```

## Everything the demo prints

```text
A maze with a mouse and some cheese
  S . . . . . .
  . # # . # # .
  . # . . . # .
  . # . # . # .
  . . . # . . .
  . # # # . # .
  . . . . . # G
  from the start, the mouse can go to 2 places

Wide search: the oldest open place first
  S o o o o o o
  . # # . # # o
  . # . . . # o
  . # . # . # o
  . . . # . . o
  . # # # . # o
  . . . . . # G
  looked at 34 places, the way has 12 steps

Deep search: the newest open place first
  S . . . . . .
  o # # . # # .
  o # . . . # .
  o # . # . # .
  o . . # o o o
  o # # # o # o
  o o o o o # G
  looked at 17 places, the way has 16 steps

Why the mouse writes notes
  the maze has 34 free places, and none is looked at more than once: True

A maze without a way out
  looked at 4 places, then none was left: the way is []

How fast the choices grow
  3 choices at each step,  5 steps: 243 different ways
  3 choices at each step, 10 steps: 59,049 different ways
  3 choices at each step, 20 steps: 3,486,784,401 different ways
```

[Back to the project](../README.md)
