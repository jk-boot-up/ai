# The Agent Loop: the story

**Your key is gone, and the flat is strange. No plan will help you. But if you look, think, and go on from there, you find it in nine steps.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A strange flat

![you only see what is in front of you](images/a-strange-flat.svg)

*you only see what is in front of you*

You are looking after a friend's flat, and you have lost the key. You are standing in the hall. There is a coat, and a shoe rack. One door leads to the kitchen, and one to the living room. You do not know what comes after that. And that is the point: you only see what is in front of you. There are four rooms with ten places, but nobody has told you. Most programs know from the beginning what they have to do. Our seeker does not. It has to find out while it is looking, just like you. Such a program is called an agent.

```text
I am in the hall, there are doors to: kitchen, living room
here I can look into: coat, shoe rack
there are 4 rooms and 10 places, but I do not know that yet
```

## A fixed plan

![a plan that does not look where it is going](images/a-fixed-plan.svg)

*a plan that does not look where it is going*

First, we try it with a plan. Somebody writes down every step at home: search the hall, then the kitchen, from there into the living room, and at last the bedroom. Thirteen steps, neatly in order. Then the plan is carried out, whatever happens. And the key is not found. Why? There is no door from the kitchen to the living room. So the seeker walks into the wall, and does not notice it. It goes on looking for a sofa in the kitchen. All the steps after that are useless. It is like following an old map, and simply driving on when the bridge is gone.

```text
13 steps, and the key was not found
```

## Think, act, look

![every result decides about the next step](images/think-act-look.svg)

*every result decides about the next step*

Now we do it differently. Take only one step, and then look at what came of it. In the pocket of the coat is a note: I had it when I was cooking. Aha! So off to the kitchen. In the drawer are only spoons. In the fridge, of all places, is another note: I was tired, and went to lie down. So to the bedroom! That means going back through the hall and the living room. Nothing in the bed. And on the bedside table is the key. Nine steps. Every result has decided about the next step. Think, act, look, and again from the start. That is the whole loop.

```text
I have not looked there yet: look coat -> a note: I had it when I was cooking
the note points to the kitchen: go kitchen -> now in the kitchen
I have not looked there yet: look drawer -> spoons
I have not looked there yet: look fridge -> a note: I was tired, and went to lie down
the note points to the bedroom: go hall -> now in the hall
the note points to the bedroom: go living room -> now in the living room
the note points to the bedroom: go bedroom -> now in the bedroom
I have not looked there yet: look bed -> nothing
I have not looked there yet: look bedside table -> the key
9 steps, and the key was found
```

## A door is locked

![bad news is also a result](images/a-door-is-locked.svg)

*bad news is also a result*

And if something goes wrong? This time, the bedroom is locked. The seeker rattles at the door, and reads the result: that does not work. It remembers that, and does not try again. It looks in the living room, on the sofa and on the shelf. Then it remembers that it has left something out, and goes all the way back through the hall to the kitchen. After thirteen steps, there is nothing left, and it says: I have looked everywhere. It has not found the key. But it was not at a loss, it did not run in circles, and it told the truth at the end. You cannot ask for more behind a locked door.

```text
go bedroom -> that does not work
after that: look sofa
then it goes back: go hall, go kitchen
after 13 steps it stops, and says honestly: I have looked everywhere
```

## Without a memory

![into the coat, into the coat, into the coat](images/without-a-memory.svg)

*into the coat, into the coat, into the coat*

One more experiment. We take away the seeker's memory. It still thinks and acts, but it forgets each time what it has just done. So it looks into the coat, and finds the note. Then it looks into the coat. And then into the coat. It would do that until tomorrow. That really happens with agents, and with a paid model, every round costs money. That is why there is a limit. After twenty steps, it is over, whether there is a key or not. A good loop therefore has three things: a memory of what has been done, a goal, and an emergency brake.

```text
look coat, look coat, look coat, look coat ...
after 20 steps, the limit stops it
```

## What to remember

![think, act, look, and know when to stop](images/what-to-remember.svg)

*think, act, look, and know when to stop*

To sum up. An agent is a program in a loop. It looks at what is there, thinks about it, takes one step, and looks at the result. A fixed plan is fine if you know everything beforehand. If you do not, plan only the next step. Read bad results as well, and remember them. Write down what has been done, so that nothing is repeated. And set a limit. Our seeker thinks with a few simple rules that we have written for it. It could never do anything but look for keys. In the next version, a language model takes over the thinking, and the loop stays the same.

```text
I have not looked there yet: look coat -> a note: I had it when I was cooking
the note points to the kitchen: go kitchen -> now in the kitchen
I have not looked there yet: look drawer -> spoons
I have not looked there yet: look fridge -> a note: I was tired, and went to lie down
the note points to the bedroom: go hall -> now in the hall
the note points to the bedroom: go living room -> now in the living room
the note points to the bedroom: go bedroom -> now in the bedroom
I have not looked there yet: look bed -> nothing
I have not looked there yet: look bedside table -> the key
9 steps, and the key was found
```

## Everything the demo prints

```text
A strange flat
  I am in the hall, there are doors to: kitchen, living room
  here I can look into: coat, shoe rack
  there are 4 rooms and 10 places, but I do not know that yet

A fixed plan
  13 steps, and the key was not found

Think, act, look
  I have not looked there yet: look coat -> a note: I had it when I was cooking
  the note points to the kitchen: go kitchen -> now in the kitchen
  I have not looked there yet: look drawer -> spoons
  I have not looked there yet: look fridge -> a note: I was tired, and went to lie down
  the note points to the bedroom: go hall -> now in the hall
  the note points to the bedroom: go living room -> now in the living room
  the note points to the bedroom: go bedroom -> now in the bedroom
  I have not looked there yet: look bed -> nothing
  I have not looked there yet: look bedside table -> the key
  9 steps, and the key was found

A door is locked
  go bedroom -> that does not work
  after that: look sofa
  then it goes back: go hall, go kitchen
  after 13 steps it stops, and says honestly: I have looked everywhere

Without a memory
  look coat, look coat, look coat, look coat ...
  after 20 steps, the limit stops it
```

[Back to the project](../README.md)
