# Autoencoder with PyTorch: the story

**All digits on one map, a walk between a one and a zero, and a machine that washes dirty pictures.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A map of all digits

![whoever looks alike lives close together](images/a-map-of-all-digits.svg)

*whoever looks alike lives close together*

What if only two numbers fit through the door? Two numbers are a place on a map: so far to the right, and so far up. So every digit gets a place to live. We let the network choose freely who lives where. The ones live far out on the left, at the top. The sevens live on the left, further down. And in the middle, it is crowded: threes, fives and nines share the same streets, for they do look alike. With only two numbers, seventy-eight percent live closest to the right home. Nobody told the network that there are digits at all.

```text
0 lives at    1.9,   -0.2
1 lives at   -4.7,    4.0
2 lives at   -2.4,    3.4
3 lives at   -0.6,   -0.1
4 lives at    3.0,    3.4
5 lives at   -1.6,   -0.1
6 lives at    0.0,    3.7
7 lives at   -6.6,   -1.6
8 lives at   -2.0,    1.2
9 lives at    0.2,   -0.3
with only two numbers, 78% live closest to the right home
```

## A walk across the map

![what lives halfway?](images/a-walk-across-the-map.svg)

*what lives halfway?*

On a map, you can go for a walk. We begin at a one, and walk in a straight line to a zero. On the way, we stop and unpack what lives there. In the middle, something strange comes out: a fat one, which is just about to open up in the middle. It is neither a one nor a zero, and nobody has ever written it. In the same way, you can walk between two faces, or between two melodies. But be careful, the network has never been told to make sense of these places between the digits. Sometimes, only nonsense lives there.

```text
    ..##oo             ::OOoo             oo##::
    oo####             OO####oo           ######OO
    OO####             ####oo::         ::##::..OO..
    OO####             OOOO::..         ::OO    ::::
    OO##OO           ..####OO..         ooOO    oo::
    OO##OO           ..##ooOOoo         ..OO  ::OO..
    ######           ..######OO           ##OO##OO
    ..####..           ::OOOO..           oo##oo
```

## Dirty in, clean out

![it knows what digits usually look like](images/dirty-in-clean-out.svg)

*it knows what digits usually look like*

Now a trick with great consequences. We sprinkle dirt onto the pictures, random noise. The dirty picture goes in. But the goal is the clean one! What does the network have to learn for that? It has to know what digits usually look like. Only then can it decide what belongs to the digit, and what is dirt. It is like finding a word in a bad telephone line. You do not hear every sound, but you know which words there are. The picture comes out clean, without anybody having told it what dirt is.

```text
    ##OOOOOO         ooOO##OO##..         OO####OO..
  ..####OO::           OO####           oo####oo::
    ##..               ::::::           ooOOoo..
    OO::               ##oo             ..##OO..
    ::##               ::OO               ::##..
      ##::         ....  ##..oo             ##oo
  ....##oo         oo  ..##               oo##oo
    ####..           ..##::##  ..oo     ..####..
off by 0.26 with the dirt, and by 0.15 after cleaning; the one that never saw dirt: 0.21
```

## Practice makes the difference

![practise with what will come later](images/practice-makes-the-difference.svg)

*practise with what will come later*

Does every squeezer do this by itself? We compare. The dirty pictures are off by zero point two six. A network that has only seen clean pictures in its life makes zero point two one of that. The other one, which has practised with dirt, reaches zero point one five. So it is worth practising with exactly the difficulties that come later. This is how the noise is removed from photos taken at night, or from a call on a train. In every good telephone, there is a small washing machine of this kind.

```text
    ##OOOOOO         ooOO##OO##..         OO####OO..
  ..####OO::           OO####           oo####oo::
    ##..               ::::::           ooOOoo..
    OO::               ##oo             ..##OO..
    ::##               ::OO               ::##..
      ##::         ....  ##..oo             ##oo
  ....##oo         oo  ..##               oo##oo
    ####..           ..##::##  ..oo     ..####..
off by 0.26 with the dirt, and by 0.15 after cleaning; the one that never saw dirt: 0.21
```

## Do not wash too often

![a little gets lost each time](images/do-not-wash-too-often.svg)

*a little gets lost each time*

