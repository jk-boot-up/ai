# Self-Attention with PyTorch: the story

**The cup does not fit into the box because it is too large. Who is it? A network learns by itself where to look.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Who is it?

![one word at the end decides](images/who-is-it.svg)

*one word at the end decides*

The cup does not fit into the box because it is too large. What is too large? The cup, of course. And now: the cup does not fit into the box because it is too small. Suddenly, it is the box! Only one word has changed, right at the end, and the small word it means something else. You did not even notice that you were solving a riddle. For computers, this was very hard for a long time. Such sentences were even suggested as a test of whether a machine really understands.

```text
the ball does not fit into the bag because it is too small -> bag
into the box the bag does not fit because it is too small -> box
the box does not fit into the ring because it is too small -> ring
```

## It learns only from examples

![from guessing to perfect](images/it-learns-only-from-examples.svg)

*from guessing to perfect*

We build a network that looks twice. The word it may look at all the others, and in the end it has to point to one of the thirteen places. We only show it riddles and answers. We say nothing about large and small, and nothing about how to proceed. Before training, it is right in eight percent of all cases, so it is only guessing. After four hundred handfuls of riddles, it is one hundred percent. And these are new sentences, partly with the box in front and the cup behind.

```text
before: 8% right; there are 13 places
after:  100% right; surprise 2.60 -> 0.000
```

## First the clue, then the thing

![two looks, like a detective](images/first-the-clue-then-the-thing.svg)

*two looks, like a detective*

How does it do that? We can watch where the word it is looking. In the first round, it looks at the end of the sentence. In one case, eighty percent go to the word large. In the other, it looks at the words just before the end. That is enough for it to know which case it is. In the second round, it looks for the thing. For too large, it goes to the ring with one hundred percent, and for too small, to the drawer. First find the clue, and then find who is meant. Just like a detective.

```text
too large, look once: large (place 13) 80%, is (place 11) 20%
too large, look again: ring (place 2) 100%, fit (place 5) 0%
too small, look once: is (place 11) 100%, too (place 12) 0%
too small, look again: drawer (place 8) 100%, does (place 3) 0%
```

## Why two rounds?

![every round can ask better questions](images/why-two-rounds.svg)

*every round can ask better questions*

Why is one look not enough? Because it does not know at first what it should look for. The question, which thing do I need, depends on the clue. And it has to fetch that clue first. After the first round, the word it is no longer the same. It now carries something like: I mean the one that is too large. With this new knowledge, it can ask a better question. That is why large language models look again and again, often dozens of times. Each round can build on what the last one has found out.

```text
too large, look once: large (place 13) 80%, is (place 11) 20%
too large, look again: ring (place 2) 100%, fit (place 5) 0%
too small, look once: is (place 11) 100%, too (place 12) 0%
too small, look again: drawer (place 8) 100%, does (place 3) 0%
```

## One line is enough

![the same result, but faster](images/one-line-is-enough.svg)

*the same result, but faster*

In the library, all of this is one ready-made function: compare the question and the label, make shares, mix the content. We have checked that the same comes out as by hand. So why should you use the ready-made one? It is not only shorter. It never has to write down the whole table of shares, and so it needs much less memory. And it uses the graphics chip as well as possible. You now know what happens in there. So you may use it with a clear conscience.

```text
the ready-made function gives the same: True
```

## The price of looking

![ten times the words, a hundred times the work](images/the-price-of-looking.svg)

*ten times the words, a hundred times the work*

Everybody looks at everybody. For a hundred words, that is ten thousand looks. For a thousand, one million. For a hundred thousand words, about as many as in a thick novel, it is ten billion! The table of shares alone would then need twenty thousand megabytes, more than twice the whole memory of a small computer. Ten times as many words cost one hundred times as much. This is why language models have a limit for how much they can read at once. And it is why so many people look for shortcuts here.

```text
    100 words:         10,000 looks,      0.02 MB for the shares with 16 bits each
  1,000 words:      1,000,000 looks,      2.00 MB for the shares with 16 bits each
 10,000 words:    100,000,000 looks,    200.00 MB for the shares with 16 bits each
100,000 words: 10,000,000,000 looks, 20,000.00 MB for the shares with 16 bits each
```

## What to remember

![first the clue, then the answer](images/what-to-remember.svg)

*first the clue, then the answer*

To sum up. A network can learn by itself where to look, only from examples. In several rounds, it first finds a clue, and with that it can ask a better question. So the small word it finds out who is meant. In the library, one line is enough for that, and it saves memory. The price grows with the square of the length. But our word could only ask one question in each round. What if it wants to know several things at the same time? Then we need several readers.

```text
too large, look once: large (place 13) 80%, is (place 11) 20%
too large, look again: ring (place 2) 100%, fit (place 5) 0%
too small, look once: is (place 11) 100%, too (place 12) 0%
too small, look again: drawer (place 8) 100%, does (place 3) 0%
```

## Everything the demo prints

```text
Who is it
  the ball does not fit into the bag because it is too small -> bag
  into the box the bag does not fit because it is too small -> box
  the box does not fit into the ring because it is too small -> ring

It learns to look
  before: 8% right; there are 13 places
  after:  100% right; surprise 2.60 -> 0.000

Where does it look
  too large, look once: large (place 13) 80%, is (place 11) 20%
  too large, look again: ring (place 2) 100%, fit (place 5) 0%
  too small, look once: is (place 11) 100%, too (place 12) 0%
  too small, look again: drawer (place 8) 100%, does (place 3) 0%

One line in the library
  the ready-made function gives the same: True

The price
      100 words:         10,000 looks,      0.02 MB for the shares with 16 bits each
    1,000 words:      1,000,000 looks,      2.00 MB for the shares with 16 bits each
   10,000 words:    100,000,000 looks,    200.00 MB for the shares with 16 bits each
  100,000 words: 10,000,000,000 looks, 20,000.00 MB for the shares with 16 bits each
```

[Back to the project](../README.md)
