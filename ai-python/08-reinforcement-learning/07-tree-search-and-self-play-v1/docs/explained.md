# Tree Search and Self-Play: the story

**It knows only the rules. Then it plays against itself, twenty thousand times, and nobody can beat it any more.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Only the rules

![it knows only what is allowed](images/only-the-rules.svg)

*it knows only what is allowed*

Do you remember noughts and crosses? Earlier in this course, a program calculated all the games to the end. This time, we do it differently. Our player only knows the rules: where it may put something, and when somebody has won. It does not know that the middle is good, or that you have to stop two in a row. It does not have a teacher either. So how could it ever become good? The answer is surprising. It simply plays against itself.

```text
two random players, 1,000 games: X wins 558, 142 draws, O wins 300
```

## Your best opponent is yourself

![always exactly the right opponent](images/your-best-opponent-is-yourself.svg)

*always exactly the right opponent*

Think about it: if you play against a champion, you always lose, and learn little. If you play against a beginner, you always win, and learn little as well. You need somebody who is exactly as strong as you are. And who is always exactly as strong as you? You yourself! If you get better, your opponent gets better at the same moment. So our player takes both sides, first crosses, then noughts. For every position, it writes down how good it was, and corrects that after each game.

```text
after      0 games: knows     0 positions, loses 155 of 600 against chance
after    200 games: knows   614 positions, loses 128 of 600 against chance
after  1,000 games: knows 2,176 positions, loses  78 of 600 against chance
after  5,000 games: knows 4,113 positions, loses   8 of 600 against chance
after 20,000 games: knows 4,356 positions, loses   0 of 600 against chance
against itself, 100 games: 0 : 100 draws : 0
```

## What is good for me is bad for you

![it never loses any more](images/what-is-good-for-me-is-bad-for-you.svg)

*it never loses any more*

In the table, there is a number for each position: how good is it for the one who has just moved? If they have won, it is one. Otherwise, it depends on the answer. If my opponent has a very good answer, my move was bad. So it is one minus the best answer. This little minus is the heart of all games for two. After a thousand games, the player still loses seventy-eight of six hundred against chance. After five thousand, eight. After twenty thousand games, not a single one any more!

```text
after      0 games: knows     0 positions, loses 155 of 600 against chance
after    200 games: knows   614 positions, loses 128 of 600 against chance
after  1,000 games: knows 2,176 positions, loses  78 of 600 against chance
after  5,000 games: knows 4,113 positions, loses   8 of 600 against chance
after 20,000 games: knows 4,356 positions, loses   0 of 600 against chance
against itself, 100 games: 0 : 100 draws : 0
```

## Think ahead by trying

![most tries go to where it wins](images/think-ahead-by-trying.svg)

*most tries go to where it wins*

There is another way, and it does not need any training at all. Before each move, the player thinks. It tries a move in its head, and then plays the game to the end, quite at random. Who has won? Then it tries another one. Whatever often leads to a win is tried more often, and whatever does not, less often. But it also looks now and then at moves it has hardly tried. In this position, it does that four hundred times. Three hundred and fifty-seven of them go to the top right corner. There, it wins at once!

```text
X X .
O O .
. . .
X to move, 400 tries: place 3: 357, place 6: 16, place 7: 10, place 8: 7, place 9: 10
so it takes place 3
```

## Thinking helps

![the longer it thinks, the less it loses](images/thinking-helps.svg)

*the longer it thinks, the less it loses*

How good is this thinking? We let it play against our unbeatable learner, and it has to go second. With ten tries for each move, it loses thirty-five of forty games. With fifty, thirty-one. With four hundred, only six, and the rest are draws. More is not possible, because the other one never makes a mistake. So the longer it thinks, the better it plays, without having learned anything. That is a great advantage. You can decide how much time each move is worth to you.

```text
 10 tries for each move, playing second against the unbeatable one: 35 lost, 5 draws, 0 won
 50 tries for each move, playing second against the unbeatable one: 31 lost, 9 draws, 0 won
400 tries for each move, playing second against the unbeatable one: 6 lost, 34 draws, 0 won
```

## What it has found out

![without mistakes, it is always a draw](images/what-it-has-found-out.svg)

*without mistakes, it is always a draw*

What does the learner say about the first move? For all nine squares, it says exactly zero point five. So it does not matter where you begin! If both make no mistakes, it always ends in a draw. And if you let it play against itself, all one hundred games really end in a draw. Many children find that out at some point, and then the game gets boring. The program found it out as well, without anybody telling it. It has not only learned to play. It has solved the game.

```text
how good is the first move?
0.50  0.50  0.50
0.50  0.50  0.50
0.50  0.50  0.50
```

## What to remember

![a feeling, and thinking ahead](images/what-to-remember.svg)

*a feeling, and thinking ahead*

To sum up. If you play against yourself, you always have an opponent of just the right strength. For every position, remember how good it is, and turn the number round, because what is good for me is bad for you. Or think ahead: play many quick games in your head, and go where it looks promising. Learning gives you a feeling, and thinking gives you accuracy. And now imagine that you put both of them together. That was the step that made a program the best go player in the world.

```text
after      0 games: knows     0 positions, loses 155 of 600 against chance
after    200 games: knows   614 positions, loses 128 of 600 against chance
after  1,000 games: knows 2,176 positions, loses  78 of 600 against chance
after  5,000 games: knows 4,113 positions, loses   8 of 600 against chance
after 20,000 games: knows 4,356 positions, loses   0 of 600 against chance
against itself, 100 games: 0 : 100 draws : 0
```

## Everything the demo prints

```text
Only the rules
  two random players, 1,000 games: X wins 558, 142 draws, O wins 300

Play against yourself
  after      0 games: knows     0 positions, loses 155 of 600 against chance
  after    200 games: knows   614 positions, loses 128 of 600 against chance
  after  1,000 games: knows 2,176 positions, loses  78 of 600 against chance
  after  5,000 games: knows 4,113 positions, loses   8 of 600 against chance
  after 20,000 games: knows 4,356 positions, loses   0 of 600 against chance
  against itself, 100 games: 0 : 100 draws : 0

What it has found out
  how good is the first move?
  0.50  0.50  0.50
  0.50  0.50  0.50
  0.50  0.50  0.50

Think ahead by trying
  X X .
  O O .
  . . .
  X to move, 400 tries: place 3: 357, place 6: 16, place 7: 10, place 8: 7, place 9: 10
  so it takes place 3

How long should it think
   10 tries for each move, playing second against the unbeatable one: 35 lost, 5 draws, 0 won
   50 tries for each move, playing second against the unbeatable one: 31 lost, 9 draws, 0 won
  400 tries for each move, playing second against the unbeatable one: 6 lost, 34 draws, 0 won
```

[Back to the project](../README.md)
