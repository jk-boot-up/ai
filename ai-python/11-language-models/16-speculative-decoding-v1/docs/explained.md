# Speculative Decoding: the story

**A quick helper writes ahead, and the master only checks. The text is exactly as good as if the master had written it alone.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The master alone

![one call for every single word](images/the-master-alone.svg)

*one call for every single word*

An old master writes letters. Every single word is carefully considered, and so it takes a long time. For forty words, he has to dip his pen forty times. But listen: once upon a. Everybody knows what comes next! Does it really take a master for that? It is the same with large language models. They work through all of their weights for each word, even if it is just a full stop. Our master is tiny. He has counted which word comes after which three others. But the problem is the same: one word, one call.

```text
the old man sea went and was happy and the bird was and the boat was old . the bird sang . ...
40 words, and 40 calls of the master
```

## The helper

![not the same, but they have something in common](images/the-helper.svg)

*not the same, but they have something in common*

So he gets a helper. The helper is quick, but he is not so well educated. He only ever looks at the very last word. After, the old man, the master thinks: went, with forty-one percent, or had, with thirty-nine. The helper thinks: went, with fifteen, and had, with four. For was and gave, on the other hand, he gives too much. So they do not have the same opinion. But they have something in common, and this is what we can use. All shares taken together, they agree in thirty-nine percent.

```text
the old man went  master  41%, helper  15%
the old man had   master  39%, helper   4%
the old man was   master   2%, helper   9%
the old man gave  master   1%, helper   4%
in common: 39%
```

## Together

![four guesses, and one look](images/together.svg)

*four guesses, and one look*

This is how it goes. The helper quickly writes four words ahead. Then the master takes one look at all four. The trick is that a large model can check several words at the same time, and that takes hardly longer than one. The first word is right, the second one too, the third one is not. So he crosses it out, and puts in his own. That makes three words with one single call. For four hundred words, he now needs only one hundred and fifty calls, in place of four hundred. And the text is still his.

```text
the old man went to the sea boat went man the sea was red . a bird sat on the was calm ...
400 words, 150 calls of the master, 2.7 words for each call; 251 guesses counted
```

## Is it really still his text?

![nobody could ever notice](images/is-it-really-still-his-text.svg)

*nobody could ever notice*

Really? Does the helper not leave his mark on it? That is what the rule is for. If the master finds a word at least as likely as the helper does, it counts. If the helper has overestimated it, it only counts sometimes, just often enough. And if it does not count, one is drawn from the words that the helper had neglected. We have tried that sixty thousand times. Went: forty-one point five percent with the master, and forty-one point six for both together. All the others match as well. So nobody could ever find out that a helper was at work.

```text
went  master 41.5%, together 41.6%
had   master 38.8%, together 38.7%
was   master 2.1%, together 2.1%
gave  master 1.1%, together 0.9%
```

## How far ahead?

![a few words ahead, but not too many](images/how-far-ahead.svg)

*a few words ahead, but not too many*

How far should the helper run ahead? If he costs a tenth of the master, we can work it out. With one word ahead, sixty-eight percent of the work is left. With four words, it is only forty-nine. But with sixteen, it is seventy again! Why? If the third word is already wrong, the other thirteen were in vain. It is like somebody who runs ahead at a crossroads without asking. If it was the wrong way, they have to come all the way back. So a few words are best, and how many depends on how good the helper is.

```text
 1 words ahead: 371 calls of the master,   371 of the helper; if he costs a tenth, that is 68% of the work
 2 words ahead: 284 calls of the master,   568 of the helper; if he costs a tenth, that is 57% of the work
 4 words ahead: 208 calls of the master,   832 of the helper; if he costs a tenth, that is 49% of the work
 8 words ahead: 177 calls of the master, 1,416 of the helper; if he costs a tenth, that is 53% of the work
16 words ahead: 162 calls of the master, 2,592 of the helper; if he costs a tenth, that is 70% of the work
```

## What to remember

![guess quickly, and check once](images/what-to-remember.svg)

*guess quickly, and check once*

To sum up. A quick helper guesses some words ahead, and the master checks them all with one look. Whatever he agrees with stays. A strict rule ensures that the text is exactly as if he had written it alone. How much it saves depends on how alike the two of them think. Even a very bad helper, who only knows which words are frequent, halves the calls here. But that is a tiny world with short words. What does it look like with two real transformers that write whole stories?

```text
somebody who only knows which words are frequent: 290 calls for 600 words
```

## Everything the demo prints

```text
The master alone
  the old man sea went and was happy and the bird was and the boat was old . the bird sang . ...
  40 words, and 40 calls of the master

Who thinks what comes next
  the old man went  master  41%, helper  15%
  the old man had   master  39%, helper   4%
  the old man was   master   2%, helper   9%
  the old man gave  master   1%, helper   4%
  in common: 39%

Together
  the old man went to the sea boat went man the sea was red . a bird sat on the was calm ...
  400 words, 150 calls of the master, 2.7 words for each call; 251 guesses counted

Is it still the same
  went  master 41.5%, together 41.6%
  had   master 38.8%, together 38.7%
  was   master 2.1%, together 2.1%
  gave  master 1.1%, together 0.9%

How far ahead
   1 words ahead: 371 calls of the master,   371 of the helper; if he costs a tenth, that is 68% of the work
   2 words ahead: 284 calls of the master,   568 of the helper; if he costs a tenth, that is 57% of the work
   4 words ahead: 208 calls of the master,   832 of the helper; if he costs a tenth, that is 49% of the work
   8 words ahead: 177 calls of the master, 1,416 of the helper; if he costs a tenth, that is 53% of the work
  16 words ahead: 162 calls of the master, 2,592 of the helper; if he costs a tenth, that is 70% of the work

A bad helper
  somebody who only knows which words are frequent: 290 calls for 600 words
```

[Back to the project](../README.md)
