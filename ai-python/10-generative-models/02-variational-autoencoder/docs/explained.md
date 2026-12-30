# Variational Autoencoder: the story

**If every digit is a little cloud and not a point, there are no gaps on the map. Then you can point anywhere, and get a digit.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A map with gaps

![blots from the gaps on the map](images/a-map-with-gaps.svg)

*blots from the gaps on the map*

The last network drew a map of all digits. But when we pointed at it blindly, we got a blot. Of a thousand such attempts, only three percent were clear digits. How do we know that? We have a strict judge with a file of real digits. A picture only counts if it is as close to a real one as real ones are to each other. The judge accepts nine out of ten real new digits, and no noise at all. So now we have a fair measure, and a clear goal. We want to point anywhere on the map, and always hit a digit.

```text
the judge finds 90% of real new digits clear, and 0% of pure noise
packed into points:   3% of the invented pictures are clear, 1 different digits
packed into clouds:  96% of the invented pictures are clear, 10 different digits
```

## A cloud in place of a point

![everything nearby has to make sense](images/a-cloud-in-place-of-a-point.svg)

*everything nearby has to make sense*

The idea is wonderfully simple. We do not pack a digit into a point, but into a small cloud. The network says: it lives about here, give or take a little. Then we throw a dice, and choose some place inside this cloud. And from there, the digit has to be painted again. What happens? The network never knows exactly which place will be taken. So everything around it has to make sense, too. The point has become an area. And where there used to be empty land between the digits, there are now clouds that touch each other.

```text
middle of the first digit -0.8, -2.1, -0.0, 0.4 ..., width 0.3, 0.3, 1.0, 0.2 ...
how far the map reaches: with points up to 9, with clouds up to 3
```

## Pulled to the middle

![one dense town, without gaps](images/pulled-to-the-middle.svg)

*one dense town, without gaps*

But the network is clever, and tries to cheat. It could make its clouds tiny, or push them very far apart. Then we would have gaps again. So there is a second rule. Every cloud that lies far from the middle, or that is too small, costs something. It is like a rubber band that gently pulls everything together. Without it, the map reached up to nine. With it, only up to three. All the digits now live close together in one dense town. And we know where this town is. So we also know where to point if we want something new.

```text
middle of the first digit -0.8, -2.1, -0.0, 0.4 ..., width 0.3, 0.3, 1.0, 0.2 ...
how far the map reaches: with points up to 9, with clouds up to 3
```

## Digits that nobody ever wrote

![no hand has ever written them](images/digits-that-nobody-ever-wrote.svg)

*no hand has ever written them*

Now we close our eyes and point. Out come digits! Ninety-six of a hundred are clear, and all ten kinds are among them. With points, it was only three. But perhaps it has only copied from its book? We compare each one with all fourteen hundred real digits. Not a single one of three hundred is a copy. So these digits have never existed before. No hand has ever written them. For the first time in this course, a machine has created something new, and has not only recognised what was already there.

```text
      OOoo..             ooOO::           ..OOOO::           oo##oo
    OO##::             ooOO::OO           OOOOOO##         ::##OOOO..
    ##..               OO::  ##..         OO::oo##         ..::..##..
  ..##..  ..           OOOOOOOO             ::OO##             oo##
  ::##OOOOOO..         OO##OOoo               ::OO..           oo##oo
    ##::  OO::         ##::..OO                 ##::           ..::OO..
    oooooo##..         OOooooOO           ::oooo##::         ::ooooOOoo
      OO##oo             OO##oo           ..####oo           oo####OO..
copies of a digit from the book: 0 of 300
```

## A walk without falling into a hole

![no holes on the way any more](images/a-walk-without-falling-into-a-hole.svg)

*no holes on the way any more*

Do you remember the walk from the one to the zero? Now we walk from a three to an eight. The three slowly closes its curves, until it has become an eight. At every step, there is something sensible, for there are no more holes to fall into. People do that with faces: a young one slowly becomes an old one, or a serious one begins to smile. They also do it with new medicines. They begin with one that is known, take a small step, and look at what lives next door. Perhaps it works even better.

