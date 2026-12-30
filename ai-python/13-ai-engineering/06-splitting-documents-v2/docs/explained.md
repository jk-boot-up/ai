# Splitting Documents: the story

**Real documents have chapters, sections and tables. Finished scissors know that, if you tell them what to look for.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A manual with a table

![the answer is in a table](images/a-manual-with-a-table.svg)

*the answer is in a table*

The red lamp on the coffee machine is on all the time. What should you do? The answer is in the manual, but not in a sentence. It is in a table. On the left stands the lamp, in the middle what it means, and on the right what to do. Real documents are like that. They have chapters, sections, tables, sometimes even pieces of programs. Now you could write your own scissors for each of them. But there are finished ones in a library, for all sorts of documents. We just have to choose the right ones. And that is not as harmless as it sounds.

```text
22 lines, two levels of headings, and one table
the question: The red lamp is on all the time, what should I do?
```

## Gentle scissors

![gentle, but something is still missing](images/gentle-scissors.svg)

*gentle, but something is still missing*

The most popular scissors are gentle ones. They first look for an empty line, and cut there. If there is none, they take the end of a line, then the end of a sentence, and only if nothing else is left, the gap between two words. That sounds sensible, and it is certainly better than cutting with closed eyes. With closed eyes, two of our ten questions get a complete answer. With the gentle ones, it is four. That is twice as many, but still less than half. Something important is still being cut off, and it is not a word, and not a sentence.

```text
10 pieces, the first one: # Making coffee ## Small and large cups
complete answers: closed eyes 2, gentle 4 of 10
```

## A torn table

![one line, torn out of a timetable](images/a-torn-table.svg)

*one line, torn out of a timetable*

What happens to the question about the red lamp? The search brings us a piece about limescale. There is a lamp in it, too, but it is orange. The right row of the table was in another piece, all by itself: red, all the time, too hot, wait for twenty minutes. The search did not recognise it. Without its first line and without its heading, this row is only a few loose words. It no longer says that it is about lamps, or about trouble. Imagine that somebody tears one line out of a train timetable, and hands it to you. You would not know what to do with it, either.

```text
the piece it finds: The orange lamp lights up when there is too much limescale. Mix one bag of powder with a litre of water, and pour it into the tank.
```

## The headings go along

![every piece knows where it comes from](images/the-headings-go-along.svg)

*every piece knows where it comes from*

Now we take scissors that know headings. They cut only where a new section begins, and remember the whole path: the chapter is called Trouble, and the section is called Lamps. We write this path in front of the piece. The table stays whole. And with the same question, the search finds it at once. Trouble, lamps, red, too hot, wait for twenty minutes. All ten questions now get a complete answer, with only seven pieces. We have not taken a better model. We have only made sure that every piece knows where it comes from.

```text
the piece it finds: Trouble, Lamps: | lamp | what it means | what to do | |---|---|---| | red, blinking | the tank is empty | fill in water | | red, all the time | the machine is too hot | wait for 20 minutes | | yellow | the drawer is full | empty the drawer |
complete answers: 10 of 10, with 7 pieces
```

## A program is not a novel

![two pieces, and each makes sense by itself](images/a-program-is-not-a-novel.svg)

*two pieces, and each makes sense by itself*

Sometimes, the documents are programs. If you cut them like a novel, it goes wrong. With closed eyes, the scissors go right through the first line of a function. One half has the name, and the other half has the rest. Scissors for programs know the language. They know how a function begins, and they try to keep it in one piece. Here, we get exactly two pieces: a function that works out a price, and a till that adds it all up. Each of them makes sense by itself. There are such scissors for many languages, and for web pages as well.

```text
closed eyes: def price(cups, size): ... def __init__(sel | f): ... return self.total
for programs: def price(cups, size): ... return cups * each | class Till: ... return self.total
```

## What to remember

![cut where the document is divided](images/what-to-remember.svg)

*cut where the document is divided*

To sum up. Finished scissors save you work, but not the thinking. Gentle ones look for good places to cut, and that is better than nothing. If a document has headings, use them, and write the whole path in front of each piece. Leave tables whole. For programs, take scissors that know the language. And do not believe anybody who tells you the best size. Ask ten questions about your own documents, and count the complete answers. Now that we can find good pieces, the next step is to let somebody read them, and answer in a friendly way.

```text
the piece it finds: Trouble, Lamps: | lamp | what it means | what to do | |---|---|---| | red, blinking | the tank is empty | fill in water | | red, all the time | the machine is too hot | wait for 20 minutes | | yellow | the drawer is full | empty the drawer |
complete answers: 10 of 10, with 7 pieces
```

## Everything the demo prints

```text
A manual with a table
  22 lines, two levels of headings, and one table
  the question: The red lamp is on all the time, what should I do?

Cut gently
  10 pieces, the first one: # Making coffee ## Small and large cups
  complete answers: closed eyes 2, gentle 4 of 10

A torn table
  the piece it finds: The orange lamp lights up when there is too much limescale. Mix one bag of powder with a litre of water, and pour it into the tank.

Headings go along
  the piece it finds: Trouble, Lamps: | lamp | what it means | what to do | |---|---|---| | red, blinking | the tank is empty | fill in water | | red, all the time | the machine is too hot | wait for 20 minutes | | yellow | the drawer is full | empty the drawer |
  complete answers: 10 of 10, with 7 pieces

A program is not a novel
  closed eyes: def price(cups, size): ... def __init__(sel | f): ... return self.total
  for programs: def price(cups, size): ... return cups * each | class Till: ... return self.total
```

[Back to the project](../README.md)
