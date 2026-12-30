# Recommender with SciPy and scikit-learn: the story

**The shop has no stars, only a list of who bought what. Which ten things should it show you?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A shop without stars

![most boxes are empty](images/a-shop-without-stars.svg)

*most boxes are empty*

A shop has two thousand customers and three hundred things. Nobody gives stars there. The shop only knows who has bought what. If you draw it as a table, with a row for each person and a column for each thing, only four of a hundred boxes are filled. The rest is empty. But careful! Empty does not mean that somebody does not like it. Perhaps they have never seen it. And we do not need to store the empty boxes at all. That makes the table more than ten times smaller.

```text
2,000 people, 300 things, 25,878 purchases: 4.3% of the table is filled
as a full table 4.8 MB, sparse 0.3 MB
```

## An honest exam

![hide it, and look for it](images/an-honest-exam.svg)

*hide it, and look for it*

How do you test suggestions without stars? With a trick. For each person, we secretly take away one thing that they have bought. Then the program makes a list of ten suggestions. If the hidden thing is on it, that is a hit. Ten random things would hit in only three percent of the cases. If we show everybody what is most popular, we get twenty-seven percent. That is not bad at all for such a simple idea, and we should always compare with it.

```text
one thing is hidden for 2,000 people; does it show up among ten suggestions?
what is popular  27%
bought together  49%
hidden tastes    48%
pure chance      3%
```

## Bought together

![how often the hidden thing is found](images/bought-together.svg)

*how often the hidden thing is found*

Now it gets personal. Which things are often bought by the same people? Whoever buys tea often buys a cup as well. So we look at everything that you already have, and suggest what goes with it. That hits in forty-nine percent of the cases, nearly twice as often as before. The second way are the hidden tastes, a few numbers for each person and each thing. They reach forty-eight percent. The two are practically equal, but the hidden tastes need far less memory.

```text
one thing is hidden for 2,000 people; does it show up among ten suggestions?
what is popular  27%
bought together  49%
hidden tastes    48%
pure chance      3%
```

## Does everybody see the same?

![personal lists bring more to light](images/does-everybody-see-the-same.svg)

*personal lists bring more to light*

There is another difference, and it is not visible in the hits. If you always show what is popular, only twenty of the three hundred things are ever shown to anybody. The other two hundred and eighty lie in the dark, and nobody will ever find them. So the popular becomes even more popular. With personal suggestions, about one hundred and ninety things appear. That is good for people with rare tastes, and it is good for the shop. Measure this, too, and not only the hits.

```text
what is popular  20 of 300 things are ever shown
bought together  184 of 300 things are ever shown
hidden tastes    190 of 300 things are ever shown
```

## How many tastes?

![ten is best, and eighty is too many](images/how-many-tastes.svg)

*ten is best, and eighty is too many*

How many hidden tastes should there be? With two, we get twenty-nine percent. With ten, it is forty-eight, and that is the best. With twenty it falls again, and with eighty there are only ten percent left. Why? With so many numbers, the model remembers exactly what each person has bought. And since the hidden thing was not bought, as far as it knows, it says: no interest. It has learned the table by heart, with all its holes.

```text
 2: 29%
 5: 37%
10: 48%
20: 37%
80: 10%
```

## Somebody new

![at first, only the popular things are left](images/somebody-new.svg)

*at first, only the popular things are left*

One problem remains. Today, somebody comes to the shop for the first time. They have bought nothing yet, so nobody is like them, and nothing goes together with anything. All their hidden tastes are zero. What can you do? Show them what is popular. Or simply ask: tell me three things that you like. After the first purchase, it already gets better. With a new thing that nobody has bought yet, it is just the same. This problem is called the cold start, and every shop has it.

```text
without any purchase, all hidden tastes are 0: only the popular things are left
so the newcomer sees 155, 196, 195, 166, 252 and so on
```

## What to remember

![traces are enough](images/what-to-remember.svg)

*traces are enough*

To sum up. You do not need stars, it is enough to know who has bought what. Store only the filled boxes. Test it by hiding a purchase and looking for it in the list. Always compare with what is simply popular. What is bought together, and hidden tastes, find almost twice as much, and they show far more different things. Do not take too many tastes, or the holes are learned by heart. And have an answer ready for somebody who is new.

```text
one thing is hidden for 2,000 people; does it show up among ten suggestions?
what is popular  27%
bought together  49%
hidden tastes    48%
pure chance      3%
```

## Everything the demo prints

```text
Who has bought what
  2,000 people, 300 things, 25,878 purchases: 4.3% of the table is filled
  as a full table 4.8 MB, sparse 0.3 MB

Hide one thing and look for it
  one thing is hidden for 2,000 people; does it show up among ten suggestions?
  what is popular  27%
  bought together  49%
  hidden tastes    48%
  pure chance      3%

Does everybody see the same
  what is popular  20 of 300 things are ever shown
  bought together  184 of 300 things are ever shown
  hidden tastes    190 of 300 things are ever shown

How many hidden tastes
   2: 29%
   5: 37%
  10: 48%
  20: 37%
  80: 10%

Somebody new
  without any purchase, all hidden tastes are 0: only the popular things are left
  so the newcomer sees 155, 196, 195, 166, 252 and so on
```

[Back to the project](../README.md)
