# Video and World Models: the story

**Somebody throws you a ball, and you know where it will be. In your head, a little film runs ahead. Can a network do that, too?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A small world in your head

![where will it be next?](images/a-small-world-in-your-head.svg)

*where will it be next?*

Somebody throws you a ball. You do not run to where it is now, but to where it will be. In your head, a little film runs ahead. If a glass stands on the edge of a table, you feel already how it is going to fall. We all carry such a small world within us. Can a network have one, too? We give it a tiny one. A ball flies through a room, bounces off the walls, and now and then, somebody gives it a push to the left or the right. The network only sees pictures, each with one hundred and forty-four dots. It is not told that there is a ball in them.

```text
a film: 8 pictures with 144 dots each
the ball is at 5.9/5.9, 5.3/5.4, 4.6/5.0, 4.0/4.5, 3.3/4.1, 2.6/3.6, 1.6/3.1, 2.4/2.7
pushes: none, none, none, none, none, left, none, right
```

## Watch and guess

![it guesses the next picture, not the next word](images/watch-and-guess.svg)

*it guesses the next picture, not the next word*

How does it learn? In the same way as a language model. That one always guesses the next word, and this one guesses the next picture. It watches a film, remembers what has happened so far, and paints what comes next. Then it sees what was right. At first, the ball in its picture is three dots away from the real one, and that is a quarter of the room. After many films, it is less than a fifth of a dot. Nobody has explained to it what a wall is, or what speed means. But without having understood something about them, it could not paint so exactly.

```text
the next picture: 3.0 dots off before, 0.16 after many films
```

## Dream on

![in the dream, there are walls, too](images/dream-on.svg)

*in the dream, there are walls, too*

Now it closes its eyes. It has seen five pictures, and after that, it gets nothing more. It takes its own guess for the real picture, and guesses on from there. So it dreams. After six steps, the dreamed ball is still only a little more than half a dot away from the real one. For comparison, we take somebody who thinks that everything always goes straight on. They are almost three dots off, and after twelve steps, more than eight, because they know no walls. In the dream of the network, the ball bounces off the wall, just as it does in reality.

```text
 1 steps ahead: the dream is 0.1 dots off, always straight on 0.2
 3 steps ahead: the dream is 0.3 dots off, always straight on 0.9
 6 steps ahead: the dream is 0.6 dots off, always straight on 2.8
12 steps ahead: the dream is 1.6 dots off, always straight on 8.3
```

## Dreaming has to be practised

![somebody has to let go of the saddle](images/dreaming-has-to-be-practised.svg)

*somebody has to let go of the saddle*

There is a small secret behind this. We train a second network that only ever watches with its eyes open. With the very next picture, it is even a little better than the first one. But after twelve steps of dreaming, it is two dots off, in place of one point six. Why? It is used to seeing the truth after every step. In the dream, it has to build on its own guesses, with all their little mistakes, and it has never learned that. It is like riding a bicycle with somebody holding on to the saddle. At some point, they have to let go while you are practising.

```text
the next picture 0.07 dots off, but 6 steps ahead 0.7, and 12 steps ahead 2.0
```

## Try it out in the dream

![first in the head, and then for real](images/try-it-out-in-the-dream.svg)

*first in the head, and then for real*

What is all this good for? For planning! The ball is to go to a certain place, and we may give it six pushes. Which ones? In reality, we would have only one attempt. In the dream, we have as many as we like. The network dreams through two hundred different sequences of pushes, and we take the one that ended best. Then we do exactly that for real. Without any pushes, the ball ends four dots away from the goal, and with the plan, one and a half. A chess player does just the same: if I do this, then that will happen. Robots learn in this way without breaking anything.

```text
does nothing      the ball ends 4.3 dots away from the goal
tries 200 dreams  the ball ends 1.5 dots away from the goal
```

## What to remember

![a small world inside the network](images/what-to-remember.svg)

*a small world inside the network*

To sum up. A network that guesses the next picture has to understand a bit of the world. If it takes its own guesses for real, it can dream on, and that has to be practised. The further it dreams, the less you can trust it. And in the dream, it can try out what would happen, before it does anything. With this, our models can see, hear, speak and look ahead. You now know how they are made. The next chapter is about how to work with them every day, and it begins with a very simple question: how do you talk to a model?

```text
 1 steps ahead: the dream is 0.1 dots off, always straight on 0.2
 3 steps ahead: the dream is 0.3 dots off, always straight on 0.9
 6 steps ahead: the dream is 0.6 dots off, always straight on 2.8
12 steps ahead: the dream is 1.6 dots off, always straight on 8.3
```

## Everything the demo prints

```text
A small world
  a film: 8 pictures with 144 dots each
  the ball is at 5.9/5.9, 5.3/5.4, 4.6/5.0, 4.0/4.5, 3.3/4.1, 2.6/3.6, 1.6/3.1, 2.4/2.7
  pushes: none, none, none, none, none, left, none, right

Watch and guess
  the next picture: 3.0 dots off before, 0.16 after many films

Dream on
   1 steps ahead: the dream is 0.1 dots off, always straight on 0.2
   3 steps ahead: the dream is 0.3 dots off, always straight on 0.9
   6 steps ahead: the dream is 0.6 dots off, always straight on 2.8
  12 steps ahead: the dream is 1.6 dots off, always straight on 8.3

Dreaming has to be practised
  the next picture 0.07 dots off, but 6 steps ahead 0.7, and 12 steps ahead 2.0

Try it out in the dream
  does nothing      the ball ends 4.3 dots away from the goal
  tries 200 dreams  the ball ends 1.5 dots away from the goal
```

[Back to the project](../README.md)
