# Running a Very Big Model: the story

**Some models are so large that they do not fit on any single chip. How do you plan their home, and how do several chips share the work?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Does the elephant fit in?

![measure the garage first](images/does-the-elephant-fit-in.svg)

*measure the garage first*

You want to keep an elephant. Before you buy one, you had better measure your garage. With very large models, it is the same. A small one with eight billion weights takes up sixteen gigabytes, or only four, if you store it less exactly. That may still fit into a good laptop. A large one with seventy billion needs one hundred and forty. And a giant with six hundred and seventy-one billion needs over one thousand three hundred gigabytes! No single chip in the world has that much room. So how do people run something like that anyway?

```text
small                  8 billion weights: 16 bits     16 GB, 8 bits    8 GB, 4 bits    4 GB
big                   70 billion weights: 16 bits    140 GB, 8 bits   70 GB, 4 bits   35 GB
giant with experts   671 billion weights: 16 bits  1,342 GB, 8 bits  671 GB, 4 bits  336 GB
```

## And then come the guests

![a kitchen alone is not a restaurant](images/and-then-come-the-guests.svg)

*a kitchen alone is not a restaurant*

The weights are not everything. A model has to remember something for every word that it has already read, or it would have to start again each time. For one person with eight thousand words, that is less than three gigabytes. But if fifty people are talking to it at once, it is one hundred and thirty-one. That is almost as much as the model itself! And if they all bring a whole book, it becomes more than one thousand six hundred. So a restaurant does not only need a kitchen. It also needs tables for the guests.

```text
big,  1 people with   8,000 words each:     2.6 GB
big, 50 people with   8,000 words each:   131.1 GB
big, 50 people with 100,000 words each: 1,638.4 GB
```

## How many chips?

![each costs as much as a car](images/how-many-chips.svg)

*each costs as much as a car*

Now we can plan. One large graphics chip has eighty gigabytes, and a little of it has to stay free. For the small model with fifty people, one is enough. The big one needs four. And here is a surprise. Even if we store it four times smaller, it still needs four! That is because the notes of the guests now take up most of the room, and they have not shrunk. For the giant, it is sixteen chips. Each of them costs as much as a car. So most people rent such computers by the hour, and do not buy them.

```text
small               16 bits, 50 people with 8,000 words:  1 chips with 80 GB each
big                 16 bits, 50 people with 8,000 words:  4 chips with 80 GB each
big                  4 bits, 50 people with 8,000 words:  4 chips with 80 GB each
giant with experts   8 bits, 50 people with 8,000 words: 16 chips with 80 GB each
```

## What makes it slow?

![the way to the cellar takes the time](images/what-makes-it-slow.svg)

*the way to the cellar takes the time*

What do you think makes such a model slow? The calculating? No, it is the fetching! For every single word, all the weights have to be brought from memory once. It is like a cook who has to walk to the cellar for each pinch of salt. On a small computer, the small model manages about eighteen words in a second. The big one would only do two there. On four fast chips, it is fifty-seven. And the giant? It could be even faster, because it is a house full of experts. For each word, it fetches only a small part of its weights.

```text
small, 4 bits, on a small computer: 18 words a second
big, 4 bits, there (if it fitted):  2
big, 16 bits, on 4 chips:           57
giant, 8 bits, on 16 chips:         at most 865
```

## Side by side, or one after the other

![strips, or floors](images/side-by-side-or-one-after-the-other.svg)

*strips, or floors*

How do several chips share the work? There are two ways. Side by side: every table is cut into strips, and each chip gets one. They all work on the same word, and add up their parts at the end. Or one after the other: the first chip does the lower floors, and hands its result on to the next. We rehearse both with four pretended chips. The result is exactly the same as with one alone. But side by side, they have to send each other eight times as much. So these chips have to be very closely connected.

```text
side by side on 4 chips: the same result True; each keeps 65,536 of 262,144 weights, and gets 1,536 numbers
one after the other:     the same result True; each keeps two of eight floors, and gets 192 numbers
```

## Nobody has to wait

![whoever is finished makes room](images/nobody-has-to-wait.svg)

*whoever is finished makes room*

Such chips are expensive, so they should never be idle. Sixty-four people ask questions. Some answers are short, and some are very long. If we always take eight people together, everybody waits for the slowest. Only thirty-five percent of the places are busy then. It is like a boat that only leaves when all the passengers have come back. We can do better. As soon as somebody has finished, the next person gets in. Now eighty-two percent of the places are busy, and everything is done in less than half the time. All large services work in this way.

```text
in groups of 8            2,860 steps, 35% of the places are busy
whoever is free moves up  1,220 steps, 82% of the places are busy
```

## What to remember

![first the plan, and then the elephant](images/what-to-remember.svg)

*first the plan, and then the elephant*

To sum up. For a very large model, you need room for the weights, and also for what it remembers of all the people. How fast it is depends above all on how quickly the weights can be fetched. Several chips share the work side by side, or floor by floor, and the result stays the same. And if everybody moves up at once, hardly anything stands idle. Our plan would really work, with four large graphics chips. But most of us will never need a giant. A small model that has learned the right things is often enough. And how it learns to answer comes next.

```text
vllm serve meta-llama/Llama-3.3-70B-Instruct --tensor-parallel-size 4 --max-model-len 8000
needs: 4 graphics chips with 80 GB each, 256 GB of ordinary memory, 200 GB of disk space
```

## Everything the demo prints

```text
Does it fit
  small                  8 billion weights: 16 bits     16 GB, 8 bits    8 GB, 4 bits    4 GB
  big                   70 billion weights: 16 bits    140 GB, 8 bits   70 GB, 4 bits   35 GB
  giant with experts   671 billion weights: 16 bits  1,342 GB, 8 bits  671 GB, 4 bits  336 GB

What it has to remember
  big,  1 people with   8,000 words each:     2.6 GB
  big, 50 people with   8,000 words each:   131.1 GB
  big, 50 people with 100,000 words each: 1,638.4 GB

How many chips
  small               16 bits, 50 people with 8,000 words:  1 chips with 80 GB each
  big                 16 bits, 50 people with 8,000 words:  4 chips with 80 GB each
  big                  4 bits, 50 people with 8,000 words:  4 chips with 80 GB each
  giant with experts   8 bits, 50 people with 8,000 words: 16 chips with 80 GB each

How fast
  small, 4 bits, on a small computer: 18 words a second
  big, 4 bits, there (if it fitted):  2
  big, 16 bits, on 4 chips:           57
  giant, 8 bits, on 16 chips:         at most 865

A rehearsal
  side by side on 4 chips: the same result True; each keeps 65,536 of 262,144 weights, and gets 1,536 numbers
  one after the other:     the same result True; each keeps two of eight floors, and gets 192 numbers

Nobody has to wait
  in groups of 8            2,860 steps, 35% of the places are busy
  whoever is free moves up  1,220 steps, 82% of the places are busy

Start it for real
  vllm serve meta-llama/Llama-3.3-70B-Instruct --tensor-parallel-size 4 --max-model-len 8000
  needs: 4 graphics chips with 80 GB each, 256 GB of ordinary memory, 200 GB of disk space
```

[Back to the project](../README.md)
