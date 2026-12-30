# Text to Numbers with scikit-learn: the story

**Hundreds of articles, and terrible typing mistakes. Pieces of words help where whole words fail.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A table full of nothing

![store only what is there](images/a-table-full-of-nothing.svg)

*store only what is there*

The newspaper has grown. Six hundred articles lie in the archive, and together they use one hundred and nineteen different words. That makes a large table: one row for each article, and one column for each word. But each article only uses a few of them. So ninety-one percent of the table is empty! With real newspapers, it is more like ninety-nine point nine. The library is clever: it only writes down what is not zero, and where it is. Otherwise, the memory would soon be full of nothing.

```text
600 articles, 119 different words; 91% of the table is empty
```

## Which words decide?

![look at the words that decide](images/which-words-decide.svg)

*look at the words that decide*

Then a simple model learns which words belong to which page. All the new articles land in the right place. That sounds fantastic, but be careful: our articles are put together from simple pieces. Real ones are more difficult. The nice thing is that we can look inside. For money, the strongest words are company, investor and shop. For sport, team and goalkeeper, and for the weather, valley, hikers and rain. That makes sense. If a strange word had been there, for example Tuesday, we would have become suspicious.

```text
100.0% of the new articles on the right page
money    company, investor, shop, market
sport    team, goalkeeper, final, coach
weather  valley, hikers, rain, heavy
```

## Terrible typing mistakes

![one swapped letter, and the word is unknown](images/terrible-typing-mistakes.svg)

*one swapped letter, and the word is unknown*

Now a tired reporter writes. In every longer word, two letters are swapped. Satdium, mroe, hikres. You can still read it without trouble. But for the computer, satdium is a completely unknown word, and it is ignored. It falls from one hundred to seventy-seven percent. What do you do differently? You do not only look at the whole word, but also at its parts. A few letters are in the wrong place, but the rest of the word is still there.

```text
the coahc loweerd interets ratse in the satdium mroe on htis toomrrow
whole words      clean 100.0%, with mistakes 77.0%; 119 columns
pieces of words  clean 100.0%, with mistakes 97.0%; 1,248 columns
```

## Pieces of words

![most pieces survive a mistake](images/pieces-of-words.svg)

*most pieces survive a mistake*

So we cut the words into small pieces of three to five letters. Goalkeeper becomes goa, oal, alk, lke, and so on. If two letters are swapped somewhere, only the pieces around that place are wrong. All the others still fit. With these pieces, it is right in ninety-seven percent of the cases, in spite of all the mistakes. The price is a table that is ten times as wide. By the way, the large language models of today also read pieces of words, for a very similar reason.

```text
the coahc loweerd interets ratse in the satdium mroe on htis toomrrow
whole words      clean 100.0%, with mistakes 77.0%; 119 columns
pieces of words  clean 100.0%, with mistakes 97.0%; 1,248 columns
```

## Words in pairs

![pairs keep a little of the order](images/words-in-pairs.svg)

*pairs keep a little of the order*

What about the order, which gets lost? A small piece of it can be saved. We do not only count single words, but also pairs. The bank lost, the fans won: here we find the pairs bank lost, and fans won. The other way round, there are bank won and fans lost. Now the computer can tell the two apart. But it has its price. With ten thousand words, there are up to a hundred million pairs, and most of them never occur. So this only works for neighbours, and not for a whole sentence.

```text
bank lost, fans won, lost the, the bank, the fans
bank won, fans lost, lost the, the bank, the fans
```

## Topics without a teacher

![words that occur together form a topic](images/topics-without-a-teacher.svg)

*words that occur together form a topic*

Finally, something astonishing. We do not tell the computer which pages there are at all. It should describe each article with only three numbers in place of one hundred and nineteen, and lose as little as possible. To do that, it has to notice which words occur together: bank and shares, or storm and coast. After that, articles from the same page have a likeness of zero point seven nine, and from different pages, zero point four one. So it has discovered the topics by itself, without ever hearing the word sport.

```text
119 columns become 3; alike within a page 0.79, between pages 0.41
```

## What to remember

![choose the pieces that fit your texts](images/what-to-remember.svg)

*choose the pieces that fit your texts*

To sum up. In a table of texts, almost everything is empty, so only the rest is stored. Look at which words decide, and you will notice mistakes early. If people make typing mistakes, cut the words into pieces. Pairs of words bring back a little of the order. And if you press the table into a few numbers, topics appear by themselves. Simple tools, but in many offices, they are still doing their work every day, reliably and very fast.

```text
the coahc loweerd interets ratse in the satdium mroe on htis toomrrow
whole words      clean 100.0%, with mistakes 77.0%; 119 columns
pieces of words  clean 100.0%, with mistakes 97.0%; 1,248 columns
```

## Everything the demo prints

```text
A table full of nothing
  600 articles, 119 different words; 91% of the table is empty

Which page
  100.0% of the new articles on the right page
  money    company, investor, shop, market
  sport    team, goalkeeper, final, coach
  weather  valley, hikers, rain, heavy

Typing mistakes
  the coahc loweerd interets ratse in the satdium mroe on htis toomrrow
  whole words      clean 100.0%, with mistakes 77.0%; 119 columns
  pieces of words  clean 100.0%, with mistakes 97.0%; 1,248 columns

A little of the order
  bank lost, fans won, lost the, the bank, the fans
  bank won, fans lost, lost the, the bank, the fans

Topics without a teacher
  119 columns become 3; alike within a page 0.79, between pages 0.41
```

[Back to the project](../README.md)
