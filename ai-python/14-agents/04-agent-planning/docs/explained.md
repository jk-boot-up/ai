# Agent Planning: the story

**The model plans a wonderful day. Unfortunately, the train is long gone by then. A planner that calculates helps, even when the market is suddenly closed.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A wish in ordinary words

![ordinary words turned into a form](images/a-wish-in-ordinary-words.svg)

*ordinary words turned into a form*

We arrive at nine in the morning, and our train leaves at four in the afternoon. We have forty euros for tickets. We love being outdoors, and good food. And we really must see the castle! That is how people talk. No planner in the world can do anything with this. But a language model can. It turns it into a form: from nine to sixteen o'clock, forty euros, likes outdoors and food, must see the castle. It also wrote down that they like a view. Nobody said that, but it does no harm. Understanding ordinary language is its great strength. Is it also good at planning?

```text
We arrive at 9 in the morning, and our train leaves at 4 in the afternoon. We have 40 euros for tickets. We love being outdoors, and good food. And we really must see the castle!
from 9 to 16, 40 euros, likes: outdoors, food, view, must see: castle
```

## The model plans by itself

![a wonderful day, and the train is gone](images/the-model-plans-by-itself.svg)

*a wonderful day, and the train is gone*

We give it a list with all the opening hours, prices and distances, and ask it for a plan. It suggests: castle, park, harbour, market, aquarium, and the old church. That sounds like a wonderful day! Now we go through it with a watch. When they get to the market, it has been closed for hours. The aquarium closes while they are still in it. And they are back at a quarter to eight in the evening, although the train left at four. The model did not lie. It wrote down what a nice plan looks like. But it did not look at the clock while doing so.

```text
 9:30 to 11:30  castle
12:30 to 14:00  park
14:15 to 15:15  harbour
15:30 to 16:30  market
16:45 to 18:45  aquarium
19:15 to 19:45  old church
wrong: market closes at 13, aquarium closes at 18, old church closes at 19, back at 19:45, but the train leaves at 16
```

## A planner that calculates

![everything fits, and the train waits](images/a-planner-that-calculates.svg)

*everything fits, and the train waits*

So somebody else does the planning, a program without any imagination. It simply tries out what fits: which sights, and in which order. If a limit is broken, it throws the plan away. Among the ones that are left, it takes the one that they will like best. Here it is. Harbour, market, tower, the old church, and the castle at the end. At half past three, they are finished, and have spent twenty-six euros. Everything fits. It is not as eloquent as the model, but they catch their train. So the model understands the people, and the planner understands the clock.

```text
 9:15 to 10:15  harbour
10:30 to 11:30  market
11:30 to 12:30  tower
12:45 to 13:15  old church
13:30 to 15:30  castle
everything fits
26 euros, and worth 11 points
```

## The plan changes

![make a new plan from where you are](images/the-plan-changes.svg)

*make a new plan from where you are*

At a quarter past ten, the family comes back from the harbour, full of the joys of life. And then they hear that the market is closed today. What now? They could walk to the closed market anyway, because that is what the plan says. Nobody would do that, but some programs do. We do something else. We ask the planner again, but starting from here: it is a quarter past ten, this much money is left, and the harbour is done. It takes less than a second. Now it is the park, the tower and the castle, and they are ready at four on the dot. A good plan is one that you can change.

```text
at 10:15, after the harbour, they hear that the market is closed today
10:30 to 12:00  park
12:30 to 13:30  tower
14:00 to 16:00  castle
everything fits
```

## When it is impossible

![a clear no is a good answer, too](images/when-it-is-impossible.svg)

*a clear no is a good answer, too*

And what if they only have one hour, but absolutely want to see the castle? The visit alone takes two hours. We ask the planner, and it says: there is no such plan. That sounds like a failure, but it is a valuable answer. Now they can decide: a later train, or a different castle. A language model would hardly ever say that. It would rather suggest a quick look, and hope for the best. So make sure that your assistant can say no. And let it say why, because then people can change their wishes, and that is often the best solution.

```text
only one hour, and the castle: there is no such plan
```

## What to remember

![one understands, and the other one calculates](images/what-to-remember.svg)

*one understands, and the other one calculates*

To sum up. Let the language model do what it is good at, and that is understanding people. Let a program do the calculating, because it keeps to every limit. Check every plan with a watch and a purse, no matter who made it. If the world changes, plan again from where you are. And if it is impossible, say so. In this team, nobody can do everything, but together, they get the family to the train on time. Our assistant has now got quite a few tools. It would be nice if they all had the same plug, so that any assistant could use them.

```text
 9:15 to 10:15  harbour
10:30 to 11:30  market
11:30 to 12:30  tower
12:45 to 13:15  old church
13:30 to 15:30  castle
everything fits
26 euros, and worth 11 points
```

## Everything the demo prints

```text
A wish in ordinary words
  We arrive at 9 in the morning, and our train leaves at 4 in the afternoon. We have 40 euros for tickets. We love being outdoors, and good food. And we really must see the castle!
  from 9 to 16, 40 euros, likes: outdoors, food, view, must see: castle

The model plans by itself
   9:30 to 11:30  castle
  12:30 to 14:00  park
  14:15 to 15:15  harbour
  15:30 to 16:30  market
  16:45 to 18:45  aquarium
  19:15 to 19:45  old church
  wrong: market closes at 13, aquarium closes at 18, old church closes at 19, back at 19:45, but the train leaves at 16

A planner that calculates
   9:15 to 10:15  harbour
  10:30 to 11:30  market
  11:30 to 12:30  tower
  12:45 to 13:15  old church
  13:30 to 15:30  castle
  everything fits
  26 euros, and worth 11 points

The plan changes
  at 10:15, after the harbour, they hear that the market is closed today
  10:30 to 12:00  park
  12:30 to 13:30  tower
  14:00 to 16:00  castle
  everything fits

When it is impossible
  only one hour, and the castle: there is no such plan
```

[Back to the project](../README.md)
