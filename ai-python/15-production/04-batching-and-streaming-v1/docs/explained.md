# Batching and Streaming: the story

**Two hundred people want to talk to one model. If they queue up, the last one waits for more than two minutes. With moving stairs, everybody gets on at once.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Two hundred visitors

![the bus drives anyway](images/two-hundred-visitors.svg)

*the bus drives anyway*

Your help desk is a success. Within less than a minute, two hundred people want something from it. They do not come neatly one after the other, but just as they like. Some answers have only five words, others four hundred, and nobody knows that beforehand. You have one single graphics chip. How do you serve them all? There is something you should know about such a chip. Writing one word for one person takes twenty-one thousandths of a second. For sixteen people at once, it takes only thirty-six. It is like a bus. Whether one person is on board or sixteen, it drives anyway.

```text
200 questions in 56 seconds, the answers have between 5 and 400 words
```

## One after the other

![a big bus with one passenger](images/one-after-the-other.svg)

*a big bus with one passenger*

The simplest way is a queue. Whoever is at the front is served until they have finished, and then it is the next one's turn. It is fair, and simply programmed. But the chip is nearly empty all the time, like a big bus with a single passenger. It writes forty-eight words a second. More visitors arrive than it can serve, and the queue gets longer and longer. On average, people wait for seventy-seven seconds until the first word appears. Who would do that? After ten seconds, most of them would have closed the page again.

```text
48 words a second, the first word comes after 77 seconds
```

## The bus

![everybody waits for the longest answer](images/the-bus.svg)

*everybody waits for the longest answer*

So we fill the bus. Up to sixteen people get on, and the chip writes for all of them at the same time. Now it is ninety-nine words a second, twice as many. The first word comes after twenty-five seconds. That is better, but still not good. Why? Because nobody may get off before the last stop. If one person wants a long story, all the others sit there with their finished answers, and their seats are wasted. And whoever arrives at the bus stop just after it has left has to wait for the whole trip.

```text
99 words a second, the first word comes after 25.4 seconds
```

## The moving stairs

![on and off, after every word](images/the-moving-stairs.svg)

*on and off, after every word*

Think of moving stairs in a department store. Nobody waits until they are full. You get on when you come, and get off when you are at the top. We do the same. After every single word, we look: who has finished? They get off. Who is waiting? They get on. The chip is always well filled. Now it writes one hundred and fifty-seven words a second, more than three times as many as in the beginning. And the first word is there after four hundredths of a second, in place of seventy-seven seconds. It is the same chip and the same model. Only the order is different.

```text
157 words a second, the first word comes after 0.04 seconds
```

## Word by word

![the bread comes first](images/word-by-word.svg)

*the bread comes first*

There is one more thing we can do, and it costs nothing at all. Until now, we could have waited for the complete answer, and then shown it. The visitor would stare at an empty page for more than a second, and with long answers, for much longer. So we show each word as soon as it is there. The last word does not come any earlier. But you can begin to read at once, and you notice that something is happening. It is like in a restaurant. If the bread is on the table right away, nobody complains about the wait for the main course.

```text
without streaming, a visitor waits 1.2 seconds, and sees nothing until then
with streaming, the first word is there after 0.04 seconds
```

## When too many come

![for a long time nothing, and then a jam](images/when-too-many-come.svg)

*for a long time nothing, and then a jam*

How many visitors can the stairs carry? We let more and more of them come. With four a second, everything is fine. With eight, most of them notice nothing, but one in twenty already waits for about two seconds. With twelve, it is seven seconds for the unlucky ones, and with sixteen, almost twenty. Do you notice something? It does not get worse evenly. For a long time, nothing happens, and then suddenly, it all jams, as on a motorway. So watch the unlucky ones, and not only the average. They tell you early that you will soon need a second chip.

```text
visitors a second   first word   for the unlucky
                4       0.04 s            0.05 s
                8       0.29 s            1.97 s
               12       2.59 s            7.46 s
               16       8.97 s           19.58 s
```

## What to remember

![the same chip, but a better order](images/what-to-remember.svg)

*the same chip, but a better order*

To sum up. A graphics chip can write for many people at once, and it would be a waste to let it work for only one. A bus is better than a queue, but everybody waits for the slowest. With moving stairs, people get on and off after every word, and that makes the chip fuller, and the wait shorter. Show the words as soon as they are there. And look at the unlucky ones, because they notice a jam first. All of this was calculated on paper. In the next version, real visitors come, all at the same time.

```text
157 words a second, the first word comes after 0.04 seconds
```

## Everything the demo prints

```text
Two hundred visitors
  200 questions in 56 seconds, the answers have between 5 and 400 words

One after the other
  48 words a second, the first word comes after 77 seconds

The bus
  99 words a second, the first word comes after 25.4 seconds

The moving stairs
  157 words a second, the first word comes after 0.04 seconds

Word by word
  without streaming, a visitor waits 1.2 seconds, and sees nothing until then
  with streaming, the first word is there after 0.04 seconds

When too many come
  visitors a second   first word   for the unlucky
                  4       0.04 s            0.05 s
                  8       0.29 s            1.97 s
                 12       2.59 s            7.46 s
                 16       8.97 s           19.58 s
```

[Back to the project](../README.md)
