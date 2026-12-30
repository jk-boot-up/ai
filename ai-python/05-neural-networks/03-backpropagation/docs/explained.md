# Backpropagation: the story

**The cake is too dark. Who is to blame, and by how much? Walk back through the kitchen, and ask everybody once.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The cake is too dark

![wanted was ten, so it is two too dark](images/the-cake-is-too-dark.svg)

*wanted was ten, so it is two too dark*

Three cooks bake a cake. The first one takes two cups of flour and makes four cups of dough out of it. The next puts it into the oven, with heat number three. In the end, the cake is twelve dark. But the guests wanted ten! So it is two too dark. Now everybody asks: whose fault was it? Was there too much flour, or was the oven too hot? And above all, who has to change what, and by how much? It is just the same in a network. Many weights work one after another, and in the end, the answer is wrong.

```text
forwards: flour 2, dough 4, with heat 3 the cake is 12 dark; wanted 10, so 2 too much
backwards: one more heat makes it 4 darker, one more dough 3, one more flour 2 times 3 = 6
```

## Walk back through the kitchen

![one more flour makes it six darker](images/walk-back-through-the-kitchen.svg)

*one more flour makes it six darker*

We walk back through the kitchen, from the end to the beginning. First to the oven. If the heat is one higher, the cake becomes four darker, because there are four cups of dough. If there is one more dough, it becomes three darker, because of the heat. Now one step further back, to the flour. One more flour makes two more dough. And each dough makes the cake three darker. Two times three is six. We did not have to bake the cake again. We only multiplied along the way.

```text
forwards: flour 2, dough 4, with heat 3 the cake is 12 dark; wanted 10, so 2 too much
backwards: one more heat makes it 4 darker, one more dough 3, one more flour 2 times 3 = 6
```

## Every weight gets its blame

![numbers walk forwards, blame walks back](images/every-weight-gets-its-blame.svg)

*numbers walk forwards, blame walks back*

In a network, it is the same, only with more cooks. The numbers walk forwards to the answer. The answer is a bit too high. This mistake walks back. Each neuron in the middle gets blame, as much as its weight has carried forward. Then it passes the blame on to the weights before it. In the end, each weight knows its own share: plus zero point zero zero four, minus zero point zero two. Is that right? We checked it. We moved each weight a tiny bit, and looked at what happens. Both ways agree to the sixth digit.

```text
the first weights: +0.0039, -0.0198, +0.0060
by trying each:    +0.0039, -0.0198, +0.0060
the largest difference anywhere: less than one in a million
```

## Why this is so great

![two walks, for any number of weights](images/why-this-is-so-great.svg)

*two walks, for any number of weights*

Why don't we simply try every weight? Because it takes for ever. For each weight, you have to send everything through the network twice, once with a little more, and once with a little less. With a million weights, that makes two million walks, for one single small step of learning. With the blame that walks back, it is one walk forwards, and one back. That is all, no matter how many weights there are! Without this trick, there would be no speech recognition, no image programs, and no language models.

```text
       13 weights: by trying        26 walks, with blame 1 forwards and 1 back
   10,000 weights: by trying    20,000 walks, with blame 1 forwards and 1 back
1,000,000 weights: by trying 2,000,000 walks, with blame 1 forwards and 1 back
```

## The network solves the puzzle

![forwards, backwards, and a small step](images/the-network-solves-the-puzzle.svg)

*forwards, backwards, and a small step*

Now we let the network learn by itself. Do you remember the light with the two switches? We begin with random weights. Forwards, look at the mistake, walk back with the blame, and move every weight a tiny step against its blame. Then again. At the start, the surprise is zero point seven five, which is worse than guessing. After a hundred rounds, it is half of that. After two thousand, it is almost zero. The answers are zero, one, one, zero. Nobody has set a weight by hand. It found the solution alone!

```text
surprise: 0.75 at the start, 0.38 after 100 rounds, 0.003 after 2,000
answers: 0.00, 1.00, 1.00, 0.00; right would be 0, 1, 1, 0
```

## More neurons, more bends

![it finds out by itself how to bend](images/more-neurons-more-bends.svg)

*it finds out by itself how to bend*

And it can do more than switches. Do you remember the two villages along the bent river? With one single hidden neuron, the network is right for ninety percent of the new houses. More is not possible with a straight line. With three hidden neurons, the border can already bend, and it is right for ninety-eight percent. With sixteen, it is ninety-nine. We did not have to tell it that the river is bent. We did not have to invent any new columns. The hidden neurons have found the right view by themselves.

```text
 1 hidden neurons: 90% right on new houses
 3 hidden neurons: 98% right on new houses
16 hidden neurons: 99% right on new houses
```

## What to remember

![the heartbeat of all networks](images/what-to-remember.svg)

*the heartbeat of all networks*

To sum up. To learn, a network must know which weight is to blame for a mistake, and by how much. For that, the mistake walks back from the answer to the beginning. Along the way, the slopes are multiplied, and each weight gets its share. One walk back is enough for all of them, even for a billion weights. Then every weight takes a small step against its blame. Forwards, backwards, a small step, and again. Remember this rhythm. Everything that comes from now on learns like that.

```text
forwards: flour 2, dough 4, with heat 3 the cake is 12 dark; wanted 10, so 2 too much
backwards: one more heat makes it 4 darker, one more dough 3, one more flour 2 times 3 = 6
```

## Everything the demo prints

```text
A cake with three cooks
  forwards: flour 2, dough 4, with heat 3 the cake is 12 dark; wanted 10, so 2 too much
  backwards: one more heat makes it 4 darker, one more dough 3, one more flour 2 times 3 = 6

Blame for every weight
  the first weights: +0.0039, -0.0198, +0.0060
  by trying each:    +0.0039, -0.0198, +0.0060
  the largest difference anywhere: less than one in a million

One walk back is enough
         13 weights: by trying        26 walks, with blame 1 forwards and 1 back
     10,000 weights: by trying    20,000 walks, with blame 1 forwards and 1 back
  1,000,000 weights: by trying 2,000,000 walks, with blame 1 forwards and 1 back

The light with two switches
  surprise: 0.75 at the start, 0.38 after 100 rounds, 0.003 after 2,000
  answers: 0.00, 1.00, 1.00, 0.00; right would be 0, 1, 1, 0

Two villages along a river
   1 hidden neurons: 90% right on new houses
   3 hidden neurons: 98% right on new houses
  16 hidden neurons: 99% right on new houses
```

[Back to the project](../README.md)
