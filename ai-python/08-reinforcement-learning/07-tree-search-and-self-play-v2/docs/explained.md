# Tree Search and Self-Play with PyTorch: the story

**A gut feeling says where to look. Thinking makes it better. And then the feeling learns from the thinking.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A gut feeling

![one look, and two answers](images/a-gut-feeling.svg)

*one look, and two answers*

A new game. You drop stones into four columns, and they fall down. Three in a row win, in any direction. How does a good player do it? They look at the board, and at once they have a feeling: this move looks good, and I am going to win here. They do not know exactly why. We give such a feeling to a network. It takes one look, and gives two answers. How promising is each of the four columns? And who is going to win? At first, the feeling is worthless, and all the columns look the same.

```text
12,965 weights; the four columns 24%, 26%, 27%, 23%; who wins: -0.04
its gut feeling against chance: won 73, 0 draws, lost 27
```

## First feel, then think

![look only at the promising moves](images/first-feel-then-think.svg)

*look only at the promising moves*

The feeling alone is often wrong. So the player also thinks ahead, as we know it: try moves in the head, and see where they lead. Two things are new. It looks first where the feeling points, so it does not waste time on nonsense. And it no longer has to play to the end at random. When it arrives at a new position, it asks the feeling: who is going to win here? That is how strong chess players think, too. They only look at a few moves, but at the right ones.

```text
. . . .
. . . .
. . . .
O X X .
O must stop three in a row at the bottom
gut feeling: 28%, 18%, 21%, 34%
after  10 tries: 22%, 11%, 22%, 44%
after 100 tries: 10%, 5%, 8%, 77%
```

## The trap at the bottom

![thinking corrects the feeling](images/the-trap-at-the-bottom.svg)

*thinking corrects the feeling*

Here is an example. The other player has two crosses side by side at the bottom, and wants a third one. It is our turn. The feeling already says a little more for the right place, thirty-four percent, but it wavers. After ten tries, it is forty-four percent, and after a hundred, seventy-seven. The thinking has noticed: if I do not go there, I have lost! So what comes out of thinking is better than the feeling that went in. Keep this in mind, for everything now depends on it.

```text
. . . .
. . . .
. . . .
O X X .
O must stop three in a row at the bottom
gut feeling: 28%, 18%, 21%, 34%
after  10 tries: 22%, 11%, 22%, 44%
after 100 tries: 10%, 5%, 8%, 77%
```

## The feeling learns from the thinking

![each one pulls the other one up](images/the-feeling-learns-from-the-thinking.svg)

*each one pulls the other one up*

And now the brilliant idea. If thinking gives better answers than the feeling, then the feeling can learn from it! The player plays against itself, and thinks at every move. Then the network is trained: next time, you should feel straight away what you have found out just now by thinking. After that, the feeling is better. And with a better feeling, the thinking gets better, too. And from that, the feeling learns again. A circle that pulls itself up, without anybody from outside, and without a single game played by a human.

```text
6 rounds with 20 games each against itself; surprise 1.72 -> 1.55
its gut feeling against chance: won 99, 0 draws, lost 1
and as the second player:       won 82, 1 draws, lost 17
```

## From beginner to expert

![a good feeling after six rounds](images/from-beginner-to-expert.svg)

*a good feeling after six rounds*

Only six rounds, with twenty games each. Before that, the feeling alone won seventy-three of a hundred games against chance, because whoever begins has an advantage. Afterwards, it is ninety-nine! And that is without any thinking, just from one quick look. As the second player, it wins eighty-two. All of that took a few seconds. Every game gives twice as many examples, by the way, because left and right may be swapped. A mirrored board is a new board, and it costs nothing.

```text
6 rounds with 20 games each against itself; surprise 1.72 -> 1.55
its gut feeling against chance: won 99, 0 draws, lost 1
and as the second player:       won 82, 1 draws, lost 17
```

## The famous match

![it had never seen a human game](images/the-famous-match.svg)

*it had never seen a human game*

The same circle once ran on a much larger scale, with the game of go. For thousands of years, people have studied it, and many believed that a computer would never master it. Then, in a famous match, a program beat one of the best players in the world. It played a move that all the experts first took for a mistake, and later called beautiful. Its successor had never seen a human game. It only knew the rules. After three days of playing against itself, it was stronger than the one that had won the famous match.

```text
the untrained one  with a little thinking: won 33, 0 draws, lost 7
the trained one    with a little thinking: won 39, 0 draws, lost 1
```

## What to remember

![feel, think, and learn from it](images/what-to-remember.svg)

*feel, think, and learn from it*

To sum up. A network has a gut feeling: which moves are promising, and who will win? Thinking ahead starts there, and finds better answers. The feeling learns from these, and then the thinking gets even better. In this circle, a player pulls itself up by its own hair. It works if the rules are clear, and if you can try things out in your head. With that, you know how machines learn by trying. In the next chapter, we return to language, and to the idea of only looking.

```text
6 rounds with 20 games each against itself; surprise 1.72 -> 1.55
its gut feeling against chance: won 99, 0 draws, lost 1
and as the second player:       won 82, 1 draws, lost 17
```

## Everything the demo prints

```text
Two answers from one look
  12,965 weights; the four columns 24%, 26%, 27%, 23%; who wins: -0.04
  its gut feeling against chance: won 73, 0 draws, lost 27

It teaches itself
  6 rounds with 20 games each against itself; surprise 1.72 -> 1.55
  its gut feeling against chance: won 99, 0 draws, lost 1
  and as the second player:       won 82, 1 draws, lost 17

Thinking makes it stronger
  . . . .
  . . . .
  . . . .
  O X X .
  O must stop three in a row at the bottom
  gut feeling: 28%, 18%, 21%, 34%
  after  10 tries: 22%, 11%, 22%, 44%
  after 100 tries: 10%, 5%, 8%, 77%

Before and after
  the untrained one  with a little thinking: won 33, 0 draws, lost 7
  the trained one    with a little thinking: won 39, 0 draws, lost 1
```

[Back to the project](../README.md)
