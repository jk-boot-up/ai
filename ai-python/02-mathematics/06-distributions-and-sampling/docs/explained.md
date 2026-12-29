# Distributions and Sampling: the story

**A bus never takes the same time twice. But ten thousand trips have a shape, and the shape can be trusted.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## When do I have to leave?

![five trips, and nearly all differ](images/when-do-i-have-to-leave.svg)

*five trips, and nearly all differ*

You take the bus to work, and you want to know when to leave the house. You write down five trips: twenty-nine minutes, thirty-one, thirty-one, twenty-eight, thirty. No two days are quite the same, because of the traffic lights. There are ten of them on the way, and at each one the bus waits for a moment, sometimes nothing, sometimes two minutes. Nobody can say how long tomorrow's trip will take. But does that mean that we know nothing?

```text
five trips, in minutes: 29, 31, 31, 28, 30
```

## Many trips have a shape

![ten thousand trips in boxes](images/many-trips-have-a-shape.svg)

*ten thousand trips in boxes*

Let the computer make ten thousand trips, and sort them into boxes of two minutes each. Now something wonderful happens. Seven out of ten trips take between twenty-eight and thirty-two minutes. Shorter and longer ones are rarer, equally on both sides. Below twenty-six or above thirty-four there is hardly anything. The boxes form a hill, high in the middle and flat at both ends, like a bell. Why? For a very long trip, all ten lights would have to be red. That almost never happens. Mostly, a bad light is made up for by a good one. Whenever many small, independent things add up, you get this same bell.

```text
24 to 26 minutes: #                                 1.3%
26 to 28 minutes: #############                     12.5%
28 to 30 minutes: #################################### 35.9%
30 to 32 minutes: #################################### 35.6%
32 to 34 minutes: #############                     13.1%
34 to 36 minutes: ##                                1.5%
36 to 38 minutes:                                   0.0%
```

## Two numbers are enough

![the mean, and the deviation of 1.8 minutes](images/two-numbers-are-enough.svg)

*the mean, and the deviation of 1.8 minutes*

We can describe the whole hill with just two numbers. The first is the mean, the usual average. It says where the middle is: thirty minutes. The other one says how wide the hill is. It is called the standard deviation, and it tells you how far a trip usually lies from the middle. Here it is about two minutes. For every bell, a simple rule holds. About two thirds of all trips are at most one deviation away from the middle. About ninety-five of a hundred are at most two deviations away. And with three, you have practically all of them.

```text
the mean is 30.0 minutes, the standard deviation 1.8
at most 1 deviation  from the mean: 68% of all trips
at most 2 deviations from the mean: 96% of all trips
at most 3 deviations from the mean: 100% of all trips
```

## Do not plan with the average

![34 minutes: late in about 2 of 100 trips](images/do-not-plan-with-the-average.svg)

*34 minutes: late in about 2 of 100 trips*

So when do you leave? Many people say: the bus takes thirty minutes on average, so I leave thirty minutes before. What happens? Half of the time, they are late! The average is the middle, and half of all trips take longer. Now add two deviations, about four minutes. With thirty-four minutes, you are late only two times in a hundred. Four minutes make that difference. So whenever somebody gives you an average, ask for the other number as well: and how much does it vary?

```text
with 30 minutes, half of the time too late: 50%
with two deviations more, 34 minutes, late in 2.2% of all trips
```

## How many people must I ask?

![off by how many minutes](images/how-many-people-must-i-ask.svg)

*off by how many minutes*

You are new in town, and you do not know the bus. So you ask other passengers how long their last trip took. If you ask one person, the answer is usually off by almost two minutes. The average of four answers is off by only about one minute. With sixteen answers it is less than half a minute. Did you hear the pattern? Four times as many answers make you twice as exact. That is good news, because a few answers already help a lot. And it is bad news, because the last bit of exactness is very expensive. A hundred answers are usually off by about a fifth of a minute.

```text
the average of   1 answers is usually off by 1.84 minutes
the average of   4 answers is usually off by 0.91 minutes
the average of  16 answers is usually off by 0.46 minutes
the average of 100 answers is usually off by 0.18 minutes
```

## Drawing at random

![a dart that lands anywhere on the ruler](images/drawing-at-random.svg)

*a dart that lands anywhere on the ruler*

One last trick, which you will meet again when a language model picks its next word. The weather is sunny with a chance of sixty percent, cloudy with thirty, and rainy with ten. How does a computer draw a day? It takes a ruler from zero to one. The first six tenths belong to the sun, the next three to the clouds, and the last tenth to the rain. Then it throws a dart at the ruler, and looks where it lands. In ten draws there was no rain at all. In ten thousand draws, the shares are almost exactly right.

```text
    10 days: {'sun': 8, 'clouds': 2, 'rain': 0}
10,000 days: {'sun': 6038, 'clouds': 2979, 'rain': 983}
```

## What to remember

![from a surprise to a shape](images/what-to-remember.svg)

*from a surprise to a shape*

To sum up. One event is a surprise, but many events have a shape. When many small things add up, the shape is a bell. The mean says where its middle is, and the standard deviation says how wide it is. Two deviations around the middle cover about ninety-five of a hundred. Never plan with the average alone. And to be twice as exact, ask four times as many.

```text
the mean is 30.0 minutes, the standard deviation 1.8
at most 1 deviation  from the mean: 68% of all trips
at most 2 deviations from the mean: 96% of all trips
at most 3 deviations from the mean: 100% of all trips
```

## Everything the demo prints

```text
One trip says little
  five trips, in minutes: 29, 31, 31, 28, 30

Ten thousand trips have a shape
  24 to 26 minutes: #                                 1.3%
  26 to 28 minutes: #############                     12.5%
  28 to 30 minutes: #################################### 35.9%
  30 to 32 minutes: #################################### 35.6%
  32 to 34 minutes: #############                     13.1%
  34 to 36 minutes: ##                                1.5%
  36 to 38 minutes:                                   0.0%

Two numbers describe it
  the mean is 30.0 minutes, the standard deviation 1.8
  at most 1 deviation  from the mean: 68% of all trips
  at most 2 deviations from the mean: 96% of all trips
  at most 3 deviations from the mean: 100% of all trips

When to leave the house
  with 30 minutes, half of the time too late: 50%
  with two deviations more, 34 minutes, late in 2.2% of all trips

How many people to ask
  the average of   1 answers is usually off by 1.84 minutes
  the average of   4 answers is usually off by 0.91 minutes
  the average of  16 answers is usually off by 0.46 minutes
  the average of 100 answers is usually off by 0.18 minutes

Drawing with different chances
      10 days: {'sun': 8, 'clouds': 2, 'rain': 0}
  10,000 days: {'sun': 6038, 'clouds': 2979, 'rain': 983}
```

[Back to the project](../README.md)
