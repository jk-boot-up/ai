# Speculative Decoding with PyTorch: the story

**A big writer and a helper eleven times smaller write sixty stories. The big one now has only a quarter of the work.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A big one and a small one

![one is thorough, and the other one quick](images/a-big-one-and-a-small-one.svg)

*one is thorough, and the other one quick*

In a workshop, there are two writers. Both have read the same three thousand stories. The master has one hundred and seven thousand weights, and the helper only ten thousand. That is eleven times fewer. If the helper wrote alone, he would mix things up again and again. The master almost never does that, but he takes much longer for each word. The question is, can we have the speed of the one, and the quality of the other? With tables of counted words, that worked. Now, two real transformers have to show whether it works for them as well.

```text
the master has 107,200 weights, the helper 10,032: 11 times fewer
```

## First, the master alone

![one call for each word](images/first-the-master-alone.svg)

*one call for each word*

First, the master writes alone. Sixty stories, one thousand nine hundred and thirty words, and so also one thousand nine hundred and thirty calls. Each time, he goes through all of his weights. Ninety-three percent of the stories are without a mistake. That is our measure. Whatever we do now, the stories must not get any worse. But look at such a story. One day Max went to the park. In the park. After that, only he can follow. Half of these words are no surprise to anybody. It is for exactly these that the master is much too good, and much too slow.

```text
60 stories, 1,930 words, 1,930 calls; 93% without a mistake
```

## Together

![a quarter of the calls, and just as good](images/together.svg)

*a quarter of the calls, and just as good*

Now with the helper. He writes four words ahead, the master looks at them once, and takes over what is right. Seventy-nine percent of all the guesses count. So the master is called only four hundred and seventy-seven times, for just as many words. That is over four words for each call! And the quality? Ninety-two percent of the stories are without a mistake. That is the same, apart from a little luck. So a quarter of the big calls is enough. And the helper hardly counts, because he is so light.

```text
60 stories, 1,936 words, 477 calls of the master: 4.1 words for each; 92% without a mistake
79% of the guesses counted
one day max went to the park . in the park he met a cat . the cat purred loudly . he ate a cake and the cat went home with max .
```

## Word for word the same

![not a single word is different](images/word-for-word-the-same.svg)

*not a single word is different*

Can we check it even more strictly? If the master always takes the likeliest word, there is no chance involved. Then there is only one possible story for each beginning. We write twenty stories in this way, once with the helper, and once without. If the helper changed anything at all, we would find it now. The result: twenty out of twenty are exactly the same, word for word. That is the beauty of this method. Most tricks for more speed cost a little quality. This one costs nothing at all. You only have to have some room for the helper in memory.

```text
with and without the helper, exactly the same story: 20 of 20
```

## A helper who only copies

![good for letters, and useless for stories](images/a-helper-who-only-copies.svg)

*good for letters, and useless for stories*

There is an even cheaper helper. He has no network at all. If the last word has already occurred, he guesses that it simply goes on as it did there. That costs nothing. In our stories, though, it is hardly any use. There is only a tiny bit more than one word for each call, because so little is repeated in them. But imagine that somebody asks: please correct this letter. Then most of the answer is the letter itself, and the copier is right nearly all the time. So it depends on the task which helper is the right one.

```text
he guesses that the story repeats itself: 1.03 words for each call, and he costs nothing
the same story as the master alone: True
```

## What to remember

![most words are easy](images/what-to-remember.svg)

*most words are easy*

To sum up. A small transformer writes ahead, and a big one checks. Here, that saves three quarters of the big calls, and the stories stay just as good. With the likeliest words, they are even the same, word for word. It works so well because most words in a text are easy. The hard ones are left to the master. We have now made models smaller, faster and more polite. But how do we actually know whether one is better than another? For that, we need a fair exam, and it is harder than you think.

```text
60 stories, 1,936 words, 477 calls of the master: 4.1 words for each; 92% without a mistake
79% of the guesses counted
one day max went to the park . in the park he met a cat . the cat purred loudly . he ate a cake and the cat went home with max .
```

## Everything the demo prints

```text
Two writers
  the master has 107,200 weights, the helper 10,032: 11 times fewer

The master alone
  60 stories, 1,930 words, 1,930 calls; 93% without a mistake

Together
  60 stories, 1,936 words, 477 calls of the master: 4.1 words for each; 92% without a mistake
  79% of the guesses counted
  one day max went to the park . in the park he met a cat . the cat purred loudly . he ate a cake and the cat went home with max .

Always the likeliest word
  with and without the helper, exactly the same story: 20 of 20

A helper without a network
  he guesses that the story repeats itself: 1.03 words for each call, and he costs nothing
  the same story as the master alone: True
```

[Back to the project](../README.md)
