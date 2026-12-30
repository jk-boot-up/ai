# Looking Inside: the story

**A network is not a locked safe. You can open it, and ask a single unit: when do you call, what do you look at, and what would happen without you?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A closed box?

![we know every number, but not what it means](images/a-closed-box.svg)

*we know every number, but not what it means*

People often say that a neural network is a closed box, and nobody knows what happens in it. That is only half true. We know every single number. Our small network has about eighteen hundred of them, and it reads ninety-seven percent of the handwritten digits correctly. The numbers are not secret. They just do not tell us anything, like a letter in a foreign language. So we do what a doctor does. We listen, take a picture, and press somewhere to see what happens. In the middle of the network, there are twenty-four units. Let us get to know one of them.

```text
1,810 numbers, and 97% of the new digits are right
```

## When does it call?

![one has a clear task, others do a bit of everything](images/when-does-it-call.svg)

*one has a clear task, others do a bit of everything*

Each unit calls more or less loudly for every picture. So we show the network all the digits, and take the fifty pictures for which one unit calls the loudest. What do they have in common? Ninety-eight percent of them show a three! It looks as if we had found the unit for the three. Lovely, but let us not be too quick. We look at another one, and its fifty loudest pictures show five different digits. Most units are like that. They do not have one single task, but help a little in several places, as in a small company where everybody does everything.

```text
of the 50 pictures for which one unit calls the loudest, 98% show a 3
another one calls for 5 different digits
```

## What does it look at?

![green: it wants to see something here, red: it does not](images/what-does-it-look-at.svg)

*green: it wants to see something here, red: it does not*

Now we want to know what this unit looks for. It is connected to each of the sixty-four dots. Some connections are positive: if it is dark here, I call louder. Others are negative: if it is dark here, I keep quiet. We draw both, each one in its own place. At the top, there is a curve. On the right, it goes on downwards. On the left, where a three is open, it does not want to see anything. Nobody has told it what a three looks like. It has found out for itself what to look for, and also what must not be there.

```text
....##..
..#..#..
.#--#...
..-##--.
.--##.-.
..-..#..
.....##.
........
```

## Switch it off

![it calls for the three, but the eight needs it](images/switch-it-off.svg)

*it calls for the three, but the eight needs it*

So is this really the unit for the three? We put it to the test, and switch it off. All the other units stay as they are. Overall, the network drops from ninety-seven to eighty-nine percent. And which digit suffers the most? Not the three, but the eight! Forty percent of the eights are no longer recognised. We would never have guessed that. But if you think about it, it makes sense. An eight is a three that has been closed on the left. Both share the same curves. So what a unit calls for, and what it is needed for, are two different things.

```text
all digits: 97% right before, 89% after
the 8 loses the most: 40% of them are no longer recognised
```

## What it knows without being asked

![always compare with one that knows nothing](images/what-it-knows-without-being-asked.svg)

*always compare with one that knows nothing*

Can the network do more than it was taught? We ask whether a digit is even or odd. Nobody has ever told it anything about that. But from the calls of its units, it can be read off with a simple straight line, and that is right in ninety-two percent of all cases. Impressive! Or is it? A good doctor compares with a healthy person. We take a network that has learned nothing at all, and do the same. Eighty-eight percent! So most of it was already in the pictures, and the learning only added a little. Without this comparison, we would have fooled ourselves.

```text
even or odd can be read off the units: 92% right
off a network that has learned nothing: 88% right
nobody had ever told it anything about even and odd
```

## Turn the knob

![the picture stays, and the answer changes](images/turn-the-knob.svg)

*the picture stays, and the answer changes*

Finally, we do not only want to watch, but to take part. We show the network many ones. While it is calculating, we push its units a little in the direction of the seven. The picture stays the same. Without a push, it says one, every time. With a small push, it wavers. With a stronger one, eighty percent are a seven for it, and then all of them. So we have found a knob with a meaning. The same is done with large language models. There are directions in them for politeness, or for a certain topic, and you can turn them up or down.

```text
pushed by 0: 100% are a 1,   0% are a 7
pushed by 2:  37% are a 1,  27% are a 7
pushed by 4:   0% are a 1,  80% are a 7
pushed by 8:   0% are a 1, 100% are a 7
```

## What to remember

![examine it like a doctor](images/what-to-remember.svg)

*examine it like a doctor*

To sum up. A network can be examined. See when a unit calls, and draw what it looks at. Then switch it off, because only that shows what it is needed for. Something may be readable without being used, so compare with a network that has learned nothing. And with a push in the right direction, you can change the answer. In large models, a single unit usually has many tasks at once, and that makes it difficult. There is a way of untangling them, and in the next version, we train a small helper that does exactly that.

```text
all digits: 97% right before, 89% after
the 8 loses the most: 40% of them are no longer recognised
```

## Everything the demo prints

```text
A closed box
  1,810 numbers, and 97% of the new digits are right

When does it call
  of the 50 pictures for which one unit calls the loudest, 98% show a 3
  another one calls for 5 different digits

What does it look at
  ....##..
  ..#..#..
  .#--#...
  ..-##--.
  .--##.-.
  ..-..#..
  .....##.
  ........

Switch it off
  all digits: 97% right before, 89% after
  the 8 loses the most: 40% of them are no longer recognised

What it knows without being asked
  even or odd can be read off the units: 92% right
  off a network that has learned nothing: 88% right
  nobody had ever told it anything about even and odd

Turn the knob
  pushed by 0: 100% are a 1,   0% are a 7
  pushed by 2:  37% are a 1,  27% are a 7
  pushed by 4:   0% are a 1,  80% are a 7
  pushed by 8:   0% are a 1, 100% are a 7
```

[Back to the project](../README.md)
