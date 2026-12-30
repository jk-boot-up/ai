# The Game Master: the story

**One plays, one tells stories, and one paints. Each of them has learned something different. And in the middle sits a plain little program that holds the truth.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A guardian who teaches himself

![nobody has explained to him how to win](images/a-guardian-who-teaches-himself.svg)

*nobody has explained to him how to win*

In front of a door sits a guardian, with thirteen stones. You take one, two or three, then it is his turn, and whoever takes the last stone wins. Nobody has explained to him how to win. At the beginning, he just takes something. Then he plays against himself, and remembers which moves were good. After sixty games, he finds the winning move in four of five situations. After three thousand, always. He has discovered an old trick: always leave a multiple of four. With seven stones, he takes three. Then there are four, and whatever you do, he takes the rest.

```text
13 stones, take one, two or three, and whoever takes the last one wins
after     0 games against himself: finds the winning move in 40% of all situations
after    60 games against himself: finds the winning move in 80% of all situations
after 3,000 games against himself: finds the winning move in 100% of all situations
13 stones: he takes 1; 7 stones: he takes 3
```

## The first room

![the program decides, and the model tells](images/the-first-room.svg)

*the program decides, and the model tells*

The hero enters a cave of ice. Before the game begins, the language model may decide what is hidden there. It chooses a blue square, and that suits the ice very well. Then they play. Twelve stones are left, ten, eight, five, four, two, none. The hero has won! That is what the program says, and only the program. Now the language model hears about it, and turns it into a story. The hero crushed the guardian with a frozen sword, and held the blue square, a prize from the ice cave. The sword was its own idea. But it has not changed who won, and what the prize was.

```text
a cave of ice, and the guardian has level 1
stones left after each move: 12, 10, 8, 5, 4, 2, 0
the hero has won
The hero crushed the guardian with a frozen sword, and now they held the blue square, a prize from the ice cave.
```

## The painter

![painted out of the noise, and then checked](images/the-painter.svg)

*painted out of the noise, and then checked*

What does the treasure look like? For that, we have the third helper, the painter from the chapter about creating pictures. He starts with pure noise, reads the wish, a blue square at the top left, and brings it out, step by step. He has never seen a blue square before! While he was learning, we had hidden all of them. But he knows blue, and he knows squares. And because we do not simply believe him either, there is a strict judge. It compares the picture with the wish. Exactly that, it says. Only now does the hero get to see his treasure.

```text
asked for: a blue square at the top left
  b b b b . . . . .
  b b b b . . . . .
  b b b b . . . . .
  b b b k . . . . .
  . . . . . . . . .
  . . . . . . . . .
  . . . . . . . . .
  . . . . . . . . .
  . . . . . . . . .
the judge: exactly that
```

## Two more rooms

![two treasures, and the program keeps count](images/two-more-rooms.svg)

*two treasures, and the program keeps count*

There are two more doors. Behind the first one is a garden at night. Because the hero has just won, a stronger guardian is waiting there now, the one with the three thousand games. This time, the hero loses. The storyteller finds a gentle ending for it: he leaves behind only a whisper of wind, and the scent of earth. After the defeat, the next guardian is a bit weaker again. In the kitchen of a dragon, the hero wins, and gets a red square. In his bag, there are now two treasures. And who keeps count of the bag? Not the storyteller. The program.

```text
a garden at night, level 2: lost
  The garden was silent, stars shimmering in the dark. The hero stepped through the gate, leaving behind only a whisper of wind and the scent of earth.
a kitchen of a dragon, level 1: won
  The hero smashed the dragon's kitchen, freeing the trapped villagers. With a mighty swing, they defeated the guardian and claimed the red square as their own.
in the bag: blue square, red square
```

## Story and truth

![each of them does what they are good at](images/story-and-truth.svg)

*each of them does what they are good at*

Do the stories agree with the books? We check. If the hero has won, the story must contain the treasure. If he has lost, it must not. Three of three are right, and so are three of three pictures. That is no accident. We have divided up the work in such a way that each of them does what they are good at. The model has ideas, but it is not to be trusted with the bookkeeping. The program is reliable, but it has no ideas. The painter can paint, but he does not know what for. If you mix that up, you get heroes who have won, and yet hold nothing in their hands.

```text
stories that agree with the books: 3 of 3
pictures that show what was asked for: 3 of 3
```

## Not too easy, not too hard

![just difficult enough](images/not-too-easy-not-too-hard.svg)

*just difficult enough*

One more thing makes a good game. A beginner who always meets the strongest guardian wins two games in a hundred. They will not come back tomorrow. If it adapts, they win forty-one. For a good player, it is similar: thirty against the strongest one, and fifty if it adapts. After each victory, the next one is a bit stronger, and after each defeat a bit weaker. That is all. A good teacher does the same thing, by the way. The tasks are always just difficult enough that you nearly manage them, and then you do. Perhaps you felt a little like that in this course.

```text
a beginner: wins 2% against the strongest one, and 41% if he adapts
a good player: wins 30% against the strongest one, and 50% if he adapts
```

## What to remember

![nothing in there is magic](images/what-to-remember.svg)

*nothing in there is magic*

To sum up. Put together small parts, each of which has learned one thing. Let a plain program hold the truth, and check what comes back. Use a table where a table is enough, and a large model only where you need ideas. And adapt to the person on the other side. With that, our journey is at its end. You began with single numbers, and now you know how machines see, listen, read, write, paint, plan and play. You have built all of it yourself, on one small computer. Nothing in there is magic. So what are you going to build next?

```text
a cave of ice, and the guardian has level 1
stones left after each move: 12, 10, 8, 5, 4, 2, 0
the hero has won
The hero crushed the guardian with a frozen sword, and now they held the blue square, a prize from the ice cave.
```

## Everything the demo prints

```text
A guardian who teaches himself
  13 stones, take one, two or three, and whoever takes the last one wins
  after     0 games against himself: finds the winning move in 40% of all situations
  after    60 games against himself: finds the winning move in 80% of all situations
  after 3,000 games against himself: finds the winning move in 100% of all situations
  13 stones: he takes 1; 7 stones: he takes 3

The first room
  a cave of ice, and the guardian has level 1
  stones left after each move: 12, 10, 8, 5, 4, 2, 0
  the hero has won
  The hero crushed the guardian with a frozen sword, and now they held the blue square, a prize from the ice cave.

The painter
  asked for: a blue square at the top left
    b b b b . . . . .
    b b b b . . . . .
    b b b b . . . . .
    b b b k . . . . .
    . . . . . . . . .
    . . . . . . . . .
    . . . . . . . . .
    . . . . . . . . .
    . . . . . . . . .
  the judge: exactly that

Two more rooms
  a garden at night, level 2: lost
    The garden was silent, stars shimmering in the dark. The hero stepped through the gate, leaving behind only a whisper of wind and the scent of earth.
  a kitchen of a dragon, level 1: won
    The hero smashed the dragon's kitchen, freeing the trapped villagers. With a mighty swing, they defeated the guardian and claimed the red square as their own.
  in the bag: blue square, red square

Story and truth
  stories that agree with the books: 3 of 3
  pictures that show what was asked for: 3 of 3

Not too easy, and not too difficult
  a beginner: wins 2% against the strongest one, and 41% if he adapts
  a good player: wins 30% against the strongest one, and 50% if he adapts
```

[Back to the project](../README.md)
