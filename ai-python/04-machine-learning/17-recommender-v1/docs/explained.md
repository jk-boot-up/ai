# Recommender: the story

**Which film will Anna like? Ask those who have the same taste, or discover the hidden tastes behind all the stars.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## What shall we watch?

![stars, and many holes](images/what-shall-we-watch.svg)

*stars, and many holes*

Five friends meet for a film evening. They have given stars to films that they have already seen, from one to five. Many boxes are still empty. Anna has not seen Moon Base, and neither has she seen The Wedding. Which one should she watch? The computer has no idea what these films are about. It does not know that one takes place in space, and the other in a church. It only sees this table with numbers and holes. Can you guess it anyway? Look at who gave the same stars as Anna.

```text
          Star Dust    Moon Base  Robot Heart   Paris Love  The Wedding        Tears
Anna              5            ?            4            1            ?            2
Ben               5            5            4            1            1            ?
Clara             1            ?            2            5            5            4
David             4            5            ?            2            1            1
Eva               ?            1            1            4            5            5
```

## Who is like Anna?

![from the same to the opposite](images/who-is-like-anna.svg)

*from the same to the opposite*

Anna loves Star Dust, and gave Paris Love a single star. Ben did exactly the same. So they have the same taste: plus zero point nine nine, where one is the highest. David is similar, too. With Clara, it is the other way round. She loves what Anna cannot stand, and gets almost minus one. We do not compare the plain stars. Some people are strict, and hardly ever give a five. So we ask how much a film was above or below each one's own average.

```text
Ben    +0.99
Clara  -0.97
David  +0.85
Eva    -0.77
```

## Ask those who are like you

![Moon Base for Anna](images/ask-those-who-are-like-you.svg)

*Moon Base for Anna*

Now we ask the others about the two films. Ben and David loved Moon Base. They have Anna's taste, so that counts a lot. Eva did not like it. But she nearly always sees things the opposite way, so that is a good sign, too! The result is five stars for Moon Base, and only one point two for The Wedding. The plain average of all people would have said three point seven and three. That is lukewarm advice that suits nobody. Whoever knows your friends can give you better advice.

```text
Moon Base    everybody's average 3.7, for Anna 5.0
The Wedding  everybody's average 3.0, for Anna 1.2
```

## Hidden tastes

![a few numbers for each person and each film](images/hidden-tastes.svg)

*a few numbers for each person and each film*

With three hundred people and sixty films, there is an even better idea. Suppose that there are a few hidden tastes. Perhaps one for space, and one for love stories. Each person gets a number for each: how much do you like it? Each film gets numbers, too: how much of it is inside? If both fit together, there are many stars. But nobody tells us these numbers. So we begin with random ones, and improve them until they explain all the stars that we know. First the people, then the films, and again and again.

```text
300 people, 60 films, 25% of the stars are known
the average of all       wrong by 0.83 stars
the average of the film  wrong by 0.79 stars
hidden tastes            wrong by 0.38 stars
```

## How good is it?

![half as many mistakes](images/how-good-is-it.svg)

*half as many mistakes*

Only a quarter of all the stars are known. We hide the rest, and compare later. Whoever always guesses the average is wrong by zero point eight stars. With the average of each film, it is hardly better, because people are so different. With hidden tastes, it is wrong by less than zero point four. That is only half as much! And it has never read a description of a film. It has discovered the tastes only from the pattern of the stars.

```text
300 people, 60 films, 25% of the stars are known
the average of all       wrong by 0.83 stars
the average of the film  wrong by 0.79 stars
hidden tastes            wrong by 0.38 stars
```

## Not too many tastes

![two tastes are best](images/not-too-many-tastes.svg)

*two tastes are best*

How many tastes should there be? With none, we only have the averages. With one, it gets better, and with two, it is best. We had built two into these made-up films, but the computer did not know that. With five or ten, the known stars are explained even better. But the hidden ones get worse! You know this by now. Whoever has too many numbers begins to learn single stars by heart. So here, too, we choose the size that does best on hidden stars.

```text
 0: known stars 0.73, hidden ones 0.79
 1: known stars 0.49, hidden ones 0.59
 2: known stars 0.29, hidden ones 0.38
 5: known stars 0.24, hidden ones 0.42
10: known stars 0.18, hidden ones 0.44
```

## What to remember

![no film was ever watched by the computer](images/what-to-remember.svg)

*no film was ever watched by the computer*

To sum up. To recommend something, you do not need to know anything about the things themselves. It is enough to know who liked what. Look for people with the same taste, and compare each with their own average. Or give everybody and everything a few hidden numbers, and learn them until they explain the known stars. Such learned numbers will come back later: every word in a language model has a list like that. And do not forget to surprise people now and then, or everybody will always watch the same.

```text
Moon Base    everybody's average 3.7, for Anna 5.0
The Wedding  everybody's average 3.0, for Anna 1.2
```

## Everything the demo prints

```text
Five friends, six films
            Star Dust    Moon Base  Robot Heart   Paris Love  The Wedding        Tears
  Anna              5            ?            4            1            ?            2
  Ben               5            5            4            1            1            ?
  Clara             1            ?            2            5            5            4
  David             4            5            ?            2            1            1
  Eva               ?            1            1            4            5            5

Who has the same taste as Anna
  Ben    +0.99
  Clara  -0.97
  David  +0.85
  Eva    -0.77

What Anna has not seen
  Moon Base    everybody's average 3.7, for Anna 5.0
  The Wedding  everybody's average 3.0, for Anna 1.2

A whole cinema
  300 people, 60 films, 25% of the stars are known
  the average of all       wrong by 0.83 stars
  the average of the film  wrong by 0.79 stars
  hidden tastes            wrong by 0.38 stars

How many hidden tastes
   0: known stars 0.73, hidden ones 0.79
   1: known stars 0.49, hidden ones 0.59
   2: known stars 0.29, hidden ones 0.38
   5: known stars 0.24, hidden ones 0.42
  10: known stars 0.18, hidden ones 0.44
```

[Back to the project](../README.md)
