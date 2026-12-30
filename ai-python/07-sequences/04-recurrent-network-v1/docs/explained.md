# Recurrent Network: the story

**Read one word after another, and keep a memory. Then even the little word "not" is understood.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The little word not

![the same small word, with a different effect](images/the-little-word-not.svg)

*the same small word, with a different effect*

People write short opinions. The play was quite lovely. The song was not boring. The film was just sad, and not long. Who likes it, and who does not? You see it at once. But look closely: the word not turns everything round, if it stands before the opinion. In not long, it has nothing to do with it. A program that only counts words is lost here. It is right in forty-eight percent of the cases. It would be no worse if it tossed a coin.

```text
the film was just sad and not long            does not like it
the play was quite lovely                     likes it
the book was awful                            does not like it
the song was not boring                       likes it
```

## How do you read?

![word plus old memory becomes new memory](images/how-do-you-read.svg)

*word plus old memory becomes new memory*

How do you read a sentence yourself? Not all at once, but one word after another. And you keep in mind what has come so far. That is exactly what we build now. The network has a memory of sixteen numbers. At first, it is empty. Then the first word comes. From the word and the old memory, it makes a new one. Then the next word comes, and again: word plus old memory becomes new memory. It always uses the same weights. So it can read a sentence of any length.

```text
3 words, 4 states of the memory with 16 numbers each; before the first word it is empty
```

## Watch it read

![does it sound as if they liked it?](images/watch-it-read.svg)

*does it sound as if they liked it?*

After twelve rounds, it gets every new opinion right, one hundred percent. Let us look inside while it reads. After each word, we ask: does it sound as if they liked it? The film was: sixty-five percent. Then comes not, and really. It is still undecided. And then good. In that moment, it falls to zero! It has remembered the not, and has turned the good round. In the other sentence, good comes without a not, and it stays at one hundred, even though a not follows later.

```text
the 35%  film 47%  was 65%  not 95%  really 87%  good 0%
the 35%  film 47%  was 65%  really 86%  good 99%  and 88%  not 99%  long 100%
```

## Back through time

![from the end back to the beginning](images/back-through-time.svg)

*from the end back to the beginning*

How did it learn that? Only at the end does it find out whether it was right. Then the blame has to go back. From the last word to the one before, and so on, up to the beginning. It really walks back through time! At every word, it is multiplied by the same weights. In this way, the not in the middle also finds out that it was important. If you roll the sentence out in front of you, it looks like a deep network with one layer for every word.

```text
at the last word 0.469, ten words earlier 0.052, at the first word 0.0275
"not", then 1 small word, then good: likes it 0%
"not", then 20 small words, then good: likes it 37%
```

## It forgets quickly

![the further back, the less arrives](images/it-forgets-quickly.svg)

*the further back, the less arrives*

You can already guess the problem. In every step back, some of the blame gets lost. At the last word, there is zero point four seven. Ten words earlier, zero point zero five, only a tenth of it. At the beginning of a long sentence, almost nothing arrives. We test it. Not, then one small word, then good: it understands. But put twenty small words in between, and it says thirty-seven percent, so it is no longer sure. It has almost forgotten the not. Its memory is short.

```text
at the last word 0.469, ten words earlier 0.052, at the first word 0.0275
"not", then 1 small word, then good: likes it 0%
"not", then 20 small words, then good: likes it 37%
```

## What to remember

![good for short sentences, but it forgets quickly](images/what-to-remember.svg)

*good for short sentences, but it forgets quickly*

To sum up. A network with a memory reads word after word. Each time, it mixes the new word with what it already knows, always with the same weights. So the order counts, and it can understand a small word like not. When learning, the blame walks back through time, from the end to the beginning. On the way, it gets weaker, so the network forgets quickly. It writes its whole memory anew at each word. What it lacks is a diary, in which important things simply stay.

```text
3 words, 4 states of the memory with 16 numbers each; before the first word it is empty
```

## Everything the demo prints

```text
Opinions
  the film was just sad and not long            does not like it
  the play was quite lovely                     likes it
  the book was awful                            does not like it
  the song was not boring                       likes it

Without the order
  only counting words: 48% of the new opinions right

A memory that is written anew
  3 words, 4 states of the memory with 16 numbers each; before the first word it is empty

It learns to read
  before: 52% right
  after:  100% right

Watch it read
  the 35%  film 47%  was 65%  not 95%  really 87%  good 0%
  the 35%  film 47%  was 65%  really 86%  good 99%  and 88%  not 99%  long 100%

The blame walks back through time
  at the last word 0.469, ten words earlier 0.052, at the first word 0.0275
  "not", then 1 small word, then good: likes it 0%
  "not", then 20 small words, then good: likes it 37%
```

[Back to the project](../README.md)
