# Tokeniser: the story

**Letters are too small, and words are too many. So glue together what often stands side by side.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Letters or words?

![something between letters and words](images/letters-or-words.svg)

*something between letters and words*

A computer cannot read. It can only calculate. So we have to cut a text into pieces, and give each piece a number. But how large should they be? If we take single letters, there are only a few different ones. But then even a short text gets very long, and one letter alone means nothing. If we take whole words, the list becomes endless. And what do we do with a word that nobody has ever used before? We need something in between: pieces that are as large as possible, but can still build any word.

```text
408 letters, 91 words; 25 different letters, 39 different words
```

## Glue what is often together

![count, glue, and count again](images/glue-what-is-often-together.svg)

*count, glue, and count again*

The idea is as simple as a craft lesson. Cut the whole text into single letters. Then count: which two stand side by side most often? In our text about bakers, it is a space and a t, twenty-four times. Glue them together. From now on, that is one piece. Then count again. H and e come next, and a little later, the two pieces become the whole word the. Nobody explained to the machine what a word is. It only counts and glues, and words appear by themselves.

```text
_ + t -> _t   (24 times)
h + e -> he   (20 times)
k + e -> ke   (20 times)
_t + he -> _the   (19 times)
_ + b -> _b   (17 times)
a + ke -> ake   (16 times)
_b + ake -> _bake   (11 times)
_ + w -> _w   (10 times)
```

## The text gets shorter

![a longer list, a shorter text](images/the-text-gets-shorter.svg)

*a longer list, a shorter text*

With every rule, the list gets one piece longer, and the text gets shorter. Without any rule, our text has four hundred and eight pieces, one for each letter. With ten rules, it is two hundred and fifty-three. With sixty rules, only one hundred and seventeen are left. So you can choose. A longer list means shorter texts, and that saves a lot of work later on. But every piece on the list has to be learned by the network. Large language models usually have between thirty thousand and a few hundred thousand pieces.

```text
 0 rules:  25 pieces, the text has 408 of them
10 rules:  35 pieces, the text has 253 of them
30 rules:  55 pieces, the text has 171 of them
60 rules:  85 pieces, the text has 117 of them
```

## A word it has never seen

![common words stay whole](images/a-word-it-has-never-seen.svg)

*common words stay whole*

Now we cut new sentences. Baker, baked and bread are common in our text, so each of them is one single piece. Faster is rarer. It falls apart into f, a, s t and e r. And now the best part. The word tallest is not in the text at all! But the machine does not give up. It makes three pieces: tal, l, and est. It has even kept the ending together, because oldest, slowest and sweetest have it as well. Common words stay whole, and rare ones are built from parts.

```text
the baker baked bread    t he _baker _baked _bread
the walker was faster    t he _wal ke r _was _f a st er
the tallest baker        t he _tal l est _baker
```

## Numbers, and back again

![there and back, without losing anything](images/numbers-and-back-again.svg)

*there and back, without losing anything*

Every piece has a number on the list. So the oldest cake becomes five numbers, and only these go into the network. When the network answers, it also gives numbers. We look up the pieces, put them side by side, and we have text again. Nothing gets lost on the way, not even a space, because it is glued to the front of its word. Only one thing goes wrong here. The letter z never occurred in our text. So zebra begins with a question mark. In the next project, we will repair that.

```text
the oldest cake -> [21, 26, 62, 35, 51] -> the oldest cake
a letter it has never seen: ?ebra
```

## Why it cannot spell

![we see letters, it sees numbers](images/why-it-cannot-spell.svg)

*we see letters, it sees numbers*

You may have heard that clever language models sometimes fail at childish questions, such as how often a letter occurs in a word. Now you know why! We see letters. The machine sees numbers. For it, the sweeter bread is only a row of five numbers. The number for bread does not say which letters are inside. It is like asking somebody how many corners the word house has. They would have to know it by heart. So such a mistake does not mean that the model is stupid. It simply never got to see the letters.

```text
for the machine, "the sweeter bread" is 5 numbers: [21, 26, 69, 44, 50]
```

## What to remember

![count, glue, and again](images/what-to-remember.svg)

*count, glue, and again*

To sum up. Text becomes numbers in pieces. Letters are too small for that, and words are too many. So begin with letters, and always glue together the pair that occurs most often. Common words become one piece, and rare ones are built from several. So no word is ever completely unknown. Keep the rules in their order, and nothing gets lost on the way back. This little machine stands at the front door of every language model. Next, we let a library do it, which also knows emojis and Japanese.

```text
_ + t -> _t   (24 times)
h + e -> he   (20 times)
k + e -> ke   (20 times)
_t + he -> _the   (19 times)
_ + b -> _b   (17 times)
a + ke -> ake   (16 times)
_b + ake -> _bake   (11 times)
_ + w -> _w   (10 times)
```

## Everything the demo prints

```text
Letters or words
  408 letters, 91 words; 25 different letters, 39 different words

Glue what often stands side by side
  _ + t -> _t   (24 times)
  h + e -> he   (20 times)
  k + e -> ke   (20 times)
  _t + he -> _the   (19 times)
  _ + b -> _b   (17 times)
  a + ke -> ake   (16 times)
  _b + ake -> _bake   (11 times)
  _ + w -> _w   (10 times)

The text gets shorter
   0 rules:  25 pieces, the text has 408 of them
  10 rules:  35 pieces, the text has 253 of them
  30 rules:  55 pieces, the text has 171 of them
  60 rules:  85 pieces, the text has 117 of them

Cut a sentence
  the baker baked bread    t he _baker _baked _bread
  the walker was faster    t he _wal ke r _was _f a st er
  the tallest baker        t he _tal l est _baker

Numbers and back
  the oldest cake -> [21, 26, 62, 35, 51] -> the oldest cake
  a letter it has never seen: ?ebra

How many r are in it
  for the machine, "the sweeter bread" is 5 numbers: [21, 26, 69, 44, 50]
```

[Back to the project](../README.md)
