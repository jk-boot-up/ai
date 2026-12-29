# Constraint Satisfaction: the story

**Colouring a map and solving a sudoku are the same puzzle: fill in the blanks, and break no rule.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Three colours for seven states

![a line means: these two share a border](images/three-colours-for-seven-states.svg)

*a line means: these two share a border*

Here is a map of Australia with its seven states. You have three crayons: blue, green and red. Each state gets one colour, but two states that share a border must not have the same one. Otherwise nobody could tell where one ends and the other begins. It sounds like a game for children. But how would a computer do it? There are more than two thousand ways to colour the map, and most of them break the rule. We need a plan.

```text
seven states: Western Australia, Northern Territory, South Australia, Queensland, New South Wales, Victoria, Tasmania
ways to colour them, right or wrong: 2,187
```

## Try, and go back when you are stuck

![blue, green, red, and no neighbours alike](images/try-and-go-back-when-you-are-stuck.svg)

*blue, green, red, and no neighbours alike*

Do it as you would with a pencil and a rubber. Take the state in the west, and make it blue. Its neighbour in the north cannot be blue, so make it green. The state in the middle touches both, so it must be red. And so on. As long as a colour fits, you go on. If no colour fits, you go back to the state before, rub it out, and try the next colour there. This is called backtracking. For our map, it takes eleven tries, and some of them fail.

```text
WA blue, NT green, SA red, Q blue, NSW green, V blue, T blue
11 tries
```

## Take the hardest one first

![look ahead, and take the hardest first](images/take-the-hardest-one-first.svg)

*look ahead, and take the hardest first*

Two pieces of common sense make this much better. The first one: do not go through the states in any order. Take the one that has the fewest colours left. If there is a problem, you notice it early. The other one: look ahead. As soon as you make a state blue, strike out blue for all its neighbours. If a neighbour has no colour left, you know at once that this was a bad idea. With these two rules, seven tries are enough for seven states. Not one was in vain.

```text
WA blue, NT green, SA red, Q blue, NSW green, V blue, T blue
7 tries, not one of them in vain
```

## When there is no answer

![blue and red are used up, and SA still waits](images/when-there-is-no-answer.svg)

*blue and red are used up, and SA still waits*

What if you lose the green crayon? Two colours, blue and red. The west is blue. The north touches the west, so it is red. The state in the middle touches both, and nothing is left for it. The program goes back, tries the other colours, and gets stuck again. At the end it says: there is no solution. That is not a failure. It has looked at everything that could work, so it is certain. In real life, this answer is worth a lot. It tells you that the rules themselves cannot be kept, and that you need another crayon.

```text
the answer is None
```

## A sudoku is the same puzzle

![81 cells with 9 numbers, in place of 7 states with 3 colours](images/a-sudoku-is-the-same-puzzle.svg)

*81 cells with 9 numbers, in place of 7 states with 3 colours*

Now look at a sudoku. There are blank cells, and each one takes a number from one to nine. In a row, in a column and in a small box, no number may come twice. Is that not the same puzzle? The cells are the states, the numbers are the colours, and cells in the same row, column or box are neighbours. So we do not need a new program. We give the same solver other blanks and other rules, and it fills in all fifty-one blanks. Finding out that two problems are the same is one of the most useful things in computer science.

```text
5 3 . . 7 . . . .   5 3 4 6 7 8 9 1 2
6 . . 1 9 5 . . .   6 7 2 1 9 5 3 4 8
. 9 8 . . . . 6 .   1 9 8 3 4 2 5 6 7
8 . . . 6 . . . 3   8 5 9 7 6 1 4 2 3
4 . . 8 . 3 . . 1   4 2 6 8 5 3 7 9 1
7 . . . 2 . . . 6   7 1 3 9 2 4 8 5 6
. 6 . . . . 2 8 .   9 6 1 5 3 7 2 8 4
. . . 4 1 9 . . 5   2 8 7 4 1 9 6 3 5
. . . . 8 . . 7 9   3 4 5 2 8 6 1 7 9
51 blanks: 37,682 tries without looking ahead, 81 with it
```

## What common sense is worth

![the same puzzle, the same computer](images/what-common-sense-is-worth.svg)

*the same puzzle, the same computer*

How much did our two rules help? Without them, the program goes through the blanks from left to right, and only notices mistakes when it is too late. It needs almost thirty-eight thousand tries. With them, it needs eighty-one. That is one for each cell, and it never had to go back. The computer did not become faster. It only thinks a little before it writes something down. People who solve sudokus with a pen do just the same.

```text
5 3 . . 7 . . . .   5 3 4 6 7 8 9 1 2
6 . . 1 9 5 . . .   6 7 2 1 9 5 3 4 8
. 9 8 . . . . 6 .   1 9 8 3 4 2 5 6 7
8 . . . 6 . . . 3   8 5 9 7 6 1 4 2 3
4 . . 8 . 3 . . 1   4 2 6 8 5 3 7 9 1
7 . . . 2 . . . 6   7 1 3 9 2 4 8 5 6
. 6 . . . . 2 8 .   9 6 1 5 3 7 2 8 4
. . . 4 1 9 . . 5   2 8 7 4 1 9 6 3 5
. . . . 8 . . 7 9   3 4 5 2 8 6 1 7 9
51 blanks: 37,682 tries without looking ahead, 81 with it
```

## What to remember

![blanks, values and rules](images/what-to-remember.svg)

*blanks, values and rules*

To sum up. Many problems are blanks, values and rules. Fill in one blank after another, and go back when you are stuck. Take the blank with the fewest values left, and after each choice, strike out what has become impossible. If there is a solution, you will find it. If there is none, you will know it for certain. And before you write a new program, ask whether your problem is not an old one in new clothes.

```text
WA blue, NT green, SA red, Q blue, NSW green, V blue, T blue
11 tries
```

## Everything the demo prints

```text
A map and three colours
  seven states: Western Australia, Northern Territory, South Australia, Queensland, New South Wales, Victoria, Tasmania
  ways to colour them, right or wrong: 2,187

Try, and go back
  WA blue, NT green, SA red, Q blue, NSW green, V blue, T blue
  11 tries

The hardest blank first
  WA blue, NT green, SA red, Q blue, NSW green, V blue, T blue
  7 tries, not one of them in vain

Two colours are not enough
  the answer is None

The same program solves a sudoku
  5 3 . . 7 . . . .   5 3 4 6 7 8 9 1 2
  6 . . 1 9 5 . . .   6 7 2 1 9 5 3 4 8
  . 9 8 . . . . 6 .   1 9 8 3 4 2 5 6 7
  8 . . . 6 . . . 3   8 5 9 7 6 1 4 2 3
  4 . . 8 . 3 . . 1   4 2 6 8 5 3 7 9 1
  7 . . . 2 . . . 6   7 1 3 9 2 4 8 5 6
  . 6 . . . . 2 8 .   9 6 1 5 3 7 2 8 4
  . . . 4 1 9 . . 5   2 8 7 4 1 9 6 3 5
  . . . . 8 . . 7 9   3 4 5 2 8 6 1 7 9
  51 blanks: 37,682 tries without looking ahead, 81 with it
```

[Back to the project](../README.md)
