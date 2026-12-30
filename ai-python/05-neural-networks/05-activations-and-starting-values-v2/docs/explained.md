# Activations and Starting Values with PyTorch: the story

**Hang an ear on every layer, and hear where the signal is lost. And find the neurons that have fallen asleep.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## It does not learn

![before you turn the knobs, listen](images/it-does-not-learn.svg)

*before you turn the knobs, listen*

You have built a deep network. Twelve hidden layers, forty-six thousand weights, and everything looks right. You press the button, and nothing happens. The loss stays where it is, minute after minute. What now? Most people begin to turn all the knobs at random. A good mechanic does something else. Before he takes a screwdriver, he listens to the engine. In our case, that is even easy. We can hang an ear on every layer, and hear how strong the signal is that comes through.

```text
12 hidden layers, 46,017 weights
```

## Hang an ear on every layer

![a healthy network is equally loud everywhere](images/hang-an-ear-on-every-layer.svg)

*a healthy network is equally loud everywhere*

We send some examples through and write down what each ear hears. With small starting weights, almost nothing is left after one layer, and in the middle there is silence. With large ones, it is a roar: thousands in the middle, and an explosion at the end. With a good start, it is zero point six after the first layer, zero point six in the middle, and zero point six at the end. That is what a healthy network sounds like. It takes only a few seconds to check this.

```text
small  start: 0.0064 after one layer, gone in the middle, gone at the end
good   start: 0.64 after one layer, 0.6 in the middle, 0.61 at the end
large  start: 0.64 after one layer, 3.5e+03 in the middle, exploded at the end
```

## Listen to the way back

![with the sigmoid, the front layers hear nothing](images/listen-to-the-way-back.svg)

*with the sigmoid, the front layers hear nothing*

The way forwards is only half of it. On the way back, the blame must reach the first layer, or it learns nothing. So we measure how much arrives. With the sigmoid, there is a quarter at the last layer, and at the first one, nothing at all. The front of the network does not even know that something went wrong. With tanh, relu and a newer one called gelu, about zero point zero two to zero point zero three arrives. That is not much, but it is enough.

```text
sigmoid  first layer gone, last layer 0.25
tanh     first layer 0.019, last layer 0.026
relu     first layer 0.028, last layer 0.85
gelu     first layer 0.03, last layer 0.3
```

## Who learns?

![0.69 means tossing a coin](images/who-learns.svg)

*0.69 means tossing a coin*

Now we let all of them learn, and the ears were right. The sigmoid stays at zero point six nine. Keep this number in mind! With yes and no, it means that the network is just tossing a coin. Relu with a start that was too small stays there, too. Tanh, relu and gelu with a good start all go down to zero. So we could have known the result before the training, only by listening. That saves hours, and with large models, even weeks.

```text
sigmoid  good   surprise 0.70 at the start, 0.69 after 200 rounds
tanh     good   surprise 0.70 at the start, 0.00 after 200 rounds
relu     small  surprise 0.69 at the start, 0.69 after 200 rounds
relu     good   surprise 0.60 at the start, 0.00 after 200 rounds
gelu     good   surprise 0.66 at the start, 0.00 after 200 rounds
```

## Neurons that are asleep

![large steps put neurons to sleep](images/neurons-that-are-asleep.svg)

*large steps put neurons to sleep*

There is one more illness, and only relu gets it. It says zero to everything below zero. What if a neuron is below zero for every single example? Then it always says zero, gets no blame, and so it can never change. It has fallen asleep, and will never wake up. At the start, twelve percent are asleep. With small steps while learning, there are even fewer afterwards. With steps twenty times as large, it is thirty percent. They were kicked so hard that they landed in the dark. Gelu has a round corner, and lets a little through.

```text
steps of 0.05: 12% asleep before, 4% after; surprise 0.00
steps of 1.0 : 12% asleep before, 30% after; surprise 0.00
```

## What to remember

![listen first, then turn the knobs](images/what-to-remember.svg)

*listen first, then turn the knobs*

To sum up. If a deep network does not learn, do not guess, but listen. Hang an ear on every layer, and check whether the signal stays equally loud. Then look at whether the blame arrives at the first layer. Take a good start, and relu or gelu in the hidden layers. If too many neurons are asleep, take smaller steps. And if the loss stays at zero point six nine, you know that the network is only tossing a coin. Five minutes of listening can save you a week of waiting.

```text
small  start: 0.0064 after one layer, gone in the middle, gone at the end
good   start: 0.64 after one layer, 0.6 in the middle, 0.61 at the end
large  start: 0.64 after one layer, 3.5e+03 in the middle, exploded at the end
```

## Everything the demo prints

```text
A deep network
  12 hidden layers, 46,017 weights

An ear on every layer
  small  start: 0.0064 after one layer, gone in the middle, gone at the end
  good   start: 0.64 after one layer, 0.6 in the middle, 0.61 at the end
  large  start: 0.64 after one layer, 3.5e+03 in the middle, exploded at the end

Where the blame arrives
  sigmoid  first layer gone, last layer 0.25
  tanh     first layer 0.019, last layer 0.026
  relu     first layer 0.028, last layer 0.85
  gelu     first layer 0.03, last layer 0.3

Who learns
  sigmoid  good   surprise 0.70 at the start, 0.69 after 200 rounds
  tanh     good   surprise 0.70 at the start, 0.00 after 200 rounds
  relu     small  surprise 0.69 at the start, 0.69 after 200 rounds
  relu     good   surprise 0.60 at the start, 0.00 after 200 rounds
  gelu     good   surprise 0.66 at the start, 0.00 after 200 rounds

Neurons that are asleep
  steps of 0.05: 12% asleep before, 4% after; surprise 0.00
  steps of 1.0 : 12% asleep before, 30% after; surprise 0.00
```

[Back to the project](../README.md)
