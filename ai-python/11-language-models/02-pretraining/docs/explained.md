# Pretraining: the story

**A model that knows nothing reads a real book, on this computer, from the first word on. What does it learn in half a minute?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The only book

![one part is for the test](images/the-only-book.svg)

*one part is for the test*

Somebody has never read a single word in their life. Now you give them one book. What will they know about language afterwards? We try it with a machine. The book is the manual that comes with every Python, almost eighty thousand words. It is not exactly a thriller, but it is a real text, written by people. We cut it into about two hundred thousand pieces. And we keep the last tenth secret. Later, we will test with it whether the model has understood something, or whether it has only learned the book by heart.

```text
78,873 words, 201,556 pieces; the last tenth is kept secret
```

## A model that knows nothing

![this is how every model begins](images/a-model-that-knows-nothing.svg)

*this is how every model begins*

The model has about half a million weights, and all of them are pure chance. We measure its surprise at the secret text: almost seven. That is exactly as much as if it were only guessing among a thousand pieces. We let it write something anyway. It produces scraps of words, without any sense, like somebody who falls asleep on their keyboard. No large language model began in any other way. On its first day, even the most famous one was just as stupid as this one. Everything it can do later comes from reading.

```text
531,968 weights; surprise 6.96, and pure guessing would be 6.91
The functionutwh defin� ifictionary interpre ne also handpr
```

## It reads and reads

![both fall: it really learns something](images/it-reads-and-reads.svg)

*both fall: it really learns something*

Now it reads. It always gets sixty-four pieces in a row, and has to guess what comes next. After fifty steps, the surprise has fallen to about six. It has noticed that some words are frequent. After two hundred, it is four and a half. After seven hundred, three point three. And with the secret part? There, it is three point seven, a little worse. So it already knows some passages of its book by heart. As long as both fall, everything is fine. If the secret one rises again, it is time to stop.

```text
after  50 steps: surprise 6.15 in training, 5.80 with the secret part
after 200 steps: surprise 4.56 in training, 4.53 with the secret part
after 700 steps: surprise 3.32 in training, 3.74 with the secret part
```

## Warm up, run, slow down

![slow, fast, and slow again](images/warm-up-run-slow-down.svg)

*slow, fast, and slow again*

How large should each step be? Always the same is not a good idea. At the beginning, everything is chance, and large steps would do damage. So it warms up first, like a runner. Within fifty steps, the pace rises to its highest value. In the middle, it is still a good half of that. And at the end, it becomes very small, so that nothing gets broken any more. It is like parking a car. You drive quickly to the car park, and for the last few centimetres, you are very careful. Almost all large models are trained at such a pace.

```text
pace at the beginning, at step 50, in the middle and at the end: 0.00006, 0.00300, 0.00175, 0.00015
```

## What does it write?

![it knows the sound, but not yet the meaning](images/what-does-it-write.svg)

*it knows the sound, but not yet the meaning*

And what does it write now? The function object. This stances of the module is known in the context. If the same instance. It is still nonsense, but what nonsense! Suddenly there are real words, sentences with a beginning and an end, brackets that are closed again. It sounds like a manual that somebody mumbles in their sleep. In half a minute, it has learned how this language sounds, but not yet what it means. For that, it would have to read much more. Between this mumbling and a clever answer lies nothing but reading, a great deal of reading.

```text
The function object). This stances of the module is nown in the context. If the same "len()" instance
If the class attribute attribute define class. classes "__class__" is the "__class__" and "__class__" attribute is in "__class__" and "__
A list of the target list. The "pr()" call "is" statement. If the "*" clause is not a exception
```

## After a power cut

![save everything, even the dice](images/after-a-power-cut.svg)

*save everything, even the dice*

Our training takes half a minute. That of a large model takes months. What if the power goes out on the way? Then everything would be lost! So you save regularly: the weights, but also how far you have got, how much momentum there was, and even the state of the dice. If you forget one of these, it goes on differently from before. We have tried it out. We go back to step two hundred, start again, and do it twice. The same result comes out both times, down to the last digit.

```text
goes on at step 200, and comes to the same result every time: True
```

## What to remember

![nothing but reading, only much more of it](images/what-to-remember.svg)

*nothing but reading, only much more of it*

To sum up. A model begins with pure chance, and learns by guessing the next piece again and again. A secret part of the text shows whether it understands, or only learns by heart. It starts slowly, runs, and slows down. And it saves regularly. Our model has read about seven hundred thousand pieces. A large one reads twenty million times as many, on thousands of chips, for weeks. That costs a fortune. So before you begin, you should know what is worth more: a bigger model, or more text? There is a rule for that.

```text
this one read 716,800 pieces; a large one reads 15,000,000,000,000, twenty million times as many
```

## Everything the demo prints

```text
The only book
  78,873 words, 201,556 pieces; the last tenth is kept secret

A model that knows nothing
  531,968 weights; surprise 6.96, and pure guessing would be 6.91
  The functionutwh defin� ifictionary interpre ne also handpr

It reads and reads
  after  50 steps: surprise 6.15 in training, 5.80 with the secret part
  after 200 steps: surprise 4.56 in training, 4.53 with the secret part
  after 700 steps: surprise 3.32 in training, 3.74 with the secret part

How fast
  pace at the beginning, at step 50, in the middle and at the end: 0.00006, 0.00300, 0.00175, 0.00015

It writes
  The function object). This stances of the module is nown in the context. If the same "len()" instance
  If the class attribute attribute define class. classes "__class__" is the "__class__" and "__class__" attribute is in "__class__" and "__
  A list of the target list. The "pr()" call "is" statement. If the "*" clause is not a exception

After a power cut
  goes on at step 200, and comes to the same result every time: True

What a large model needs
  this one read 716,800 pieces; a large one reads 15,000,000,000,000, twenty million times as many
```

[Back to the project](../README.md)
