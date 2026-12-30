# Diffusion with PyTorch: the story

**A network learns only one thing: which part of this is fog? After that, digits appear out of pure noise.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A digit disappears

![from a digit to pure noise](images/a-digit-disappears.svg)

*from a digit to pure noise*

We take a handwritten digit, and let it disappear in the fog. At first, there is only a little flicker. Then the lines become harder to see. In the end, there is nothing left but noise, like on an old television without a signal. In between, both are mixed: a certain share of picture, and a certain share of fog. We know exactly how much of each, because we have mixed them ourselves. That is the best thing about it. We can make as many practice exercises as we like, and we always know the right answer.

```text
      ##::               ##oo  ::     ..::  OOOO  ##     ::OO  ooOO::##
    ::##               oo##..  ..     ..  ooOOoo..::::   ::::oo::##ooOOOO
    OOoo             ..oo......       ..oo::  oo::  ..   oo##..  ##OO::oo
    ##::           ..oo##....  oo     ::####  oo::##     OO####  ##OO##::
  ..##oooo..           ##OOoo..         ..ooOOoo..::     ..::..OOoo::OO
    ##OOOO##::         ####oo##oo..     ..####..OOOOoo   ::oooo##  ooOO##
    ##oo..OOOO       ooOOoo::  ##       ##oo::oo  ##     ..##..::OO  ##::
      OO##OO..     ..    ##OOoooo::   oo    ##::::##OO   ##    ##  ..####
```

## Which part is fog?

![one simple question, and a calm training](images/which-part-is-fog.svg)

*one simple question, and a calm training*

Now the exercise for the network. We show it a foggy picture, and tell it how thick the fog is. Then we ask: which part of this is fog? That is all! It does not have to paint anything, and it does not have to fool anybody. In training, the error falls steadily, from more than one to less than a fifth. No up and down, as in the duel. But whoever wants to recognise the fog has to know what digits look like, for everything else is fog. So by the way, the network learns what a digit is.

```text
433,728 weights; the error falls from 1.15 to 0.18
```

## Out of the fog

![it sees something in the noise, and it appears](images/out-of-the-fog.svg)

*it sees something in the noise, and it appears*

And now we turn the film round. We begin with pure noise, in which no digit has ever been hidden. We ask the network: which part is fog? It thinks that it recognises something, and we take a little away. Then we ask again. After twenty steps, there is a dark shadow. After thirty, you can guess the shape. After forty, there is a digit. Where did it come from? Nobody put it in. It is like looking at clouds for a long time, until you see a face in them. Only here, the cloud slowly becomes that face.

```text
    ::..##OO..         ::oo##OO           ::OO##OO           ooOO####
oo  OOOOoo####::   ..  ####oo##OO         ####OO##::         ####OO##::
    OO##OO  ..##       ##OOoo    ##       OOoooo..  ::       OO::oo::
##..::oo######     ::  ::oo####OO     ..  ..OO##OO::         ..OO##OO..
..::..ooOOoo##OO     ....oo##oooo..       ..oo##OO::         ..oo##OO..
::##::ooOO##         ::::..OO##         ......OO##           ....OO##
  ####oo::..OO..     oo##OOoo..::       ::OOOOoo..         ..OOOOOO..
..######    ##..     ::####    OO       ..####..  ::         OO##::
after 10 of 40 steps:   0% are clear digits
after 20 of 40 steps:   0% are clear digits
after 30 of 40 steps:   0% are clear digits
after 40 of 40 steps:  61% are clear digits
```

## All ten digits, and no copies

![different, clear, and none of them copied](images/all-ten-digits-and-no-copies.svg)

*different, clear, and none of them copied*

We let it paint a thousand pictures. Sixty-one percent are clear, and the strict judge accepts them. All ten digits are among them. The rarest one comes forty-eight times, and the most frequent seventy-four times. So it does not have a favourite, as the forger did. And not a single one is a copy from the book. Do you remember the points on the spiral? There, the guess was perfect, and only copies came out. Here, a network has to guess. It is not perfect, and that is exactly why it invents something new.

```text
    ::OO##OO             ::##           ..######               OO##::
    ####oo..           ..##::           ####..OO::           oo##OOOO
    ##oo               ##oo  ....       ##..  ##..         ..OO    oo
  oo####OO::         oo##    OO::         ::OOOO           ::##    ::::
  ..OOOOOO##         oo##::OOOO..           ##..           ::OO    ::::
    ......##::       ..oo####::           ::##..           ::##  ..##..
    ..::####..           oo##           ..##OO##OO..         ####::##
    ::##OO..             ::##           ..######oo::           oo####
all ten digits occur: True, the rarest 48 and the most frequent 74 times
copies of a digit from the book: 0 of 1,000
```

## How many steps are needed?

