# N-Gram Language Model: the story

**A phone guesses your next word, although it only counts. It is the great-grandfather of all language models.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Three words above the keyboard

![count what came after what](images/three-words-above-the-keyboard.svg)

*count what came after what*

You take your phone and write: I am. Above the keyboard, three words already appear: at, on, late. How does it know that? It cannot read your thoughts. It has only looked at your old messages, and it has counted. Here, there are thirty-six short ones. After the word the, bus came five times, station three times, cinema three times, train once and pizza once. That is all the phone knows. It is a very simple list: what came after what, and how often.

```text
36 messages, 54 different words
after "the": bus 5, station 3, cinema 3, train 1, pizza 1
```

## Look two words back

![the last two words decide](images/look-two-words-back.svg)

*the last two words decide*

If you only look at the last word, it is not very exact. So the phone looks at the last two. After I am, there is at, on, or late. After do you want, it says to, with ninety-five percent! It has never seen anything else there. And if you have not written anything yet, it suggests I, see and we, because most messages begin like that. It sounds clever, but nothing in it has understood anything. It is only a very good memory.

```text
 ...             i 27%, see 11%, we 11%
i am ...         at 28%, on 28%, late 14%
see you ...      at 33%, tomorrow 17%, soon 16%
do you want ...  to 95%, you 0%, the 0%
```

## What it has never seen

![nothing is ever completely impossible](images/what-it-has-never-seen.svg)

*nothing is ever completely impossible*

What if you write something new? After at the, pizza has never come so far. If you only count, that would be impossible, with a chance of zero. But you may well want to write: at the pizza place. So nothing may ever be completely impossible. The phone then asks a shorter memory: how often does pizza come after the? And how often at all? It mixes these answers in. So pizza gets two percent. That is not much, but it is not zero. This little bit of doubt is very important.

```text
"cinema" after "at the": counted 1 time, 22%
"pizza" after "at the": counted 0 times, but still 2.0%
```

## How far back should it look?

![low is good, and two words back is best](images/how-far-back-should-it-look.svg)

*low is good, and two words back is best*

Would it be better to look four words back? We measure between how many words the phone wavers. Without any memory, it is about thirty. With one word, five. With two, four on new messages. With four words, it is five again! It has learned the old messages by heart, for there it is better than ever. But with new ones, it finds nothing that fits. You know this from everywhere in this course: whoever learns by heart fails with something new. With so few messages, two words back is best.

```text
0 words back: wavers between 35.1 words on known messages, 31.0 on new ones
1 words back: wavers between  4.0 words on known messages,  4.9 on new ones
2 words back: wavers between  2.3 words on known messages,  4.1 on new ones
4 words back: wavers between  1.8 words on known messages,  5.0 on new ones
```

## Let it write by itself

![guess a word, put it at the end, guess again](images/let-it-write-by-itself.svg)

*guess a word, put it at the end, guess again*

Now for the fun part. We always take a word that the phone suggests, and put it at the end. Then we ask again. So the phone writes whole messages alone! With little courage, it takes the most likely words: I am at home. It is right, but a little boring. With more courage, it is more colourful: I will be home soon. With far too much, nonsense comes out. Every chat program works in just this way: guess a word, put it at the end, and guess again. And there, too, is a small wheel for the courage.

```text
courage 0.3: i am at home / i am at the station / i am on my way home
courage 1.0: i am at home / i am late today / i will be home soon
courage 3.0: i be at i are and home we us to can on for / i am at cinema when way tomorrow tomorrow be go so tired us / i will are our the much be late am when when our for
```

## It does not understand

![it only sees the last two words](images/it-does-not-understand.svg)

*it only sees the last two words*

But do not be fooled. We write: the bus is late, so I am. You would expect: angry, or late as well. The phone suggests: at. And if the bus is early, it says exactly the same. It only looks at the last two words, and there is I am in both cases. What happened earlier in the sentence is gone. For real language, that is far too little, for sentences have a thread that runs from the beginning to the end. So we need a better memory. That is what comes next.

```text
the bus is late so i am ... at
the bus is early so i am ... at
```

## What to remember

![guess the next word, again and again](images/what-to-remember.svg)

*guess the next word, again and again*

To sum up. A language model says how likely each next word is. The simplest one only counts what came after the last words. If it knows nothing, it asks a shorter memory, and nothing is ever impossible. A longer memory is not always better, because then it learns by heart. If you let it guess again and again, it writes by itself. It does not understand anything. And yet, this very task, guessing the next word, has become the key to the most powerful machines of our time.

```text
36 messages, 54 different words
after "the": bus 5, station 3, cinema 3, train 1, pizza 1
```

## Everything the demo prints

```text
Count what comes next
  36 messages, 54 different words
  after "the": bus 5, station 3, cinema 3, train 1, pizza 1

The words above the keyboard
   ...             i 27%, see 11%, we 11%
  i am ...         at 28%, on 28%, late 14%
  see you ...      at 33%, tomorrow 17%, soon 16%
  do you want ...  to 95%, you 0%, the 0%

Never seen before
  "cinema" after "at the": counted 1 time, 22%
  "pizza" after "at the": counted 0 times, but still 2.0%

How long a memory
  0 words back: wavers between 35.1 words on known messages, 31.0 on new ones
  1 words back: wavers between  4.0 words on known messages,  4.9 on new ones
  2 words back: wavers between  2.3 words on known messages,  4.1 on new ones
  4 words back: wavers between  1.8 words on known messages,  5.0 on new ones

The phone writes by itself
  courage 0.3: i am at home / i am at the station / i am on my way home
  courage 1.0: i am at home / i am late today / i will be home soon
  courage 3.0: i be at i are and home we us to can on for / i am at cinema when way tomorrow tomorrow be go so tired us / i will are our the much be late am when when our for

It does not understand
  the bus is late so i am ... at
  the bus is early so i am ... at
```

[Back to the project](../README.md)
