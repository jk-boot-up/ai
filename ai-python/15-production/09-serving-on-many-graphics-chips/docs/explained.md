# Serving on Many Graphics Chips: the story

**The model does not fit into any computer in the world. And there are a thousand people waiting. How do the big companies do it?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## It does not fit

![it does not fit into any single chip](images/it-does-not-fit.svg)

*it does not fit into any single chip*

The small model that runs on our laptop has not even two billion weights. That is one gigabyte, and it fits in easily. Now we take one of the really large ones, with four hundred billion weights. Even if each of them takes only a single byte, that is four hundred gigabytes. A graphics chip for data centres, as expensive as a car, has eighty. So the model does not fit into any single chip, not even the best one. It is like an orchestra that wants to play in your living room. The question is not how fast they play. You simply cannot get them in.

```text
small: 1.7 billion weights, 1 GB
  this laptop, 6 GB: fits
  a chip for data centres, 80 GB: fits
very big: 400.0 billion weights, 400 GB
  this laptop, 6 GB: does not fit
  a chip for data centres, 80 GB: does not fit
```

## Share every table

![a slice of every layer for each chip](images/share-every-table.svg)

*a slice of every layer for each chip*

So several chips have to join forces. You already know that a model consists of large tables, and that a layer multiplies such a table by a row of numbers. Now we cut every table into eight strips. Each chip gets one strip, and calculates only its own part. After that, they put the eight parts together, and they have the complete result. We tried it out with a small table. The result is the same as on one chip, down to the last digit. So nobody has half a model. Each of them has an eighth of every single layer, and they all work at the same time.

```text
the very big model needs 8 chips together, each has 50 GB of it
a small table of 512 by 256, shared among 8: 16,384 numbers each
the same result as on one chip: yes
```

## Room for conversations

![every guest needs a chair](images/room-for-conversations.svg)

*every guest needs a chair*

Eight chips have six hundred and forty gigabytes together, and the model takes four hundred of them. What is the rest for? For the visitors. While the model is talking to somebody, it remembers something about each word, in every single layer. With eight thousand words, that is almost four gigabytes, for one single person! So fifty-two of them fit into one group at the same time. Most people do not expect that. The model itself is only there once, no matter how many people come. But every guest needs a chair, and the longer they talk, the wider the chair has to be.

```text
a conversation with 8,000 words takes 3.9 GB
so 52 visitors fit into one copy at the same time
```

## A thousand visitors

![the length counts as much as the number](images/a-thousand-visitors.svg)

*the length counts as much as the number*

Now a thousand people come. One group carries fifty-two of them. So we need twenty groups, each with eight chips and its own complete copy of the model. That makes a hundred and sixty chips. They need a hundred and twelve kilowatts, as much as a whole street of houses that are all cooking at the same time. That is only the chips, without the cooling. But if people only have short conversations, forty chips are enough. So the length of the conversations matters just as much as the number of people. And now you know why companies limit how much you may write.

```text
20 copies with 8 chips each: 160 chips
112 kilowatts for the chips alone
with short conversations of 2,000 words: 40 chips
```

## Why more chips are faster

![read the thick book together](images/why-more-chips-are-faster.svg)

*read the thick book together*

There is another reason for sharing. For every single word, all the weights have to be read once from the memory. That is what takes the time, and not the calculating. If four chips read at once, a visitor gets at most thirty words a second. With eight, it is sixty, and with sixteen, a hundred and twenty. It is like reading out a thick book. If eight people each take an eighth of it, you are finished eight times as quickly. In real life, it is a little less, because they have to talk to one another after each chapter. That is why the cables between the chips are so expensive.

```text
 4 chips together: at most 30 words a second for one visitor
 8 chips together: at most 60 words a second for one visitor
16 chips together: at most 120 words a second for one visitor
```

## The right desk

![somebody at the entrance remembers faces](images/the-right-desk.svg)

*somebody at the entrance remembers faces*

Twenty groups are standing side by side, like twenty desks. You come with your second question. To which desk are you sent? If it is simply the next one that is free, nobody there knows you. The rules of the shop, and everything that you have said so far, have to be read again. If you go back to the same desk as before, all of it is still in its memory. We counted. With any desk, sixty-four thousand words have to be read. With the right one, ten thousand. That is six times less work, only because somebody at the entrance remembers faces. In a good restaurant, it is no different.

```text
400 questions from 40 people, 20 desks
simply the next desk: 64,824 words to read
the desk that knows you: 10,560 words to read
```

## What to remember

![share, make room, and remember faces](images/what-to-remember.svg)

*share, make room, and remember faces*

To sum up. A very big model does not fit into any chip, so eight of them share every layer. That does not change the result, and it is faster as well. Besides the model, there has to be room for the conversations, and long ones need a lot of it. For many visitors, you set up whole copies side by side, and send everybody back to the desk that knows them. None of this will fit into your home. But the ideas are the same as with small models, only with bigger numbers. And now we turn round, and go in the other direction. How small can a model become, so that it fits into a telephone?

```text
the very big model needs 8 chips together, each has 50 GB of it
a small table of 512 by 256, shared among 8: 16,384 numbers each
the same result as on one chip: yes
```

## Everything the demo prints

```text
It does not fit
  small: 1.7 billion weights, 1 GB
    this laptop, 6 GB: fits
    a chip for data centres, 80 GB: fits
  very big: 400.0 billion weights, 400 GB
    this laptop, 6 GB: does not fit
    a chip for data centres, 80 GB: does not fit

Share every table
  the very big model needs 8 chips together, each has 50 GB of it
  a small table of 512 by 256, shared among 8: 16,384 numbers each
  the same result as on one chip: yes

Room for conversations
  a conversation with 8,000 words takes 3.9 GB
  so 52 visitors fit into one copy at the same time

A thousand visitors
  20 copies with 8 chips each: 160 chips
  112 kilowatts for the chips alone
  with short conversations of 2,000 words: 40 chips

Why more chips are faster
   4 chips together: at most 30 words a second for one visitor
   8 chips together: at most 60 words a second for one visitor
  16 chips together: at most 120 words a second for one visitor

The right desk
  400 questions from 40 people, 20 desks
  simply the next desk: 64,824 words to read
  the desk that knows you: 10,560 words to read
```

[Back to the project](../README.md)