```text
    oo####::           ::##OO..           ..OOOO..           ..OOOO..
  ..##::OOOO         ..##ooOOOO           ####OOoo           oo####..
  ....  OOoo         ..oo..OOOO         ..##oooooo           ####OO..
      OO##..           ..OO##..           ooOO##..         ..OO##OO
      ::OOOO             OO##::           ::####..           oo##OO
          OO::         ....::OO..         oooooooo           ooOOOOoo
    oo..::##::         oo::::##..         ooooOO##..         ::####OO
    oo####oo           ::####oo           ..####oo             ####::
```

## Not too tidy, please

![as with children: not too strict](images/not-too-tidy-please.svg)

*as with children: not too strict*

How strong should the rubber band be? If it is too weak, seventy-five percent of the inventions are clear, for there are still gaps. If it is just right, it is more than ninety. And if it is far too strong? Then not a single one is clear any more. All the clouds lie on top of each other, and nobody can tell which digit was packed. So everything comes out as the same grey mash. There is a price in the middle, too. The pictures always stay a little soft. You have to choose between exact and orderly.

```text
0.02: unpacked digits are off by 0.13; invented:  75% clear, 10 different digits
0.15: unpacked digits are off by 0.16; invented:  92% clear, 10 different digits
1.5 : unpacked digits are off by 0.27; invented:   0% clear, 0 different digits
```

## What to remember

![a map without gaps](images/what-to-remember.svg)

*a map without gaps*

To sum up. Pack every picture into a small cloud, and not into a point. Then everything around it has to make sense, too. A gentle rubber band pulls all the clouds to the middle, so that there are no gaps. After that, you can point anywhere on the map, and you get something new that looks real. Not too weak, and not too strong: that is the art of it. The only thing that is still missing is sharpness, for these pictures are always a little soft. For that, we need somebody who looks very closely: an expert, and a forger who wants to fool them.

```text
      OOoo..             ooOO::           ..OOOO::           oo##oo
    OO##::             ooOO::OO           OOOOOO##         ::##OOOO..
    ##..               OO::  ##..         OO::oo##         ..::..##..
  ..##..  ..           OOOOOOOO             ::OO##             oo##
  ::##OOOOOO..         OO##OOoo               ::OO..           oo##oo
    ##::  OO::         ##::..OO                 ##::           ..::OO..
    oooooo##..         OOooooOO           ::oooo##::         ::ooooOOoo
      OO##oo             OO##oo           ..####oo           oo####OO..
copies of a digit from the book: 0 of 300
```

## Everything the demo prints

```text
A map with gaps
  the judge finds 90% of real new digits clear, and 0% of pure noise
  packed into points:   3% of the invented pictures are clear, 1 different digits
  packed into clouds:  96% of the invented pictures are clear, 10 different digits

A cloud in place of a point
  middle of the first digit -0.8, -2.1, -0.0, 0.4 ..., width 0.3, 0.3, 1.0, 0.2 ...
  how far the map reaches: with points up to 9, with clouds up to 3

Digits that nobody ever wrote
        OOoo..             ooOO::           ..OOOO::           oo##oo
      OO##::             ooOO::OO           OOOOOO##         ::##OOOO..
      ##..               OO::  ##..         OO::oo##         ..::..##..
    ..##..  ..           OOOOOOOO             ::OO##             oo##
    ::##OOOOOO..         OO##OOoo               ::OO..           oo##oo
      ##::  OO::         ##::..OO                 ##::           ..::OO..
      oooooo##..         OOooooOO           ::oooo##::         ::ooooOOoo
        OO##oo             OO##oo           ..####oo           oo####OO..
  copies of a digit from the book: 0 of 300

A walk from one digit to another
      oo####::           ::##OO..           ..OOOO..           ..OOOO..
    ..##::OOOO         ..##ooOOOO           ####OOoo           oo####..
    ....  OOoo         ..oo..OOOO         ..##oooooo           ####OO..
        OO##..           ..OO##..           ooOO##..         ..OO##OO
        ::OOOO             OO##::           ::####..           oo##OO
            OO::         ....::OO..         oooooooo           ooOOOOoo
      oo..::##::         oo::::##..         ooooOO##..         ::####OO
      oo####oo           ::####oo           ..####oo             ####::

How tidy should it be
  0.02: unpacked digits are off by 0.13; invented:  75% clear, 10 different digits
  0.15: unpacked digits are off by 0.16; invented:  92% clear, 10 different digits
  1.5 : unpacked digits are off by 0.27; invented:   0% clear, 0 different digits
```

[Back to the project](../README.md)
