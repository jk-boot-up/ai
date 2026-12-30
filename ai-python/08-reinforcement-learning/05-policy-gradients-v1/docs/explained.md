# Policy Gradients: the story

**Do not ask how good each action is. Learn the habit directly: more of what went well, and less of what went badly.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## How do you train a dog?

![a biscuit for everything that went well](images/how-do-you-train-a-dog.svg)

*a biscuit for everything that went well*

How do you teach a dog to sit? You do not explain to it how good each movement is. You wait until it does something right, and then it gets a biscuit. Next time, it does that a little more often. We do the same with our cart and its pole. In place of a table or a large network, it has only one habit, with four weights. It says: in this situation, I push to the right with such and such a chance. At the beginning, it is always fifty percent. It simply throws a coin, whichever way the pole leans.

```text
the pole leans to the right; pushes to the right with 50%
```

## Make it more likely

![the direction that says: more of it](images/make-it-more-likely.svg)

*the direction that says: more of it*

The pole leans to the right, and the cart has just pushed to the right. Suppose that was good. How do the weights have to change, so that it does exactly this more often? You can calculate the direction. For a push to the right, the weight for the angle grows by zero point two four. For one to the left, it would shrink by the same amount. So for every push there is a direction that says: more of it. If the game went well, we go that way. If it went badly, we go the opposite way.

```text
a push to the right moves the weights by [0.0, 0.0, 0.24, 0.0]
a push to the left by [0.0, 0.0, -0.24, 0.0]
```

## What came afterwards?

![the last pushes before the fall get the least](images/what-came-afterwards.svg)

*the last pushes before the fall get the least*

But what does it mean that something went well? A push gets a point if the pole is still standing. That alone says little, for a bad push only takes its revenge later. So for each push, we count everything that came afterwards. In a game of five steps, that is almost five points for the first push, and only one for the last. The last pushes before the fall get the least. That is right, because the trouble was probably there. Whatever came earlier is not counted, for nobody can change the past.

```text
a game of 5 steps: [4.8, 3.88, 2.94, 1.98, 1.0]
```

## Better than what?

![praise only what was better than usual](images/better-than-what.svg)

*praise only what was better than usual*

There is a catch. The points are always above zero, even for bad pushes. So everything would be praised, only some of it more than the rest. A dog that gets a biscuit for everything learns slowly. Therefore, we compare with the average. Whatever was better than usual is done more often, and whatever was worse, less often. After ten rounds, the pole stands for ninety-three steps in this way, and for fifty-one without comparing. It is the same data. We only asked a better question: better than what?

```text
everything counts as good     51 steps after 10 rounds; the worst of five 35
compared with the average     93 steps after 10 rounds; the worst of five 86
```

## From a coin to a habit

![four weights are enough](images/from-a-coin-to-a-habit.svg)

*four weights are enough*

And so it learns, twenty games in each round. At first, the pole stands for twenty-three steps, then for forty-one, and after ten rounds for more than a hundred. After forty, it is one hundred and ninety-four of two hundred. If the pole leans to the right, it now pushes right with eighty-two percent. Look at the four weights. The angle, and how fast it is changing, are the most important. The place on the track hardly matters. So with four numbers, you can balance a pole!

```text
round  1: the pole stands for  22.6 steps
round  5: the pole stands for  40.6 steps
round 10: the pole stands for 120.8 steps
round 20: the pole stands for 168.5 steps
round 40: the pole stands for 194.1 steps
now it pushes to the right with 82% if the pole leans to the right
the weights: place 0.2, speed -1.4, angle 3.2, speed of the angle 2.6
```

## Why this is important

![language models are praised in the same way](images/why-this-is-important.svg)

*language models are praised in the same way*

Perhaps you wonder who needs this, when the network with the memory was so good. There are two reasons. If there are very many actions, for example every word of a language, you cannot compare all of them each time. A habit simply throws its dice. And sometimes chance itself is right. Whoever always chooses the same in rock, paper, scissors loses. When a language model is praised for good answers today, exactly this happens: whatever people liked becomes a little more likely.

```text
the pole leans to the right; pushes to the right with 50%
```

## What to remember

![more of what was better than usual](images/what-to-remember.svg)

*more of what was better than usual*

To sum up. You do not have to know how good every action is. You can learn the habit itself. Play, look at what came afterwards, and make the good actions more likely. Always compare with the average, so that only what was better than usual is praised. That takes many games, because one single game says little, and there is much luck in it. It would be better if somebody told us after each single push whether it was good. That calls for a coach.

```text
a push to the right moves the weights by [0.0, 0.0, 0.24, 0.0]
a push to the left by [0.0, 0.0, -0.24, 0.0]
```

## Everything the demo prints

```text
A habit, not a table
  the pole leans to the right; pushes to the right with 50%

More of what went well
  a push to the right moves the weights by [0.0, 0.0, 0.24, 0.0]
  a push to the left by [0.0, 0.0, -0.24, 0.0]

What came afterwards
  a game of 5 steps: [4.8, 3.88, 2.94, 1.98, 1.0]

It learns
  round  1: the pole stands for  22.6 steps
  round  5: the pole stands for  40.6 steps
  round 10: the pole stands for 120.8 steps
  round 20: the pole stands for 168.5 steps
  round 40: the pole stands for 194.1 steps
  now it pushes to the right with 82% if the pole leans to the right
  the weights: place 0.2, speed -1.4, angle 3.2, speed of the angle 2.6

Better than what
  everything counts as good     51 steps after 10 rounds; the worst of five 35
  compared with the average     93 steps after 10 rounds; the worst of five 86
```

[Back to the project](../README.md)