![more than one, but not always many](images/how-many-steps-are-needed.svg)

*more than one, but not always many*

Does it always have to be forty steps? We try it out. With one single step, nothing is clear, for the first guess is only a blurred average. With three steps, it is already sixty-one percent. More hardly helps with our tiny pictures. With large photos, it takes between twenty and fifty, and each one costs a full pass through a huge network. That is why such machines make you wait a few seconds. Many clever people work on getting by with fewer steps. In the next project, we find a surprisingly simple way to do that.

```text
 1 step :   0% clear
 3 steps:  61% clear
10 steps:  63% clear
40 steps:  61% clear
```

## What to remember

![from the noise to the picture](images/what-to-remember.svg)

*from the noise to the picture*

To sum up. Mix pictures with fog, and ask a network which part is fog. To answer that, it has to understand what real pictures look like. After the training, you begin with pure noise, and take a little fog away at each step, until something clear is left. The training is calm, all kinds of pictures occur, and nothing is simply copied. The price is time, because it takes several steps. If you have ever asked a machine to paint you a picture, this is what happened. But must the way really be so long?

```text
    ::..##OO..         ::oo##OO           ::OO##OO           ooOO####
oo  OOOOoo####::   ..  ####oo##OO         ####OO##::         ####OO##::
    OO##OO  ..##       ##OOoo    ##       OOoooo..  ::       OO::oo::
##..::oo######     ::  ::oo####OO     ..  ..OO##OO::         ..OO##OO..
..::..ooOOoo##OO     ....oo##oooo..       ..oo##OO::         ..oo##OO..
::##::ooOO##         ::::..OO##         ......OO##           ....OO##
  ####oo::..OO..     oo##OOoo..::       ::OOOOoo..         ..OOOOOO..
..######    ##..     ::####    OO       ..####..  ::         OO##::
after 10 of 40 steps:   0% are clear digits
after 20 of 40 steps:   0% are clear digits
after 30 of 40 steps:   0% are clear digits
after 40 of 40 steps:  61% are clear digits
```

## Everything the demo prints

```text
A digit disappears
        ##::               ##oo  ::     ..::  OOOO  ##     ::OO  ooOO::##
      ::##               oo##..  ..     ..  ooOOoo..::::   ::::oo::##ooOOOO
      OOoo             ..oo......       ..oo::  oo::  ..   oo##..  ##OO::oo
      ##::           ..oo##....  oo     ::####  oo::##     OO####  ##OO##::
    ..##oooo..           ##OOoo..         ..ooOOoo..::     ..::..OOoo::OO
      ##OOOO##::         ####oo##oo..     ..####..OOOOoo   ::oooo##  ooOO##
      ##oo..OOOO       ooOOoo::  ##       ##oo::oo  ##     ..##..::OO  ##::
        OO##OO..     ..    ##OOoooo::   oo    ##::::##OO   ##    ##  ..####

Which part is fog
  433,728 weights; the error falls from 1.15 to 0.18

Out of the fog
      ::..##OO..         ::oo##OO           ::OO##OO           ooOO####
  oo  OOOOoo####::   ..  ####oo##OO         ####OO##::         ####OO##::
      OO##OO  ..##       ##OOoo    ##       OOoooo..  ::       OO::oo::
  ##..::oo######     ::  ::oo####OO     ..  ..OO##OO::         ..OO##OO..
  ..::..ooOOoo##OO     ....oo##oooo..       ..oo##OO::         ..oo##OO..
  ::##::ooOO##         ::::..OO##         ......OO##           ....OO##
    ####oo::..OO..     oo##OOoo..::       ::OOOOoo..         ..OOOOOO..
  ..######    ##..     ::####    OO       ..####..  ::         OO##::
  after 10 of 40 steps:   0% are clear digits
  after 20 of 40 steps:   0% are clear digits
  after 30 of 40 steps:   0% are clear digits
  after 40 of 40 steps:  61% are clear digits

New digits
      ::OO##OO             ::##           ..######               OO##::
      ####oo..           ..##::           ####..OO::           oo##OOOO
      ##oo               ##oo  ....       ##..  ##..         ..OO    oo
    oo####OO::         oo##    OO::         ::OOOO           ::##    ::::
    ..OOOOOO##         oo##::OOOO..           ##..           ::OO    ::::
      ......##::       ..oo####::           ::##..           ::##  ..##..
      ..::####..           oo##           ..##OO##OO..         ####::##
      ::##OO..             ::##           ..######oo::           oo####
  all ten digits occur: True, the rarest 48 and the most frequent 74 times
  copies of a digit from the book: 0 of 1,000

How many steps
   1 step :   0% clear
   3 steps:  61% clear
  10 steps:  63% clear
  40 steps:  61% clear
```

[Back to the project](../README.md)
