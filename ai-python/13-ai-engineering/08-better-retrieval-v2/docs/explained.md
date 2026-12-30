# Better Retrieval: the story

**Something hot for my cold, please. And a dessert, but without chocolate. A search alone cannot do that. Perhaps a waiter who thinks for a moment can?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Two ready-made searches

![one can do what the other one cannot](images/two-ready-made-searches.svg)

*one can do what the other one cannot*

A small restaurant has twelve dishes. Some guests order by number: please send me number four thousand and seventy-six. Others have a wish: something hot, because I have a cold. We take two ready-made searches. The one from a library compares words, and rare words count more. It finds every number, four out of four, but not one of the eight wishes. The other one, a real model, looks for meaning. It gets five of the eight wishes, but not a single number. You know this from the version by hand. One can do what the other one cannot.

```text
by words:   wishes 0 of 8, numbers 4 of 4
by meaning: wishes 5 of 8, numbers 0 of 4
```

## Join the lists

![a hot pan is no remedy for a cold](images/join-the-lists.svg)

*a hot pan is no remedy for a cold*

So we join the two lists by rank, as before. Now all the numbers are right again. But the wishes drop from five to three! What has happened? A guest wants something hot. The search for words finds the word hot, in the recipe for scrambled eggs, because there is a hot pan in it. So it votes for the eggs, loudly, and with a clear conscience. In our tidy shop, something like that did not happen. In ordinary language, words turn up everywhere by accident. So joining is not free. You win something in one place, and lose something in another.

```text
together:   wishes 3 of 8, numbers 4 of 4
```

## The waiter takes a second look

![better than before, but still a trainee](images/the-waiter-takes-a-second-look.svg)

*better than before, but still a trainee*

Now a waiter comes in, a small language model. They get the guest's wish and the four best dishes, and may choose one. With that, the wishes go up from three to five, and all the numbers stay right. Nine of twelve, more than with any search before. That is good. But look what happens with a dessert without chocolate. On the shortlist, there are chocolate cake, lemonade, apple tart and fish curry. Our waiter brings lemonade! At least there is no chocolate in it. But they have forgotten that it should be a dessert. A small model is like a trainee on the first day.

```text
the guest says: a dessert without chocolate
the shortlist: chocolate cake, lemonade, apple tart, fish curry
the waiter chooses: lemonade
careful:    wishes 5 of 8, numbers 4 of 4
```

## How long should the list be?

![a long menu confuses the trainee](images/how-long-should-the-list-be.svg)

*a long menu confuses the trainee*

How many dishes should we show to the waiter? In the version by hand, it was simple: more is better, or at least not worse. With a real, small model, it is different. With one dish, there is nothing to choose, and three wishes are right. With two, it is six. With four or eight, it is only five. With a long menu, our trainee gets confused. You have to weigh up two things. If the list is short, the right dish may be missing. If it is long, there are more ways of being wrong. Where the best place is, no book will tell you. You have to try it out, with your own guests.

```text
1 dishes: wishes 3 of 8, numbers 4 of 4
2 dishes: wishes 6 of 8, numbers 4 of 4
4 dishes: wishes 5 of 8, numbers 4 of 4
8 dishes: wishes 5 of 8, numbers 4 of 4
```

## Where it is still wrong

![now you know where to repair](images/where-it-is-still-wrong.svg)

*now you know where to repair*

The most useful list is the one with the mistakes. There are three. Every time, the waiter brought lemonade, even to the guest with a cold. And every time, something better was on the shortlist: peppermint tea, chocolate cake, apple tart. So the searches have done their job, and the mistake lies with the waiter. That is good news, because now you know exactly where to repair. You could take a larger language model. Or a small network that has been trained for nothing else but this second look. Without this list, you would perhaps have spent a week improving the wrong part.

```text
I have a cold and want something hot: lemonade, on the shortlist: scrambled eggs, peppermint tea, fish curry, lemonade
a sweet surprise for a birthday party: lemonade, on the shortlist: lemonade, chocolate cake, apple tart, scrambled eggs
a dessert without chocolate: lemonade, on the shortlist: chocolate cake, lemonade, apple tart, fish curry
```

## What to remember

![measure every part by itself](images/what-to-remember.svg)

*measure every part by itself*

To sum up. A search for words and one by meaning complement each other. If you join them, look at what gets better, and also at what gets worse. A second look can help a lot, but it is only as good as the one who takes it. A long shortlist is not always better. And look at the mistakes one by one, because they tell you which part you have to repair. So far, the answer was always in a single text. But what if it is spread over several of them? Who is the boss of the person who repaired the lift? For that, we need a net, and we build it next.

```text
the guest says: a dessert without chocolate
the shortlist: chocolate cake, lemonade, apple tart, fish curry
the waiter chooses: lemonade
careful:    wishes 5 of 8, numbers 4 of 4
```

## Everything the demo prints

```text
Two ready-made searches
  by words:   wishes 0 of 8, numbers 4 of 4
  by meaning: wishes 5 of 8, numbers 0 of 4

Join the lists
  together:   wishes 3 of 8, numbers 4 of 4

The waiter takes a second look
  the guest says: a dessert without chocolate
  the shortlist: chocolate cake, lemonade, apple tart, fish curry
  the waiter chooses: lemonade
  careful:    wishes 5 of 8, numbers 4 of 4

How long is the shortlist
  1 dishes: wishes 3 of 8, numbers 4 of 4
  2 dishes: wishes 6 of 8, numbers 4 of 4
  4 dishes: wishes 5 of 8, numbers 4 of 4
  8 dishes: wishes 5 of 8, numbers 4 of 4

Where it is still wrong
  I have a cold and want something hot: lemonade, on the shortlist: scrambled eggs, peppermint tea, fish curry, lemonade
  a sweet surprise for a birthday party: lemonade, on the shortlist: lemonade, chocolate cake, apple tart, scrambled eggs
  a dessert without chocolate: lemonade, on the shortlist: chocolate cake, lemonade, apple tart, fish curry
```

[Back to the project](../README.md)
