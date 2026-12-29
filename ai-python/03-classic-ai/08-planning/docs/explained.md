# Planning: the story

**A robot packs a suitcase. The shirt is dirty and the case is closed, so what has to happen first?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The world as it is, and as it should be

![now, and later](images/the-world-as-it-is-and-as-it-should-be.svg)

*now, and later*

A robot shall pack a suitcase for a journey. This is what it sees: the suitcase is closed, the shirt is dirty, and the book is clean. And this is what we want: the shirt is packed, the book is packed, and the suitcase is closed again. We do not tell the robot how to do it. We only tell it the goal. A child would know at once that you have to open the suitcase first. But why do we know that? What do we have in our heads that the robot does not have?

```text
now:  book clean, shirt dirty, suitcase closed
goal: book packed, shirt packed, suitcase closed
```

## What does each action need?

![what it needs, and what it changes](images/what-does-each-action-need.svg)

*what it needs, and what it changes*

For each thing that the robot can do, we write down two facts. What does it need, and what does it change? Opening the suitcase needs nothing special, and afterwards it is open. Washing the shirt needs a dirty shirt, and afterwards it is wet. Mind that: it is not clean yet! Drying needs a wet shirt, and afterwards it is clean. Packing the shirt needs two things: a clean shirt, and an open suitcase. That is all the knowledge the robot gets. Nobody tells it an order.

```text
open the suitcase    needs: nothing; then: suitcase open
close the suitcase   needs: suitcase open; then: suitcase closed
wash the shirt       needs: shirt dirty; then: shirt wet
dry the shirt        needs: shirt wet; then: shirt clean
pack the shirt       needs: shirt clean, suitcase open; then: shirt packed
```

## Try it in your head

![each action leads to another world](images/try-it-in-your-head.svg)

*each action leads to another world*

Now the robot begins to think. Which actions are possible at this moment? Only two: open the suitcase, or wash the shirt. It does not do anything yet. It only imagines both. After each one, the world would look a little different, and other actions would be possible. So it looks one step further, and one more. Does that remind you of the mouse in the maze? It is exactly the same search. Only here, a place is not a spot on the floor. It is a whole world: the case is open, the shirt is wet, the book is clean.

```text
open the suitcase, wash the shirt
```

## The plan

![six steps, in an order that works](images/the-plan.svg)

*six steps, in an order that works*

After looking at sixteen different worlds, the robot has its plan. Open the suitcase. Wash the shirt. Dry the shirt. Pack the shirt. Pack the book. Close the suitcase. Six steps, and there is no shorter way. Nobody has told it that the case must be opened before packing, or that washing comes before drying. It follows from what each action needs. And before it begins, the robot can play the plan through once more, step by step, and check that it really works.

```text
open the suitcase
wash the shirt
dry the shirt
pack the shirt
pack the book
close the suitcase
6 steps, 16 different worlds looked at, the plan works: True
```

## When the goal is impossible

![it knows this before the first step](images/when-the-goal-is-impossible.svg)

*it knows this before the first step*

Suppose we also ask for the sun hat, but there is no sun hat in the house. What does the robot do? It looks at all the worlds that it can reach. There are sixteen of them, and in none of them is a sun hat in the suitcase. So it says: there is no plan. That is much better than running around the house for ever. A good planner can tell you before the first step that something will not work.

```text
a sun hat that is not in the house: None, after 16 worlds
```

## When the suitcase gets full

![worlds that the robot had to look at](images/when-the-suitcase-gets-full.svg)

*worlds that the robot had to look at*

This sounds as if planning were easy. But let us pack more shirts. Each shirt can be dirty, wet, clean or packed. With two dirty shirts, there are thirty-two worlds. With four, there are over five hundred. And with six, more than eight thousand. Each new shirt makes four times as many. For a whole household, no computer could look at every world. Then you need what we already know: a good guess of the rest, or you split the task into small ones. Do the laundry first, and pack afterwards.

```text
2 dirty shirts: 8 steps, 32 worlds
4 dirty shirts: 14 steps, 512 worlds
6 dirty shirts: 20 steps, 8,192 worlds
```

## What to remember

![from the world as it is to the world as it should be](images/what-to-remember.svg)

*from the world as it is to the world as it should be*

To sum up. A planner gets a goal, not a list of steps. For each action, it knows what the action needs, and what it changes. Then it searches through the worlds that it can reach, until the goal is true. The right order comes out by itself. If there is no plan, it finds that out too. But the number of worlds grows fast, so large tasks have to be split up. When you hear later that an AI agent makes a plan, remember the robot and its suitcase.

```text
open the suitcase
wash the shirt
dry the shirt
pack the shirt
pack the book
close the suitcase
6 steps, 16 different worlds looked at, the plan works: True
```

## Everything the demo prints

```text
What the robot sees and what it shall do
  now:  book clean, shirt dirty, suitcase closed
  goal: book packed, shirt packed, suitcase closed

What the robot can do
  open the suitcase    needs: nothing; then: suitcase open
  close the suitcase   needs: suitcase open; then: suitcase closed
  wash the shirt       needs: shirt dirty; then: shirt wet
  dry the shirt        needs: shirt wet; then: shirt clean
  pack the shirt       needs: shirt clean, suitcase open; then: shirt packed

Only some of it is possible now
  open the suitcase, wash the shirt

The plan
  open the suitcase
  wash the shirt
  dry the shirt
  pack the shirt
  pack the book
  close the suitcase
  6 steps, 16 different worlds looked at, the plan works: True

A plan in the wrong order
  close the suitcase before everything else: works: False

A goal that cannot be reached
  a sun hat that is not in the house: None, after 16 worlds

More things to pack
  2 dirty shirts: 8 steps, 32 worlds
  4 dirty shirts: 14 steps, 512 worlds
  6 dirty shirts: 20 steps, 8,192 worlds
```

[Back to the project](../README.md)
