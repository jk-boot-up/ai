# Vectors and Similarity: the story

**Which two friends like the same films? A taste becomes a list of numbers, and two lists can be compared.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Can you calculate with a taste?

![every taste is an arrow](images/can-you-calculate-with-a-taste.svg)

*every taste is an arrow*

Four friends want to go to the cinema. Ann, Ben, Cleo and Dan. Which two of them should go together? We ask each one two questions: how much do you like action films, and how much do you like love stories? The answer is a number from minus five, for hating them, to plus five, for loving them. Ann says four and one. Ben says two for action, and one half for love stories. Cleo says one and four. And Dan says minus four and minus one, so he hates both. Such a list of numbers is called a vector. Imagine a map, and draw an arrow from the middle to the place that the two numbers name. Every taste is now an arrow.

```text
Ann: action 4, love stories 1
Ben: action 2, love stories 0.5
Cleo: action 1, love stories 4
Dan: action -4, love stories -1
```

## Is the nearest one the most alike?

![2.1 to Ben, 4.2 to Cleo](images/is-the-nearest-one-the-most-alike.svg)

*2.1 to Ben, 4.2 to Cleo*

How do we compare two arrows? The simple idea is to measure how far apart their tips are, with a ruler. From Ann to Ben it is about two. From Ann to Cleo it is about four. So Ann is closer to Ben, and that sounds right. But there is something odd. Ben likes exactly the same things as Ann, action much more than love stories. He is just less excited about everything. Should that count as a difference? For choosing a film, no. We need a measure that looks at the direction of the arrows, and not at how long they are.

```text
Ann and Ben: 2.1 apart
Ann and Cleo: 4.2 apart
```

## Multiply, then add up

![Ann, compared with the other three](images/multiply-then-add-up.svg)

*Ann, compared with the other three*

There is a small calculation that does it, called the dot product. Take two lists. Multiply the first numbers, multiply the second numbers, and add the results up. For Ann and Ben: four times two is eight, and one times a half is a half. Together that is eight and a half. Why does this measure similarity? If both like the same thing, both numbers are large, and the product is very large. If one loves what the other hates, the product is negative. For Ann and Cleo we get four plus four, so eight. For Ann and Dan it is minus sixteen minus one, so minus seventeen. The sign already tells us that Dan is the opposite of Ann.

```text
Ann and Ben: 4 * 2 + 1 * 0.5 = 8.5
Ann and Cleo: 4 * 1 + 1 * 4 = 8
Ann and Dan: 4 * -4 + 1 * -1 = -17
```

## Only the direction counts

![the cosine of the angle](images/only-the-direction-counts.svg)

*the cosine of the angle*

Now look at the results again. Ben got eight and a half, and Cleo got eight. That is almost the same, although Ben is clearly more like Ann! The reason is that Cleo's arrow is much longer. So we take the length out: we divide by the length of both arrows. What is left is a number between minus one and one, called the cosine. One means the same direction. Zero means nothing in common. Minus one means exactly opposite. For Ann and Ben it is one, although Ben is less excited. For Ann and Cleo it is about one half. And for Ann and Dan it is minus one.

```text
the length of Ann is 4.12, and of Ben 2.06
Ann and Ben: 1.00
Ann and Cleo: 0.47
Ann and Dan: -1.00
```

## Who goes with whom

![Ann and Ben point the same way](images/who-goes-with-whom.svg)

*Ann and Ben point the same way*

Now the answer is easy. For each friend, we work out the cosine with all others, and take the largest. Ann and Ben go together, with a perfect one. Cleo is most like Ann and Ben, with one half, so she might join them for a film with a bit of both. Dan is not like anybody. Even his best match is negative, and that is worth noticing. The most similar one is not always similar! A program that recommends something should be able to say: I have found nothing that fits.

```text
Ann is most like Ben: 1.00
Ben is most like Ann: 1.00
Cleo is most like Ann: 0.47
Dan is most like Cleo: -0.47
```

## From two numbers to hundreds

![the same idea, with more numbers](images/from-two-numbers-to-hundreds.svg)

*the same idea, with more numbers*

Two numbers are not much for a taste. But the calculation does not care how many there are. With three hundred numbers we cannot draw the arrow any more, and still we can multiply, add up, and divide. That is just what modern programs do: a word or a picture becomes several hundred numbers, and things with a similar meaning point in similar directions. In our demo, one person is compared with two thousand others at once. And a surprise: strangers with random tastes have almost nothing in common. So if two long arrows do point the same way, it is hardly ever luck.

```text
one person against 2,000, with 300 numbers each: the same results: True
all at once is more than ten times as fast: True
strangers with random tastes have almost nothing in common: at most 0.22
```

## What to remember

![similar things point the same way](images/what-to-remember.svg)

*similar things point the same way*

To sum up. A vector is a list of numbers, and you can picture it as an arrow. The dot product multiplies place by place, and adds up. Divide it by both lengths, and you get the cosine: one for the same direction, zero for nothing in common, minus one for opposite. Similar things point the same way. If you keep only one idea from the whole mathematics of this field, keep this one, because search, recommendations and language models are all built on it.

```text
the length of Ann is 4.12, and of Ben 2.06
Ann and Ben: 1.00
Ann and Cleo: 0.47
Ann and Dan: -1.00
```

## Everything the demo prints

```text
A person becomes a list of numbers
  Ann: action 4, love stories 1
  Ben: action 2, love stories 0.5
  Cleo: action 1, love stories 4
  Dan: action -4, love stories -1

The distance between two people
  Ann and Ben: 2.1 apart
  Ann and Cleo: 4.2 apart

Multiply place by place, and add up
  Ann and Ben: 4 * 2 + 1 * 0.5 = 8.5
  Ann and Cleo: 4 * 1 + 1 * 4 = 8
  Ann and Dan: 4 * -4 + 1 * -1 = -17

Only the direction counts
  the length of Ann is 4.12, and of Ben 2.06
  Ann and Ben: 1.00
  Ann and Cleo: 0.47
  Ann and Dan: -1.00

Who goes to the cinema with whom
  Ann is most like Ben: 1.00
  Ben is most like Ann: 1.00
  Cleo is most like Ann: 0.47
  Dan is most like Cleo: -0.47

The same with many numbers
  one person against 2,000, with 300 numbers each: the same results: True
  all at once is more than ten times as fast: True
  strangers with random tastes have almost nothing in common: at most 0.22
```

[Back to the project](../README.md)
