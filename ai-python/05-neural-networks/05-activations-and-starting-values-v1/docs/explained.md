# Activations and Starting Values: the story

**A whisper goes through twenty children. Does it arrive, does it die away, or does it become a scream?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Twenty children in a row

![does the word arrive?](images/twenty-children-in-a-row.svg)

*does the word arrive?*

Twenty children sit in a row. The first one whispers a word into the ear of the next, who passes it on, and so on. If each child whispers a little more softly than the one before, nobody hears anything at the end. If each one speaks a little louder, the last one is screaming. Only if everybody passes it on just as loudly does the word arrive. A deep network is such a row. Each layer passes its numbers on to the next one. For a long time, this was the reason why deep networks did not learn.

```text
too small   weights of 0.02: 0.167 after one layer, 0.000 after five, gone after twenty
too large   weights of 0.30: 2.498 after one layer, 192.543 after five, exploded after twenty
just right  weights of 0.10: 0.833 after one layer, 0.792 after five, 0.858 after twenty
```

## Too soft, too loud

![small differences in each layer add up](images/too-soft-too-loud.svg)

*small differences in each layer add up*

We try it with twenty layers. The weights begin as random numbers, but how large should they be? If they are too small, a sixth of the signal is left after one layer. After five, it is less than a thousandth, and after twenty, it is gone. If they are too large, it is two point five after the first layer, and almost two hundred after five. After twenty, it has exploded. In between, there is a size at which the signal stays as strong as it was. It depends on how many inputs a neuron has.

```text
too small   weights of 0.02: 0.167 after one layer, 0.000 after five, gone after twenty
too large   weights of 0.30: 2.498 after one layer, 192.543 after five, exploded after twenty
just right  weights of 0.10: 0.833 after one layer, 0.792 after five, 0.858 after twenty
```

## Three ways to bend

![the sigmoid is the flattest of the three](images/three-ways-to-bend.svg)

*the sigmoid is the flattest of the three*

The bend in each neuron matters as well. For a long time, people used the sigmoid. It squeezes every number into the space between zero and one. Its brother, the tanh, squeezes between minus one and one. And then there is relu, which is as simple as it can be: whatever is below zero becomes zero, and the rest stays as it is. The important thing is how steep they are. The sigmoid is flat almost everywhere, and even at its best place, its slope is only a quarter.

```text
a number       -4     -1      0      1      4
sigmoid      0.02   0.27   0.50   0.73   0.98
tanh        -1.00  -0.76   0.00   0.76   1.00
relu         0.00   0.00   0.00   1.00   4.00
steepest slope: sigmoid 0.25, tanh 1, relu 1
```

## The blame gets lost

![with the sigmoid, the first layers hear nothing](images/the-blame-gets-lost.svg)

*with the sigmoid, the first layers hear nothing*

Why is it so important how steep it is? Because of the way back. The blame for a mistake walks from the end to the beginning, and in each layer it is multiplied by the slope of the bend. With the sigmoid, at most a quarter is left each time. After twenty layers, nothing at all arrives. So the first layers never find out what they did wrong, and they learn nothing. With tanh, a fifth arrives. And with relu, all of it does, because its slope is one, wherever something gets through.

```text
sigmoid  good starting values: 0.236 at the last layer, gone at the first
tanh     good starting values: 0.984 at the last layer, 0.197 at the first
relu     good starting values: 1.019 at the last layer, 1.067 at the first
```

## Who begins to learn?

![0.69 is no better than guessing](images/who-begins-to-learn.svg)

*0.69 is no better than guessing*

Now to the real test. The same network with six hidden layers should learn to tell a village from the farms around it. If all weights begin at zero, nothing happens, because all neurons do the same, and nobody can break out. With weights that are too small, nothing happens either. With good starting values, but the sigmoid, it is still no better than guessing. With tanh or relu, the surprise falls to almost zero. It is the same network and the same data. Only the start was different.

```text
all zero, tanh   surprise 0.69 at the start, 0.69 after 300 rounds
too small, relu  surprise 0.69 at the start, 0.69 after 300 rounds
good, sigmoid    surprise 0.78 at the start, 0.69 after 300 rounds
good, tanh       surprise 0.69 at the start, 0.01 after 300 rounds
good, relu       surprise 1.09 at the start, 0.00 after 300 rounds
guessing would be 0.69
```

## Why not simply zero?

![without chance, nobody finds a role](images/why-not-simply-zero.svg)

*without chance, nobody finds a role*

One question comes up again and again. Why don't we simply begin with zero everywhere? That would be neat and fair. But think of a team in which all the players do exactly the same. When something goes wrong, all of them get the same blame. So they all change in the same way, and are still all the same afterwards. A hundred such neurons are worth no more than one. Only small random differences give each of them its own role. Chance is not a makeshift here, it is necessary.

```text
all zero, tanh   surprise 0.69 at the start, 0.69 after 300 rounds
too small, relu  surprise 0.69 at the start, 0.69 after 300 rounds
good, sigmoid    surprise 0.78 at the start, 0.69 after 300 rounds
good, tanh       surprise 0.69 at the start, 0.01 after 300 rounds
good, relu       surprise 1.09 at the start, 0.00 after 300 rounds
guessing would be 0.69
```

## What to remember

![as loud at the end as at the start](images/what-to-remember.svg)

*as loud at the end as at the start*

To sum up. In a deep network, the signal goes through many layers, there and back. If each layer makes it a little weaker or stronger, it dies away or explodes. So begin with random weights of the right size, which depends on the number of inputs. Take a bend that lets the blame through. In the hidden layers, that is nearly always relu. The sigmoid belongs only at the very end. The good news is that the libraries choose good starting values for you. Now you know what they save you from.

```text
too small   weights of 0.02: 0.167 after one layer, 0.000 after five, gone after twenty
too large   weights of 0.30: 2.498 after one layer, 192.543 after five, exploded after twenty
just right  weights of 0.10: 0.833 after one layer, 0.792 after five, 0.858 after twenty
```

## Everything the demo prints

```text
Three ways to bend
  a number       -4     -1      0      1      4
  sigmoid      0.02   0.27   0.50   0.73   0.98
  tanh        -1.00  -0.76   0.00   0.76   1.00
  relu         0.00   0.00   0.00   1.00   4.00
  steepest slope: sigmoid 0.25, tanh 1, relu 1

A whisper through twenty layers
  too small   weights of 0.02: 0.167 after one layer, 0.000 after five, gone after twenty
  too large   weights of 0.30: 2.498 after one layer, 192.543 after five, exploded after twenty
  just right  weights of 0.10: 0.833 after one layer, 0.792 after five, 0.858 after twenty

The blame on its way back
  sigmoid  good starting values: 0.236 at the last layer, gone at the first
  tanh     good starting values: 0.984 at the last layer, 0.197 at the first
  relu     good starting values: 1.019 at the last layer, 1.067 at the first

Who begins to learn
  all zero, tanh   surprise 0.69 at the start, 0.69 after 300 rounds
  too small, relu  surprise 0.69 at the start, 0.69 after 300 rounds
  good, sigmoid    surprise 0.78 at the start, 0.69 after 300 rounds
  good, tanh       surprise 0.69 at the start, 0.01 after 300 rounds
  good, relu       surprise 1.09 at the start, 0.00 after 300 rounds
  guessing would be 0.69
```

[Back to the project](../README.md)
