# Adversarial Network: the story

**A forger who has never seen a real digit, and an expert who only says yes or no. Both get better and better.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The first forgery

![grey flicker is how it begins](images/the-first-forgery.svg)

*grey flicker is how it begins*

A forger wants to paint digits. But they have a problem: they have never seen one. All they have is a handful of random numbers, and a brush. The first pictures are only grey flicker. Then they go to an expert. The expert knows real digits, and looks at each picture closely. Real or false, that is all they say. But there is a hint in it. The forger also learns in which direction the picture would have looked a little more real. Can you learn to paint like this, without ever seeing an original?

```text
oo::oooooooo::::   oo::oooooooo::::   oo::::oo::oo::::
oo::::::oooo::oo   oooo::::oooo::oo   oo::::oooooooooo
oooo::::::::::::   oooo::::::::oo::   oo::::::::::::::
oo::::::oo::::oo   ::::::oo::oo::::   ::::::oo::oooooo
::oooo::oo::oooo   ::::oooooo::::oo   ::::oo::oooo::oo
oooooo::oo::oooo   ::oo::oooooooooo   ::oooo::oo::oo::
::::::::oooo::oo   ::::::::::oo::oo   ::::::oooooo::oo
oo::oo::oooooo::   oo::oo::oooo::oo   oo::::::oooooooo
```

## The duel

![each one makes the other one better](images/the-duel.svg)

*each one makes the other one better*

Both of them are beginners at first. The expert gets real and false pictures in turn, and learns to tell them apart. Then it is the forger's turn, and they learn to fool exactly this expert. After that, the expert looks more closely, and the forger has to become better again. So they push each other higher and higher. Nobody has to say what makes a good picture. The expert finds it out by themselves, and always asks for exactly what is still missing. It is like two chess players who grow with each other.

```text
after   500 rounds: the expert is right in 76%,  34% of the forgeries are clear digits,  8 different ones
after 1,000 rounds: the expert is right in 65%,  18% of the forgeries are clear digits,  9 different ones
after 1,500 rounds: the expert is right in 60%,  16% of the forgeries are clear digits,  7 different ones
after 2,000 rounds: the expert is right in 57%,  17% of the forgeries are clear digits,  8 different ones
after 2,500 rounds: the expert is right in 61%,  28% of the forgeries are clear digits,  9 different ones
after 3,000 rounds: the expert is right in 63%,  31% of the forgeries are clear digits, 10 different ones
```

## It is a wild ride

![it goes up and down](images/it-is-a-wild-ride.svg)

*it goes up and down*

How is it going? After five hundred rounds, thirty-four percent of the forgeries are already clear digits. So it goes on like that, doesn't it? No! After fifteen hundred rounds, it is only sixteen percent. Then it rises again, to thirty-one. It goes up and down, and nobody can say when it is finished. The expert, meanwhile, is right in about sixty percent of the cases, and fifty would be pure guessing. With other methods, you see an error that gets smaller. Here, there are two opponents, and the goal keeps moving all the time.

```text
after   500 rounds: the expert is right in 76%,  34% of the forgeries are clear digits,  8 different ones
after 1,000 rounds: the expert is right in 65%,  18% of the forgeries are clear digits,  9 different ones
after 1,500 rounds: the expert is right in 60%,  16% of the forgeries are clear digits,  7 different ones
after 2,000 rounds: the expert is right in 57%,  17% of the forgeries are clear digits,  8 different ones
after 2,500 rounds: the expert is right in 61%,  28% of the forgeries are clear digits,  9 different ones
after 3,000 rounds: the expert is right in 63%,  31% of the forgeries are clear digits, 10 different ones
```

## The best forgeries

![painted without ever seeing an original](images/the-best-forgeries.svg)

*painted without ever seeing an original*

These are some of its best works. The judge takes the first one for a four, and the next ones for sixes. And they are sharper than those from the clouds, with dark lines and bright paper. The expert would have noticed soft edges at once! Are they copies? They cannot be, for the forger has never seen a single original. Everything they know, they have learned from the expert's yes and no. With the same method, only much larger, people have made faces that look completely real. But these people do not exist.

```text
        ##               ##::               ##OO               ##OO
      OOOO             oooo....           oo##..               ##OO
    oo##    ##         OO::               ::                   ##OO
  ..##    ####         ##..               oo  ::             ####oo
  OO##..####         oo##OOoooooo         ########..         ######..oo
  ##########           ##..  ooOO         ####  OOoo         OO##  OOOO
        ##..           ##::  oo##         OO##  ####           ##  ####
        ##             ..####OO..           ######..           OO####
the judge takes them for 4, 6, 6, 6; copies from the book: 0 of 200
```

## If one of them is too strong

![whoever wins too easily gets lazy](images/if-one-of-them-is-too-strong.svg)

*whoever wins too easily gets lazy*

