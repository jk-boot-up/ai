# Low-Rank Adaptation: the story

**If you need a coat for the winter, you do not grow new skin. You put something on. A finished model can do that, too.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A finished network

![good at the old, bad at the new](images/a-finished-network.svg)

*good at the old, bad at the new*

Winter is coming, and you are cold. What do you do? You do not grow new skin. You put on a coat. With finished models, for a long time, people tried to do the harder thing. If a model was to learn something new, all of its weights were changed. Our small network has three thousand of them. In its old job, it is almost perfect. In a new, related job, its error is one hundred and fifty times as large. And we have only one hundred and fifty examples for it. Can it learn that, without being rebuilt completely?

```text
3,000 weights; error in the old task 0.002, in the new one 0.299
```

## Two narrow tables

![squeezed through a narrow place](images/two-narrow-tables.svg)

*squeezed through a narrow place*

The idea is this. The large table stays just as it is. Next to it, we put a small add-on. The large table has forty rows and sixty columns, so two thousand four hundred numbers. The add-on consists of two narrow tables. One leads from forty down to only two, and the other one from two back up to sixty. Together, that is two hundred numbers. The new knowledge has to squeeze through this narrow place. And one of the two begins with nothing but zeros. So at first, the coat weighs nothing, and the model behaves exactly as before.

```text
a table of 40 by 60 has 2,400 numbers; 40 by 2 and 2 by 60 have 200
at first, nothing has changed: True
```

## Who learns best?

![less room, and fewer mistakes](images/who-learns-best.svg)

*less room, and fewer mistakes*

Now three of them compete, with the same one hundred and fifty examples. A new network that starts from nothing has an error of zero point one one. The finished one, if all weights may change, comes to about zero point zero five. That is better, because it already knew something. And with only the add-on, it is zero point zero zero six. That is almost eight times better, with a tenth of the weights! How can less be more? Whoever may change everything also learns every accident in the few examples. The narrow coat has no room for that.

```text
a new network from nothing  3,000 weights learn, error 0.109
change all weights          3,000 weights learn, error 0.047
only the add-on               340 weights learn, error 0.006
```

## How narrow?

![too narrow, just right, and too wide](images/how-narrow.svg)

*too narrow, just right, and too wide*

How narrow should it be? With a width of one, the error is still large. One single direction is not enough for the change. With two, it is smallest. That is no accident, because our new task really differs from the old one in only two directions. With four, it hardly gets any worse. With sixteen, there are almost as many weights as in the network itself, and the error is five times as large. So you do not know the right width beforehand. But one thing helps: related tasks usually differ in only a few directions.

```text
 1 wide:   170 weights, error 0.084
 2 wide:   340 weights, error 0.006
 4 wide:   680 weights, error 0.008
16 wide: 2,720 weights, error 0.031
```

## Off with the coat

![off again, or for ever](images/off-with-the-coat.svg)

*off again, or for ever*

And what about the old task? If all the weights have been changed, the old model is gone. But with the add-on, you just take the coat off again. The error in the old task is exactly as before, because nobody has touched the large tables. Or you do the opposite. If you want to wear the coat for ever, you melt it in. The add-on is added to the large table once, and then it disappears. The answers stay the same, and there is no more extra work. So you can choose: change it any time, or as fast as before.

```text
taken off: error in the old task 0.002, as before
melted in: the same answers True, and no extra table any more
```

## How does it learn?

![the walls stay, the shelf changes](images/how-does-it-learn.svg)

*the walls stay, the shelf changes*

How do the narrow tables know what they have to do? As always, with slopes. For the large table, we work out in which direction it would have to change. But then we do not change it. We hand the wish on to the two narrow ones. It is like a landlord who says, you may not move the walls, but you may put up a shelf. One little detail matters here. If both tables began with zeros, no wish would get through, and nothing would ever happen. So one begins with zeros, and the other one with chance.

```text
a table of 40 by 60 has 2,400 numbers; 40 by 2 and 2 by 60 have 200
at first, nothing has changed: True
```

## What to remember

![put something on, and stay the same](images/what-to-remember.svg)

*put something on, and stay the same*

To sum up. A finished model does not have to be rebuilt in order to learn something new. The large tables stay frozen, and beside them, two narrow ones learn. That needs only a small part of the weights, and with few examples, it is often even better. You can take the add-on off again, or melt it in. The most practical thing is still to come, though. A coat weighs almost nothing, so you can have several of them. In the next project, one single model serves three customers, and puts on a different cap for each of them.

```text
a new network from nothing  3,000 weights learn, error 0.109
change all weights          3,000 weights learn, error 0.047
only the add-on               340 weights learn, error 0.006
```

## Everything the demo prints

```text
A finished network
  3,000 weights; error in the old task 0.002, in the new one 0.299

Two narrow tables
  a table of 40 by 60 has 2,400 numbers; 40 by 2 and 2 by 60 have 200
  at first, nothing has changed: True

Learn with 150 examples
  a new network from nothing  3,000 weights learn, error 0.109
  change all weights          3,000 weights learn, error 0.047
  only the add-on               340 weights learn, error 0.006

How narrow
   1 wide:   170 weights, error 0.084
   2 wide:   340 weights, error 0.006
   4 wide:   680 weights, error 0.008
  16 wide: 2,720 weights, error 0.031

Take it off, or melt it in
  taken off: error in the old task 0.002, as before
  melted in: the same answers True, and no extra table any more
```

[Back to the project](../README.md)
