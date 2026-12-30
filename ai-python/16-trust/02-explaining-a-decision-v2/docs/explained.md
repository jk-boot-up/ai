# Explaining a Decision: the story

**One new column, and suddenly the model is twice as good. Everybody is delighted, until somebody asks why.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Too many orders

![forty years, or a short cut](images/too-many-orders.svg)

*forty years, or a short cut*

With four columns, we let them come into the room in every possible order, and wrote down what changed. That was twenty-four orders. No problem. But now we have a table of flats, with fifteen columns: size, floor, garden, and so on. How many orders are there now? More than a million million. If you tried a thousand of them in each second, you would need forty years. For one flat! But our model consists of many small trees, and with trees, it is clear which ways are possible at all. A library makes use of that. It gets exactly the same shares, and takes only a moment.

```text
4 columns: 24 orders, 15 columns: 1,307,674,368,000
```

## One flat

![the shares add up exactly](images/one-flat.svg)

*the shares add up exactly*

Let us look at a flat. Seventy-nine square metres, on the seventh floor, and no lift. The model says: six hundred and seventy-three euros. Why? If it knew nothing at all, it would say seven hundred and seventy, because that is the average. Then the reasons come in. That there is no lift takes away seventy-eight. The seventh floor takes away another forty-two. It is quiet there, and that adds nineteen. There is no garden, minus seventeen. And everything else together adds a little. Do the sum, and you get exactly what the model says. Nothing is left over, and nothing is counted twice.

```text
79 square metres, floor 7 without a lift, 3.8 km to the centre
the average flat: 770 euros
lift                -78
floor               -42
noisy               +19
garden              -17
everything else     +22
the model says: 673 euros
```

## What counts for everybody

![the made-up columns count for almost nothing](images/what-counts-for-everybody.svg)

*the made-up columns count for almost nothing*

That was one flat. If we do the same with five hundred, we see what counts on the whole. The size is far ahead, and moves the rent by two hundred and thirty-four euros on average. Then come the lift and the way to the centre, with a good seventy each. In the table, there are also eight columns that mean nothing at all. We made them up by rolling dice. Does the model notice? Yes. All eight together only move the rent by eight euros. So you can also use the shares for tidying up. Whatever moves nothing can be thrown out.

```text
size: moves the rent by 234 euros on average
lift: moves the rent by 72 euros on average
km to the centre: moves the rent by 71 euros on average
noisy: moves the rent by 28 euros on average
the eight columns without meaning, together: 8 euros
```

## It depends

![the same floor, good here and bad there](images/it-depends.svg)

*the same floor, good here and bad there*

Is a high floor good or bad? What would you say? It depends! In a house with a lift, people love the view, and the flats at the top are dearer than those at the bottom. Without a lift, they think of their shopping bags. There, the top takes away a hundred and twenty-seven euros. The model has found that out by itself, and nobody had told it. A simple rule, so many euros for each floor, would never have captured that. So when somebody asks, how important is the floor, then ask back: for which house? That is often the most honest answer.

```text
with a lift: at the bottom +68, at the top +114 euros
without a lift: at the bottom +1, at the top -127 euros
```

## Too good to be true

![the answer was hidden in the question](images/too-good-to-be-true.svg)

*the answer was hidden in the question*

Now somebody adds a new column to the table, the insurance. And suddenly, the model is only off by twenty-four euros, and no longer by forty-three. Everybody claps. But we ask the library what the model is looking at now. Almost only at the insurance! The size hardly counts any more. How can that be? We ask around, and find out that the insurance is calculated from the rent. So it already contains the answer. With a new flat, for which nobody knows the rent, there is no insurance yet, either. The model would be useless there. No exam would have shown us that, but one question did.

```text
off by 43 euros before, and by only 24 with a new column
insurance: moves the rent by 247 euros on average
size: moves the rent by 11 euros on average
```

## What to remember

![ask what it is looking at](images/what-to-remember.svg)

*ask what it is looking at*

To sum up. A library can share out an answer among many columns, exactly, and without trying every order. For one flat, the shares tell you why. For many flats, they tell you what counts. The same thing can be good here and bad there. And if a model is suddenly much too good, look at what it is looking at. But remember that you see the model, and not the world. So far, everybody meant well with our models. But what if somebody wants to deceive one, with a picture that looks quite normal to us?

```text
79 square metres, floor 7 without a lift, 3.8 km to the centre
the average flat: 770 euros
lift                -78
floor               -42
noisy               +19
garden              -17
everything else     +22
the model says: 673 euros
```

## Everything the demo prints

```text
Too many orders
  4 columns: 24 orders, 15 columns: 1,307,674,368,000

One flat
  79 square metres, floor 7 without a lift, 3.8 km to the centre
  the average flat: 770 euros
  lift                -78
  floor               -42
  noisy               +19
  garden              -17
  everything else     +22
  the model says: 673 euros

What counts for everybody
  size: moves the rent by 234 euros on average
  lift: moves the rent by 72 euros on average
  km to the centre: moves the rent by 71 euros on average
  noisy: moves the rent by 28 euros on average
  the eight columns without meaning, together: 8 euros

It depends
  with a lift: at the bottom +68, at the top +114 euros
  without a lift: at the bottom +1, at the top -127 euros

Too good to be true
  off by 43 euros before, and by only 24 with a new column
  insurance: moves the rent by 247 euros on average
  size: moves the rent by 11 euros on average
```

[Back to the project](../README.md)