What happens if the two are not equally strong? We let the forger learn ten times as fast. Then something funny happens. They discover that one or two digits work well with this expert, and from then on, they paint only those. Only two of ten kinds are left, and hardly any of them are clear. Why should they try anything else, if it works? If the expert is the faster one, it goes quite well here, with thirty-eight percent. But with larger pictures, a perfect expert can also be a disaster. If everything is wrong, you learn nothing from it.

```text
the expert learns ten times as fast: expert right in 69%, 38% clear, 9 different ones
the forger learns ten times as fast: expert right in 55%, 6% clear, 2 different ones
```

## A word of caution

![ask first, and then believe](images/a-word-of-caution.svg)

*ask first, and then believe*

We have to talk about something serious here. A machine that makes false things look real can also be used to deceive. There are videos of people who say things that they have never said. Honest use looks different. You say that a picture was made by a machine. You do not put real people into scenes without their consent. And as a viewer, you ask where a picture comes from, before you believe it. The duel goes on in the real world, too, because there are also experts that find such forgeries.

```text
        ##               ##::               ##OO               ##OO
      OOOO             oooo....           oo##..               ##OO
    oo##    ##         OO::               ::                   ##OO
  ..##    ####         ##..               oo  ::             ####oo
  OO##..####         oo##OOoooooo         ########..         ######..oo
  ##########           ##..  ooOO         ####  OOoo         OO##  OOOO
        ##..           ##::  oo##         OO##  ####           ##  ####
        ##             ..####OO..           ######..           OO####
the judge takes them for 4, 6, 6, 6; copies from the book: 0 of 200
```

## What to remember

![a duel in which both of them win](images/what-to-remember.svg)

*a duel in which both of them win*

To sum up. Two networks play against each other. One paints forgeries from random numbers, and the other tries to catch them. Each one makes the other better, and the pictures become sharp. But the training is wild. It goes up and down, and if one of them becomes too strong, the forger may paint always the same few things. So count how many different things there are, and not only how good they look. Isn't there a calmer way to sharp pictures? There is. It begins with a washing machine, and with a lot of fog.

```text
after   500 rounds: the expert is right in 76%,  34% of the forgeries are clear digits,  8 different ones
after 1,000 rounds: the expert is right in 65%,  18% of the forgeries are clear digits,  9 different ones
after 1,500 rounds: the expert is right in 60%,  16% of the forgeries are clear digits,  7 different ones
after 2,000 rounds: the expert is right in 57%,  17% of the forgeries are clear digits,  8 different ones
after 2,500 rounds: the expert is right in 61%,  28% of the forgeries are clear digits,  9 different ones
after 3,000 rounds: the expert is right in 63%,  31% of the forgeries are clear digits, 10 different ones
```

## Everything the demo prints

```text
The first forgery
  oo::oooooooo::::   oo::oooooooo::::   oo::::oo::oo::::
  oo::::::oooo::oo   oooo::::oooo::oo   oo::::oooooooooo
  oooo::::::::::::   oooo::::::::oo::   oo::::::::::::::
  oo::::::oo::::oo   ::::::oo::oo::::   ::::::oo::oooooo
  ::oooo::oo::oooo   ::::oooooo::::oo   ::::oo::oooo::oo
  oooooo::oo::oooo   ::oo::oooooooooo   ::oooo::oo::oo::
  ::::::::oooo::oo   ::::::::::oo::oo   ::::::oooooo::oo
  oo::oo::oooooo::   oo::oo::oooo::oo   oo::::::oooooooo

The duel
  after   500 rounds: the expert is right in 76%,  34% of the forgeries are clear digits,  8 different ones
  after 1,000 rounds: the expert is right in 65%,  18% of the forgeries are clear digits,  9 different ones
  after 1,500 rounds: the expert is right in 60%,  16% of the forgeries are clear digits,  7 different ones
  after 2,000 rounds: the expert is right in 57%,  17% of the forgeries are clear digits,  8 different ones
  after 2,500 rounds: the expert is right in 61%,  28% of the forgeries are clear digits,  9 different ones
  after 3,000 rounds: the expert is right in 63%,  31% of the forgeries are clear digits, 10 different ones

The best forgeries
          ##               ##::               ##OO               ##OO
        OOOO             oooo....           oo##..               ##OO
      oo##    ##         OO::               ::                   ##OO
    ..##    ####         ##..               oo  ::             ####oo
    OO##..####         oo##OOoooooo         ########..         ######..oo
    ##########           ##..  ooOO         ####  OOoo         OO##  OOOO
          ##..           ##::  oo##         OO##  ####           ##  ####
          ##             ..####OO..           ######..           OO####
  the judge takes them for 4, 6, 6, 6; copies from the book: 0 of 200

If one of them is too strong
  the expert learns ten times as fast: expert right in 69%, 38% clear, 9 different ones
  the forger learns ten times as fast: expert right in 55%, 6% clear, 2 different ones
```

[Back to the project](../README.md)
