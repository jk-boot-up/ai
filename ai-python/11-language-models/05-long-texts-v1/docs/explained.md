# Long Texts: the story

**Twice as long a text means four times as much work. How do you read a whole book, then?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## How long is a book?

![twice as long means four times as much work](images/how-long-is-a-book.svg)

*twice as long means four times as much work*

Imagine a round of introductions at which everybody shakes hands with everybody. With ten people, that is quick. With a thousand, you stand there until evening. It is the same in a transformer, because each word looks at all the words before it. For a letter, that is forty-five thousand looks. For a report, it is already fifty million. And for a novel, over seven billion! The table with all the shares would take almost twenty-nine thousand megabytes. That is far too much for an ordinary computer. So how does anybody read a whole book?

```text
a letter      300 words:        45,150 looks,         0 MB for the table of shares
a report   10,000 words:    50,005,000 looks,       200 MB for the table of shares
a novel   120,000 words: 7,200,060,000 looks,    28,800 MB for the table of shares
```

## Do not write everything down

![less memory, the same result](images/do-not-write-everything-down.svg)

*less memory, the same result*

First, the memory. Who says that the whole table has to lie on the desk at the same time? We take only fifty words at once, work out their shares, collect what they need, and wipe the table clean. Then come the next fifty. The result is exactly the same, but the table is forty times smaller. It is like washing up in a small kitchen. You do not need room for all the plates at once. The number of plates stays the same, though. So this saves memory, but not a single look. All good programs do it like that.

```text
portions of 500: the same result True, the table has 1,000,000 places in place of 4,000,000
portions of  50: the same result True, the table has   100,000 places in place of 4,000,000
```

## Only the neighbours

![what is far away does not exist](images/only-the-neighbours.svg)

*what is far away does not exist*

To save work as well, we have to do without something. Most of what a word needs stands close by. So everybody looks only at the last hundred words. In place of two million looks, there are fewer than two hundred thousand. That is wonderful, but there is a catch. We have hidden a needle far in front in the text, and the last word is looking for it. When everybody sees everything, it is found. With the window, it is out of sight. It gets zero percent. What is too far away simply does not exist any more.

```text
the last 100 words: 195,050 looks in place of 2,001,000; the needle gets 0% of the attention, with everything 95%
the last 400 words: 720,200 looks in place of 2,001,000; the needle gets 0% of the attention, with everything 95%
```

## Hand it on

![from neighbour to neighbour](images/hand-it-on.svg)

*from neighbour to neighbour*

But a transformer has several floors, and that helps. Think of a row of people passing on a message. On the first floor, a word tells its neighbours what it knows. On the second floor, they pass it on, and so on. With one floor, news travels ninety-nine words. With four floors, three hundred and ninety-six. And with twelve, almost twelve hundred. So the window is small, but the news gets much further. Of course, you know this game from children's parties. With each station, a little gets lost. That is why it is better if very important things can be seen directly.

```text
 1 floor  with windows of 100: news travels    99 words far (calculated: 99)
 4 floors with windows of 100: news travels   396 words far (calculated: 396)
12 floors with windows of 100: news travels 1,188 words far (calculated: 1,188)
```

## A notice board

![neighbours, and a notice board](images/a-notice-board.svg)

*neighbours, and a notice board*

That is what a notice board is for. In every office, there is a place that everybody passes, and that is where the important things hang. We allow every word to look at its neighbours, and also at the first ten words of the text. It is often there that the task stands: please summarise this report. That costs only about ten percent more looks. And a needle at the very beginning is now found with certainty. Without the board, it got zero percent. With it, almost everything. A small board is worth more than a much larger window.

```text
 0 places on the board: 195,050 looks, the needle at the very beginning gets 0%
10 places on the board: 214,005 looks, the needle at the very beginning gets 100%
```

## The larger the haystack

![much hay takes a lot of attention](images/the-larger-the-haystack.svg)

*much hay takes a lot of attention*

Suppose you had endless memory, and everybody could look at everything. Would all be well then? Not quite. The attention of a word is always one hundred percent in total, and it is spread over everything. With a hundred words, the needle gets ninety-nine percent. With a thousand, still the same. But with eight thousand, only sixty-one. Each piece of hay takes only a tiny little bit, but there is so much hay! So a model that can swallow a whole book has not necessarily read it carefully. You have to test that, with needles at different places.

```text
  100 words: the needle gets 99%
1,000 words: the needle gets 99%
8,000 words: the needle gets 61%
```

## What to remember

![three ways to read a book](images/what-to-remember.svg)

*three ways to read a book*

To sum up. When everybody looks at everybody, a text that is twice as long costs four times as much. Portions save memory, and change nothing in the result. A window saves work, but does not see what is far away. Several floors hand news on, and a notice board keeps the important things in view. And even if everything fits in, the attention becomes thinner. So put into the text only what is needed. In the next project, a model that has practised only with short texts suddenly gets a long one.

```text
a letter      300 words:        45,150 looks,         0 MB for the table of shares
a report   10,000 words:    50,005,000 looks,       200 MB for the table of shares
a novel   120,000 words: 7,200,060,000 looks,    28,800 MB for the table of shares
```

## Everything the demo prints

```text
How long is a book
  a letter      300 words:        45,150 looks,         0 MB for the table of shares
  a report   10,000 words:    50,005,000 looks,       200 MB for the table of shares
  a novel   120,000 words: 7,200,060,000 looks,    28,800 MB for the table of shares

In portions
  portions of 500: the same result True, the table has 1,000,000 places in place of 4,000,000
  portions of  50: the same result True, the table has   100,000 places in place of 4,000,000

Only the neighbours
  the last 100 words: 195,050 looks in place of 2,001,000; the needle gets 0% of the attention, with everything 95%
  the last 400 words: 720,200 looks in place of 2,001,000; the needle gets 0% of the attention, with everything 95%

Hand it on
   1 floor  with windows of 100: news travels    99 words far (calculated: 99)
   4 floors with windows of 100: news travels   396 words far (calculated: 396)
  12 floors with windows of 100: news travels 1,188 words far (calculated: 1,188)

A notice board
   0 places on the board: 195,050 looks, the needle at the very beginning gets 0%
  10 places on the board: 214,005 looks, the needle at the very beginning gets 100%

The larger the haystack
    100 words: the needle gets 99%
  1,000 words: the needle gets 99%
  8,000 words: the needle gets 61%
```

[Back to the project](../README.md)
