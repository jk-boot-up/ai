# Tokeniser with a Library: the story

**The same scissors and glue, but fast, and for every language and every emoji. Nothing is unknown any more.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A whole book

![the same work, only much faster](images/a-whole-book.svg)

*the same work, only much faster*

By hand, we cut up a few lines about bakers. Now we take a small book with two thousand sentences: the doctor discovered the bread without any help, and more like that. Our own program would be slow here, because it counts everything anew after each rule. The library does the same work in a moment. It counts pairs, glues the most frequent one, and counts again. You already know everything that happens inside. That is a good feeling when you use a library.

```text
2,000 sentences, for example: the doctor discovered the bread without any help.
```

## How long should the list be?

![until there is nothing left to glue](images/how-long-should-the-list-be.svg)

*until there is nothing left to glue*

At the beginning, there are only the smallest parts, and each sentence has about fifty-five pieces. With three hundred on the list, it is thirty-one. With four hundred, not even fifteen. We allow up to six hundred, but the machine stops at four hundred and thirty-five. Why? There is nothing left to glue! Every word in the book is now one single piece. In a real library full of books, that never happens. There are always more rare words, and you have to decide yourself when to stop.

```text
259 pieces: 54.9 for each sentence
300 pieces: 31.1 for each sentence
400 pieces: 14.5 for each sentence
435 pieces: 10.0 for each sentence
```

## Nothing is unknown

![everything consists of bytes](images/nothing-is-unknown.svg)

*everything consists of bytes*

Do you remember the zebra? By hand, a letter that we had never seen became a question mark. Here comes the trick. In a computer, every text consists of bytes, and there are only two hundred and fifty-six of them. If we begin with those in place of letters, we can cut everything. The German word for cheese, Japanese, a smiling face: everything goes in, and comes out again unchanged. The machine has never seen a smiling face. It simply takes its four bytes.

```text
Käse -> 5 pieces -> Käse; 5 bytes
日本 -> 6 pieces -> 日本; 6 bytes
🙂 -> 4 pieces -> 🙂; 4 bytes
```

## Is that fair?

![the same sentence, almost three times the price](images/is-that-fair.svg)

*the same sentence, almost three times the price*

But not everybody pays the same. The baker baked the bread takes seven pieces in English. The same sentence in German takes twenty! The machine has only read an English book, so it has no pieces for German words. It has to put them together from crumbs. That is more than a detail. Many services charge for each piece, and more pieces also mean more waiting. So people whose language was rare in training pay more for the same sentence. Whoever builds a list of pieces also decides about fairness.

```text
 7 pieces: the baker baked the bread
20 pieces: der Bäcker backte das Brot
```

## Ready for a network

![a frame, and filling for short texts](images/ready-for-a-network.svg)

*a frame, and filling for short texts*

Two small things are still missing. A network has to know where a text begins, and where it ends. So there are special signs for that, which never occur in normal text. And it wants to read many texts at the same time. But one has ten pieces, and the other has eleven. So the shorter one is filled up with a sign that means nothing. A second list says what is real and what is only filling. Otherwise, the network would try to find a meaning in the empty places.

```text
<start>the doctor finished.<end><pad>
both have the length 11; real are 10 and 11
```

## What to remember

![every text, in every language](images/what-to-remember.svg)

*every text, in every language*

To sum up. In real life, you let a library cut your text. It counts and glues, just as you did by hand. It begins with bytes, and therefore it can cut every language and every emoji. Special signs mark the start and the end, and short texts are filled up. Always keep the pieces and the model together, because the numbers only make sense in this pair. And remember that rare languages pay more. Now we have numbers. How do they get a meaning? The words have to look at each other.

```text
the _old _baker _bake d _the _b read .
the _young e st _baker _re b ake d _ it .
```

## Everything the demo prints

```text
A small book
  2,000 sentences, for example: the doctor discovered the bread without any help.

How many pieces
  259 pieces: 54.9 for each sentence
  300 pieces: 31.1 for each sentence
  400 pieces: 14.5 for each sentence
  435 pieces: 10.0 for each sentence

Cut it
  the _old _baker _bake d _the _b read .
  the _young e st _baker _re b ake d _ it .

Nothing is unknown
  Käse -> 5 pieces -> Käse; 5 bytes
  日本 -> 6 pieces -> 日本; 6 bytes
  🙂 -> 4 pieces -> 🙂; 4 bytes

A fair price
   7 pieces: the baker baked the bread
  20 pieces: der Bäcker backte das Brot

Ready for a network
  <start>the doctor finished.<end><pad>
  both have the length 11; real are 10 and 11
```

[Back to the project](../README.md)