If washing once is good, is washing twice even better? No. After the first time, the error is zero point one five. After the second, it is already a little larger, and after five times, zero point two. As with a favourite pullover, a little gets lost with each wash. The network thinks that there must still be dirt, and wipes away fine details. But keep one question in mind. What if we told the network how dirty a picture still is? Then it could take away only a little each time. From this small question, the best painting machines of all have grown.

```text
once 0.152, twice 0.165, five times 0.198
```

## Can it invent?

![there are gaps on the map](images/can-it-invent.svg)

*there are gaps on the map*

And now to our tempting thought. We think up twelve random numbers, and let the second half paint a picture from them. What comes out? Blots. Something that looks a bit like writing, but that nobody can read. Why? The map has large gaps. The network has only learned those places where real digits live. In between, there is a no-man's-land. If you point at the map with your eyes closed, you nearly always hit a gap. So to invent something, we need a map without any gaps.

```text
    ..OOOO..             ####..           ::oo::..
  ooooooOO::           OOoo..OO         ..##::::OO..
  OO######::           ..    oo         ..##..oo##..
  ########               oo::..         ..ooOO##OO
    ..OOOO               oo##oo             ::OO
      oo##               ....OO             ..##..
      ooOO               ..::##           ::..OO
    ..oo##::             ##OO             ::OOOO
```

## What to remember

![one idea, and three uses](images/what-to-remember.svg)

*one idea, and three uses*

To sum up. With a narrow door, a network draws a map on which similar things live close together. You can walk across it, and unpack what lies on the way. If you give it dirty pictures and ask for clean ones, it learns to wash, because it knows what real pictures look like. Practise with the dirt that will come later, and do not wash too often. But for inventing new pictures, this map has too many gaps. In the next project, we fill them, with a surprisingly simple idea: clouds in place of points.

```text
    ##OOOOOO         ooOO##OO##..         OO####OO..
  ..####OO::           OO####           oo####oo::
    ##..               ::::::           ooOOoo..
    OO::               ##oo             ..##OO..
    ::##               ::OO               ::##..
      ##::         ....  ##..oo             ##oo
  ....##oo         oo  ..##               oo##oo
    ####..           ..##::##  ..oo     ..####..
off by 0.26 with the dirt, and by 0.15 after cleaning; the one that never saw dirt: 0.21
```

## Everything the demo prints

```text
A map of all digits
  0 lives at    1.9,   -0.2
  1 lives at   -4.7,    4.0
  2 lives at   -2.4,    3.4
  3 lives at   -0.6,   -0.1
  4 lives at    3.0,    3.4
  5 lives at   -1.6,   -0.1
  6 lives at    0.0,    3.7
  7 lives at   -6.6,   -1.6
  8 lives at   -2.0,    1.2
  9 lives at    0.2,   -0.3
  with only two numbers, 78% live closest to the right home

What lies between two digits
      ..##oo             ::OOoo             oo##::
      oo####             OO####oo           ######OO
      OO####             ####oo::         ::##::..OO..
      OO####             OOOO::..         ::OO    ::::
      OO##OO           ..####OO..         ooOO    oo::
      OO##OO           ..##ooOOoo         ..OO  ::OO..
      ######           ..######OO           ##OO##OO
      ..####..           ::OOOO..           oo##oo

Dirty in, clean out
      ##OOOOOO         ooOO##OO##..         OO####OO..
    ..####OO::           OO####           oo####oo::
      ##..               ::::::           ooOOoo..
      OO::               ##oo             ..##OO..
      ::##               ::OO               ::##..
        ##::         ....  ##..oo             ##oo
    ....##oo         oo  ..##               oo##oo
      ####..           ..##::##  ..oo     ..####..
  off by 0.26 with the dirt, and by 0.15 after cleaning; the one that never saw dirt: 0.21

Clean it twice
  once 0.152, twice 0.165, five times 0.198

Invent something new
      ..OOOO..             ####..           ::oo::..
    ooooooOO::           OOoo..OO         ..##::::OO..
    OO######::           ..    oo         ..##..oo##..
    ########               oo::..         ..ooOO##OO
      ..OOOO               oo##oo             ::OO
        oo##               ....OO             ..##..
        ooOO               ..::##           ::..OO
      ..oo##::             ##OO             ::OOOO
```

[Back to the project](../README.md)
