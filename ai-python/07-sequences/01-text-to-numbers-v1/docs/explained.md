# Text to Numbers: the story

**Which page does this article belong on? Count the words, make the rare ones louder, and compare.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A desk full of articles

![first, a text must become numbers](images/a-desk-full-of-articles.svg)

*first, a text must become numbers*

An editor sits at her desk. Before her lie eighteen old articles about sport, weather and money. Now new ones come in all the time, and each of them must go onto the right page. She only has to glance at them. A computer cannot do that, for it does not know words, only numbers. So how do you turn an article into numbers, in such a way that articles on the same subject get similar ones? That is the first question in every program that deals with language.

```text
18 old articles about sport, weather and money, with 112 different words
```

## Cut and count

![a bag of words has no order](images/cut-and-count.svg)

*a bag of words has no order*

The simplest idea: cut the text into words, and count them. A late goal decided the match in front of the home fans. That makes: the, two times. Goal once, match once, fans once. Everything else is zero. The order is thrown away, as if you had put all the words into a bag and shaken it. That is why it is called a bag of words. Two of them, decided and front, have never appeared before. The computer simply ignores them, because it knows nothing about them.

```text
A late goal decided the match in front of the home fans
the 2, a 1, fans 1, goal 1, home 1, in 1, late 1, match 1, of 1
never seen before: decided, front
```

## Loud and quiet words

![the rarer a word, the more it says](images/loud-and-quiet-words.svg)

*the rarer a word, the more it says*

But the most frequent word is: the. It is in almost every article, and says nothing at all about the subject. The word striker, however, appears in only one of them. If you read it, you know at once that this is about sport. So we make rare words louder, and frequent ones quieter. In how many articles is the word? The fewer, the louder. The gets one point one, and striker three point two five. Nobody had to write a list of unimportant words. It comes out by itself.

```text
the      in 16 of 18 articles, loudness 1.11
final    in  3 of 18 articles, loudness 2.56
goal     in  2 of 18 articles, loudness 2.85
striker  in  1 of 18 articles, loudness 3.25
```

## Do they point the same way?

![with loudness, the difference becomes clear](images/do-they-point-the-same-way.svg)

*with loudness, the difference becomes clear*

Now we can compare two articles. Imagine that each of them is an arrow. Every word is a direction, and the louder the word, the further the arrow goes that way. If two articles use the same loud words, their arrows point the same way, and we say one. If they have no word in common, it is zero. An article about a final and one about a storm are at zero point four five if you only count, just because both say the so often. With loudness, only zero point one one is left. That is much more honest.

```text
final and final: counted 0.60, weighed 0.29
final and storm: counted 0.45, weighed 0.11
```

## Onto the right page

![ask the most similar articles](images/onto-the-right-page.svg)

*ask the most similar articles*

Now a new article comes in: shares of the bank fell after interest rates rose. The computer looks for the three old ones that are most alike. The closest says: the bank raised interest rates, and shares fell on the market. The words are in another order, but there are nearly the same ones. So it belongs on the page about money. All six new articles land on the right page. And you can even ask why, because it shows you the article that was decisive. Not every clever machine can do that.

```text
only counted  6 of 6 new articles on the right page
weighed       6 of 6 new articles on the right page
"Shares of the bank fell after interest rates rose" -> money
most alike (0.65): The bank raised interest rates and shares fell on the market
```

## What gets lost

![the order is lost, and so is the meaning](images/what-gets-lost.svg)

*the order is lost, and so is the meaning*

But this way of doing it is a bit dumb. The bank lost, and the fans won. The fans lost, and the bank won. For the computer, that is exactly the same! The bag has shaken up the order. And it gets even stranger. How alike are warm sun and sunny heat? Zero! There is not a single word in common, and so it does not notice that both mean the same. To understand that, it would have to know what words mean. That is just where the journey goes in this chapter.

```text
"the bank lost and the fans won" and "the fans lost and the bank won": 1.00
"warm sun" and "sunny heat": 0.00
```

## What to remember

![simple, fast, and easy to explain](images/what-to-remember.svg)

*simple, fast, and easy to explain*

To sum up. Before a computer can read, texts must become numbers. The simplest way is to count the words. Rare words say more, so they get louder. Then you compare the directions of two texts, and one means that they are the same. Like that, you can sort articles, and search for similar ones, and you can explain every decision. What gets lost are the order and the meaning. We will bring both of them back, step by step.

```text
A late goal decided the match in front of the home fans
the 2, a 1, fans 1, goal 1, home 1, in 1, late 1, match 1, of 1
never seen before: decided, front
```

## Everything the demo prints

```text
The desk of the editor
  18 old articles about sport, weather and money, with 112 different words

Cut and count
  A late goal decided the match in front of the home fans
  the 2, a 1, fans 1, goal 1, home 1, in 1, late 1, match 1, of 1
  never seen before: decided, front

Loud and quiet words
  the      in 16 of 18 articles, loudness 1.11
  final    in  3 of 18 articles, loudness 2.56
  goal     in  2 of 18 articles, loudness 2.85
  striker  in  1 of 18 articles, loudness 3.25

How much are they alike
  final and final: counted 0.60, weighed 0.29
  final and storm: counted 0.45, weighed 0.11

Which page
  only counted  6 of 6 new articles on the right page
  weighed       6 of 6 new articles on the right page
  "Shares of the bank fell after interest rates rose" -> money
  most alike (0.65): The bank raised interest rates and shares fell on the market

What gets lost
  "the bank lost and the fans won" and "the fans lost and the bank won": 1.00
  "warm sun" and "sunny heat": 0.00
```

[Back to the project](../README.md)
