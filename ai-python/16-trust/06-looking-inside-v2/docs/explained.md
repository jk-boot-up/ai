# Looking Inside a Network: the story

**One unit calls for a cake, a dog, a ship and the sun. That makes no sense at all, until a small helper untangles it.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Twelve things in six units

![six desks for twelve colleagues](images/twelve-things-in-six-units.svg)

*six desks for twelve colleagues*

A small network looks at pictures. There can be twelve things in them: a dog, a ship, snow, a cake, and so on. But inside, it has only six units. How is that supposed to work? One would think that half of the things have to be thrown away. But in the end, practically all the answers are right. The trick is that in most pictures, there are only one or two things. So the network lets them share, like twelve colleagues with six desks, who are hardly ever in the office on the same day. That goes well, as long as not all of them come at once.

```text
12 things, 6 units, and 100% of the answers are still right
```

## What does a unit mean?

![eight stations on one radio](images/what-does-a-unit-mean.svg)

*eight stations on one radio*

Now we want to know what a unit stands for. We look at the first one, and write down when it calls. For the cake. And for the dog. For bread, for the ship, and for the sun. What do they have in common? Nothing at all! The next one calls for cats, trains and soup. How many things have a unit to themselves? Not a single one. That is exactly what people found in large language models, and for years, it drove them to despair. Looking at single units is like listening to a radio on which eight stations are playing at the same time.

```text
this unit calls for: cake, dog, bread, ship, car, sun, train, cat
this unit calls for: cat, train, cake, dog, bird, soup, car, sun
this unit calls for: rain, snow, sun, car, train, cat, bird, soup
things with a unit of their own: 0 of 12
```

## A helper takes them apart

![each station on a wavelength of its own](images/a-helper-takes-them-apart.svg)

*each station on a wavelength of its own*

So we train a helper. It sits next to the network, and sees only the six numbers inside. It has much more room, twenty-four units. And it gets a strange rule: you have to be able to put the six numbers together again, but calling costs something. So it tries to manage with as few calls as possible. What does it come up with? It gives each thing a unit of its own. Now, all twelve have one. The best unit for the dog follows it by ninety-seven percent, and before, it was thirty-six. And nobody ever told the helper that there are dogs.

```text
24 units, and 1.5 of them call at the same time on average
things with a unit of their own: 12 of 12
dog: one unit follows it by 97%, and before it was 36%
ship: one unit follows it by 98%, and before it was 54%
snow: one unit follows it by 97%, and before it was 42%
```

## Calls that cost nothing

![like a telegram, in which every word costs money](images/calls-that-cost-nothing.svg)

*like a telegram, in which every word costs money*

Is this price for calling really necessary? We try it without. The helper can now shout as much as it likes. About five of its units call at the same time, and only two of the twelve things have a unit to themselves. It copies the six numbers perfectly, but it has understood nothing. With a small price, only one or two units call, and everything is untangled. It is like with telegrams, in which every word cost money. People thought about what they really wanted to say. Sometimes, a little scarcity brings clarity.

```text
price 0.0:  4.9 call at the same time,  2 things with a unit of their own
price 0.03:  1.5 call at the same time, 12 things with a unit of their own
price 0.5:  1.2 call at the same time, 12 things with a unit of their own
```

## Turn one knob

![one knob for one thought](images/turn-one-knob.svg)

*one knob for one thought*

Now we have something wonderful: a knob for each thing. We show the network a picture with a dog. It says: dog. Then we turn the knob for the dog to zero, and touch nothing else. Now it says: nothing there. The picture is still the same. We leave the dog alone, and turn up the knob for snow. It says: dog, and snow. In the first version, we pushed the whole network in one direction, and hoped for the best. Now we can reach in and change one single thought. With large language models, people have done exactly that.

```text
a picture with a dog: dog
the knob for the dog at zero: nothing
the knob for snow turned up: dog, snow
```

## What to remember

![a window into the network](images/what-to-remember.svg)

*a window into the network*

To sum up. In networks, there are more things than units, and so several of them share. That is why single units often make no sense. A helper with a lot of room, for which calling costs something, takes them apart again. Afterwards, there is a knob for each thing, and by turning it, you can check whether you are right. That does not yet explain a whole model, but it is a window. We have now looked into a model from the inside. Next, we do it from the outside, and not in a friendly way. We attack our own assistant, before somebody else does.

```text
24 units, and 1.5 of them call at the same time on average
things with a unit of their own: 12 of 12
dog: one unit follows it by 97%, and before it was 36%
ship: one unit follows it by 98%, and before it was 54%
snow: one unit follows it by 97%, and before it was 42%
```

## Everything the demo prints

```text
Twelve things in six units
  12 things, 6 units, and 100% of the answers are still right

What does a unit mean?
  this unit calls for: cake, dog, bread, ship, car, sun, train, cat
  this unit calls for: cat, train, cake, dog, bird, soup, car, sun
  this unit calls for: rain, snow, sun, car, train, cat, bird, soup
  things with a unit of their own: 0 of 12

A helper takes them apart
  24 units, and 1.5 of them call at the same time on average
  things with a unit of their own: 12 of 12
  dog: one unit follows it by 97%, and before it was 36%
  ship: one unit follows it by 98%, and before it was 54%
  snow: one unit follows it by 97%, and before it was 42%

Calls that cost nothing
  price 0.0:  4.9 call at the same time,  2 things with a unit of their own
  price 0.03:  1.5 call at the same time, 12 things with a unit of their own
  price 0.5:  1.2 call at the same time, 12 things with a unit of their own

Turn one knob
  a picture with a dog: dog
  the knob for the dog at zero: nothing
  the knob for snow turned up: dog, snow
```

[Back to the project](../README.md)
