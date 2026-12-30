# Many Visitors at the Same Time: the story

**Twelve guests, one small cook, and everybody gets a letter at every step. And what happens if somebody simply leaves?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A small cook

![one step, one letter](images/a-small-cook.svg)

*one step, one letter*

Meet our cook. It is a tiny network with about forty thousand weights, and it has learned six recipes by heart. If you ask for tea, it says: wait three minutes. It does not say that in one go, but letter by letter, just as large language models write word by word. One step of the model, one letter. And for each guest, it keeps a single row of numbers in mind, which says how far it has got. That is the important thing. If every guest has a row of their own, you can put several rows underneath each other, and work on all of them at once.

```text
39,705 weights, 6 recipes, one letter in each step
tea: Wait three minutes.
```

## Twelve guests

![eight at one table, and the same answers](images/twelve-guests.svg)

*eight at one table, and the same answers*

Twelve guests come, one soon after the other. Some want a cake, which has a long recipe, and others only an egg. If only one of them may sit at the table, the evening takes five hundred and ten steps. The first letter comes after about two hundred and fifty. With four at the table, it is only a hundred and sixty-four steps. And with eight, a hundred and twenty-three, and the first letter is there after three or four. After every step, whoever has finished gets up, and the next one sits down. Does the food suffer? No. Everybody gets letter for letter the same answer as alone.

```text
1 at the table: 510 steps, the first letter comes after 249.0 steps
4 at the table: 164 steps, the first letter comes after 28.8 steps
8 at the table: 123 steps, the first letter comes after 3.4 steps
everybody gets the same answer as alone: yes
```

## Letter by letter

![each letter is sent on its way at once](images/letter-by-letter.svg)

*each letter is sent on its way at once*

What does a guest see of all this? As soon as there is a letter, it is put into their letterbox, and they take it out straight away. After one step, there is a W. After six, wait, and the beginning of the next word. After nineteen, the whole sentence is there. In the program, the guest is waiting, but without holding anybody up. While they wait, the kitchen goes on working. It is like in a restaurant where the waiter brings each course as soon as it is ready. Nobody sits in front of an empty table for an hour.

```text
after  1 steps: W
after  6 steps: Wait t
after 19 steps: Wait three minutes.
```

## Somebody leaves

![no recipes for empty chairs](images/somebody-leaves.svg)

*no recipes for empty chairs*

Somebody has ordered a cake, and somebody else is waiting for tea. There is only one seat. The recipe for the cake is long, and so the tea is not ready until step a hundred and twenty-nine. But what if the cake guest loses patience, and closes the window after ten steps? A careless kitchen would go on writing the whole recipe, for an empty chair. Ours checks before every step who is still there. The seat becomes free, and the tea is ready after thirty steps. With large models, that saves real money, because people close windows all the time.

```text
the cake guest stays: the tea is ready after 129 steps
the cake guest leaves after 10 steps: the tea is ready after 30 steps
```

## A full waiting room

![an honest no is better than an endless wait](images/a-full-waiting-room.svg)

*an honest no is better than an endless wait*

And then the bus arrives. Thirty people want an egg at the same moment. There is room for ten in the waiting room. What about the others? You could squeeze all of them in. But then they would wait for ever, become angry, and ask again, and that makes it worse still. So the kitchen says straight away: sorry, we are full, please come back in a moment. Twenty of them hear that, at once, and not only after ten minutes. That is not impolite. It is the honest answer, and the ten who are inside are served quickly.

```text
30 come at once, there is room for 10: 20 are told straight away that it is full
```

## What to remember

![together, at once, and with an honest no](images/what-to-remember.svg)

*together, at once, and with an honest no*

To sum up. A model can work for many visitors in one step, if each of them has a row of numbers of their own. After every step, some get up, and others sit down. Each letter is sent off at once. If somebody leaves, stop their work, and if it is full, say so immediately. The answers are the same as if everybody had been alone. Now the kitchen is running, day and night. But the guests of today are not those of last year. How do you notice that the world outside has changed, before the first complaints arrive?

```text
1 at the table: 510 steps, the first letter comes after 249.0 steps
4 at the table: 164 steps, the first letter comes after 28.8 steps
8 at the table: 123 steps, the first letter comes after 3.4 steps
everybody gets the same answer as alone: yes
```

## Everything the demo prints

```text
A small cook
  39,705 weights, 6 recipes, one letter in each step
  tea: Wait three minutes.

Twelve guests
  1 at the table: 510 steps, the first letter comes after 249.0 steps
  4 at the table: 164 steps, the first letter comes after 28.8 steps
  8 at the table: 123 steps, the first letter comes after 3.4 steps
  everybody gets the same answer as alone: yes

Letter by letter
  after  1 steps: W
  after  6 steps: Wait t
  after 19 steps: Wait three minutes.

Somebody leaves
  the cake guest stays: the tea is ready after 129 steps
  the cake guest leaves after 10 steps: the tea is ready after 30 steps

A full waiting room
  30 come at once, there is room for 10: 20 are told straight away that it is full
```

[Back to the project](../README.md)
