# Recurrent Network with PyTorch: the story

**It reads names letter by letter, and knows whether it is a flower or a stone. Then it invents its own.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Flower or stone?

![you can hear the difference](images/flower-or-stone.svg)

*you can hear the difference*

Malachine, dahleine, basachon, violeia. Which of them is a flower, and which is a stone? None of these names exists, we have invented all of them. And yet you have a feeling about it. The endings are the same for both, so they do not help. You notice it from the beginning and the middle, from the sound. A network can learn this feeling, too. This time, it does not read words, but letters, one after another, and at the end it says what it thinks it is.

```text
dahipa (flower), malachine (stone), dahleine (flower), serachia (stone), violeia (flower), basachon (stone)
```

## Long and short names

![fill them up, but do not read the filling](images/long-and-short-names.svg)

*fill them up, but do not read the filling*

There is a small practical problem. We want to read thirty-two names at once, but some have five letters, and others ten. They do not fit into one table. So the short ones are filled up with dots. But then the network would read five dots at the end, and might have forgotten the name by then. So we also tell it how long each name really is. It stops reading right there. That saves a quarter of the work here, too. It sounds unimportant, but countless programs have failed because of these dots.

```text
a handful of 32 names has 5 to 10 letters; filled up 320 places, really read 241
```

## Letter by letter

![at some point, it clicks](images/letter-by-letter.svg)

*at some point, it clicks*

After learning, it is right for ninety-nine percent of unknown names. We listen in while it reads: basalite. After the b, it says eleven percent stone. The letter b could also begin a begonia. After b a, twenty-nine. Then comes the s, and now it is at one hundred percent. It is quite sure, and stays so to the end. You would feel the same. At some point it clicks, and you know it. But it is not always sure. With rosenia, it wavers, and wrongly guesses a stone, with only sixty percent.

```text
b 11%, ba 29%, bas 100%, basa 100%, basal 100%, basali 100%, basalit 100%, basalite 100% (stone)
```

## Now it invents names

![it reads its own letters and goes on](images/now-it-invents-names.svg)

*it reads its own letters and goes on*

Now we turn it round. A network should always guess the next letter. After g comes r, then a, then perhaps n. It learns that from the names of stones. After that, we let it write alone. It guesses a letter, reads its own letter, guesses the next one, and goes on until it says: finished. Before learning, only a jumble comes out. Afterwards, it says: graalia, turpentel, malrtzial, baspentia. They sound like real stones! And three in ten were not in its list. It has really invented them.

```text
before: , rzoedg, lma, fgbhqjxuorszjmq
surprise 3.09 -> 0.63
after:  graalia, turrtzel, graniia, turpentel, malrtzial, grartzine, baspentia
30% of 200 invented names were not in the list
```

## That is how machines write

![the loop behind every writing machine](images/that-is-how-machines-write.svg)

*the loop behind every writing machine*

Remember this moment, for it is an important one. A network that can only guess the next sign can write. You just let it read what it has written itself. All the great language models work in this way. They are larger, and they do not write letters, but pieces of words. They have read a good part of the internet, not a hundred and fifty invented stones. But the loop is the same: guess, write down, read, guess again. Until the sign comes that says: I am finished.

```text
before: , rzoedg, lma, fgbhqjxuorszjmq
surprise 3.09 -> 0.63
after:  graalia, turrtzel, graniia, turpentel, malrtzial, grartzine, baspentia
30% of 200 invented names were not in the list
```

## What to remember

![the same network can read and write](images/what-to-remember.svg)

*the same network can read and write*

To sum up. A network with a memory can read letters as well as words. If the names have different lengths, fill them up, but tell the network where each of them ends. It can sort, and it can write, if it guesses the next sign again and again, and reads its own guesses. With more courage, it invents more, but also more nonsense. What it still lacks is a long memory. Each letter has to wait for the one before, and what lies far back fades.

```text
b 11%, ba 29%, bas 100%, basa 100%, basal 100%, basali 100%, basalit 100%, basalite 100% (stone)
```

## Everything the demo prints

```text
Flowers and stones
  dahipa (flower), malachine (stone), dahleine (flower), serachia (stone), violeia (flower), basachon (stone)

Different lengths
  a handful of 32 names has 5 to 10 letters; filled up 320 places, really read 241

It learns to sort
  before: 53% of 328 unknown names right
  after:  99% right
  rosenia: stone, 60%
  graniton: stone, 100%
  violite: flower, 99%

Letter by letter
  b 11%, ba 29%, bas 100%, basa 100%, basal 100%, basali 100%, basalit 100%, basalite 100% (stone)

It invents names
  before: , rzoedg, lma, fgbhqjxuorszjmq
  surprise 3.09 -> 0.63
  after:  graalia, turrtzel, graniia, turpentel, malrtzial, grartzine, baspentia
  30% of 200 invented names were not in the list
```

[Back to the project](../README.md)
