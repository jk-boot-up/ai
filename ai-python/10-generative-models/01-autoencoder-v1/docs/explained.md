# Autoencoder: the story

**A picture has to go through a narrow door, and come out again on the other side. What is the most important thing about it?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Describe it on the telephone

![say only what is important](images/describe-it-on-the-telephone.svg)

*say only what is important*

Imagine that you have a drawing in front of you, and a friend on the telephone. Your friend has to draw the same thing, but you may say only eight numbers. What do you say? Certainly not how dark each point is, for there are sixty-four of them. You would say: it is a three, a bit slanted, rather thin. You would look for what is important. We force a network to do exactly this. A picture goes in on the left. In the middle is a door that lets only eight numbers through. On the right, the same picture should come out.

```text
1,400 digits; each has 64 numbers, and only 8 fit through the door
a point is off by 0.61 before the training, and by 0.14 after it; the error fell from 0.131 to 0.018
```

## The goal is the picture itself

![nobody has to write any answers](images/the-goal-is-the-picture-itself.svg)

*nobody has to write any answers*

Who tells the network what is right? Nobody has to! The right answer is the picture that went in. So we only compare the front with the back, and correct the weights, as we always do. At the beginning, each point is off by zero point six on average. That is pure nonsense. After the training, it is zero point one four. The first half of the network has learned to pack, and the second half has learned to unpack. They have invented a secret language of their own for that, and we never told them which one.

```text
1,400 digits; each has 64 numbers, and only 8 fit through the door
a point is off by 0.61 before the training, and by 0.14 after it; the error fell from 0.131 to 0.018
```

## In front and behind

![a little softer, but still the same three](images/in-front-and-behind.svg)

*a little softer, but still the same three*

Here is a three that the network has never seen before. It goes through the door, and comes out on the other side. It is still a three! It is slanted in the same way, and even the curve at the bottom is there. But the edges are softer, a little as if you had taken off your glasses. The door was too narrow for the fine details. Between the two pictures, there were only eight numbers, for example zero point seven, and minus zero point five. In these eight numbers, there is everything that makes this three what it is.

```text
    oo####             ::OOOO::
    oo..oooo         ..OO::ooOO
        ::oo               ooOO
      oo##               oo##::
      ooOO##           ..oooo::
  ..      ##..         ..    ::..
  ooOO::  OO..         oo    OO::
    ::####oo           ooOO##OO..
the code in between: [0.7, -0.5, -0.4, -0.4, 0.1, -0.9, 0.4, -0.2]
```

## How wide should the door be?

![it has to be a little tight](images/how-wide-should-the-door-be.svg)

*it has to be a little tight*

If we close the door completely, the network can only ever show one and the same picture: the average of all digits. That is off by zero point two seven. With two numbers, it gets a little better. With eight, it is half as much as at the beginning. With thirty-two, nearly everything is right again. So a wider door gives better pictures. Then why not make it as wide as possible? Because the network could then simply pass everything through, without understanding anything. It has to be a bit tight, or it does not learn.

```text
 0 numbers: off by 0.271 (always the average digit)
 2 numbers: off by 0.217
 8 numbers: off by 0.144
32 numbers: off by 0.055
```

## The eight numbers are clever

![whoever wants to be brief must understand](images/the-eight-numbers-are-clever.svg)

*whoever wants to be brief must understand*

What are these eight numbers worth? We take a new digit and look for the one that is most similar to it, comparing only the codes. In ninety-six percent of the cases, it is the same digit. And we never told the network that there are ten different digits! It only had to describe pictures briefly. But whoever wants to be brief has to notice what they have in common. So the threes ended up close to other threes, all by themselves. A good short description is always a kind of understanding, too.

```text
the digit with the most similar code is the same one in 96% of the cases, with 8 numbers in place of 64
```

## Something is wrong here

![what it does not know comes out wrong](images/something-is-wrong-here.svg)

*what it does not know comes out wrong*

This gives us a practical alarm system. The network can only describe things that it knows. If we put in a digit that has been tilted onto its side, it comes out completely wrong. The error jumps from zero point one four to zero point five. With pure noise, it is just as bad. So if something comes through the door badly, it was probably unusual. In this way, people find faulty parts on an assembly line, or strange payments on a bank account. You do not have to know beforehand what a fault looks like!

```text
digits                          off by 0.14
digits, tilted onto their side  off by 0.50
pure noise                      off by 0.51
```

## What to remember

![pack, squeeze through, unpack](images/what-to-remember.svg)

*pack, squeeze through, unpack*

To sum up. An autoencoder packs a picture into a few numbers, and unpacks it again. The goal is the picture itself, so nobody has to write any answers. The narrow door forces it to find what is important. The few numbers in the middle often say more than all the points together. And if something comes out badly, it was probably unusual. Now a tempting thought. If the second half can paint a picture from eight numbers, what happens if we simply think up eight numbers ourselves?

```text
1,400 digits; each has 64 numbers, and only 8 fit through the door
a point is off by 0.61 before the training, and by 0.14 after it; the error fell from 0.131 to 0.018
```

## Everything the demo prints

```text
Through the narrow door
  1,400 digits; each has 64 numbers, and only 8 fit through the door
  a point is off by 0.61 before the training, and by 0.14 after it; the error fell from 0.131 to 0.018

In front and behind
      oo####             ::OOOO::
      oo..oooo         ..OO::ooOO
          ::oo               ooOO
        oo##               oo##::
        ooOO##           ..oooo::
    ..      ##..         ..    ::..
    ooOO::  OO..         oo    OO::
      ::####oo           ooOO##OO..
  the code in between: [0.7, -0.5, -0.4, -0.4, 0.1, -0.9, 0.4, -0.2]

How wide is the door
   0 numbers: off by 0.271 (always the average digit)
   2 numbers: off by 0.217
   8 numbers: off by 0.144
  32 numbers: off by 0.055

The code knows more than the points
  the digit with the most similar code is the same one in 96% of the cases, with 8 numbers in place of 64

Something is wrong here
  digits                          off by 0.14
  digits, tilted onto their side  off by 0.50
  pure noise                      off by 0.51
```

[Back to the project](../README.md)
