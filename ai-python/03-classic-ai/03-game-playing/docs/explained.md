# Game Playing: the story

**Noughts and crosses against a player who never loses, because every game is thought through to its end.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Your move

![crosses to move, five free squares](images/your-move.svg)

*crosses to move, five free squares*

You know this game. Three rows with three squares each. One player draws crosses, the other one circles, and whoever has three in a row wins. You play the crosses. You have the top left corner and the middle. Your opponent has the top middle, and has just blocked you in the bottom right corner. It is your turn, and five squares are free. Which one do you take? A good player does not only ask: what do I do? A good player asks: and what will the other one do then?

```text
X O .
. X .
. . O
```

## And what will you do then?

![one move, and two threats](images/and-what-will-you-do-then.svg)

*one move, and two threats*

The computer tries each free square in its head. Then it tries every answer of the opponent, then every answer to that, until the game is over. A win for the crosses counts plus one, a loss counts minus one, and a draw counts zero. Now it works backwards. When it is my turn, I take the largest value. When it is your turn, I expect you to take the smallest one, because you want to win as well. For our board, the answer is: take the square on the left, in the middle row. Then you threaten to win in two directions at once, and nobody can block both.

```text
place 2: a draw
place 3: X will win
place 5: a draw
place 6: X will win
place 7: a draw
the best move is place 3, and then X threatens in two directions
```

## Largest, smallest, largest

![I take the largest, you take the smallest](images/largest-smallest-largest.svg)

*I take the largest, you take the smallest*

This way of thinking has a name: minimax. Imagine a tree. At the top, it is my turn. Say I have two moves. After the first one, you could answer with something that ends in a draw, or with something that wins for me. Of course you take the draw. So this move is worth zero to me, not one. After the other move, you could answer with a win for you. So that move is worth minus one. I take the larger of the two, the draw. Never hope that the other one is stupid. Count on the best answer, and you cannot be surprised.

```text
place 2: a draw
place 3: X will win
place 5: a draw
place 6: X will win
place 7: a draw
the best move is place 3, and then X threatens in two directions
```

## What if both play well?

![every game, thought through to its end](images/what-if-both-play-well.svg)

*every game, thought through to its end*

What happens if two such players meet, and begin with an empty board? The computer thinks every possible game through to its end. That is almost five hundred and fifty thousand positions. And the result is: a draw. Always. If both sides play well, nobody can win at noughts and crosses. Perhaps you felt that as a child, when the game became boring. Now it is proved.

```text
from the empty board, if both play well: a draw
looked at 549,946 positions
```

## Stop thinking about bad moves

![the same answer, thirty times less work](images/stop-thinking-about-bad-moves.svg)

*the same answer, thirty times less work*

Half a million positions for such a small game is a lot. Can we save something? Imagine you are looking for a place to eat. You already know one that is good. For the next one, you read the first review: somebody found a mouse in the soup. Do you read the other reviews? No, you have already decided. The computer does the same. As soon as one answer of the opponent proves that a move is worse than one we already have, it stops thinking about that move. This is called alpha beta. The result is exactly the same, but only about eighteen thousand positions are left.

```text
the same answer: True, looked at 18,297 positions
```

## Why chess is another matter

![look ahead, then guess](images/why-chess-is-another-matter.svg)

*look ahead, then guess*

Does this work for chess? In principle, yes. But in chess there are about thirty-five moves each time, and a game has about eighty turns. Nobody can think that through, not with all the computers of the world. So chess programs think only some moves ahead. Then they stop, and guess who is better, for example by counting the pieces. Good skipping and a good guess: with that, a computer beat the world champion in the year nineteen ninety-seven. Later, programs learned the guess by themselves, by playing against themselves. We will come to that much later.

```text
noughts and crosses: fewer than 9 moves each time, 9 turns at most
chess: about 35 moves each time, about 80 turns
```

## What to remember

![and what will the other one do then?](images/what-to-remember.svg)

*and what will the other one do then?*

To sum up. In a game, always ask what the other side will do. I take the move with the largest value, and I expect you to answer with the smallest. That is minimax, and it finds the best move, if it can think the game through to its end. Alpha beta gives the same answer with much less work, because it stops as soon as a move has been proved bad. And if a game is too long, look a few moves ahead, and guess the rest.

```text
place 2: a draw
place 3: X will win
place 5: a draw
place 6: X will win
place 7: a draw
the best move is place 3, and then X threatens in two directions
```

## Everything the demo prints

```text
Your move, X
  X O .
  . X .
  . . O

Thinking every move through
  place 2: a draw
  place 3: X will win
  place 5: a draw
  place 6: X will win
  place 7: a draw
  the best move is place 3, and then X threatens in two directions

Both sides think
  from the empty board, if both play well: a draw
  looked at 549,946 positions

Skipping what cannot matter
  the same answer: True, looked at 18,297 positions

Twenty games against somebody who moves by chance
  the thinker goes second: won 15, draws 5, lost 0

Why chess is another matter
  noughts and crosses: fewer than 9 moves each time, 9 turns at most
  chess: about 35 moves each time, about 80 turns
```

[Back to the project](../README.md)
