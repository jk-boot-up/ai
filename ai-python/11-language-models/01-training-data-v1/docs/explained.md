# Training Data: the story

**A language model becomes what it reads. So before it reads anything, somebody has to tidy up the pile.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## You are what you read

![rubbish in, rubbish out](images/you-are-what-you-read.svg)

*rubbish in, rubbish out*

A child who only ever hears advertising will talk like an advert. It is the same with language models. They become what they read. And what do they read? Billions of web pages. But have you ever looked at the internet as a whole? It is full of adverts, empty pages, copies of copies, and private telephone numbers. So before a model may read, somebody has to tidy up. It is not a glamorous job. But many experts say that it is the most important one of all. We do it with ten small pages.

```text
10 pages, 2,186 letters; one of them begins with
<html><nav>Home | Shop | Login</nav><h1>Bread at home</h1><p>Mix flour ...
```

## First, peel out the text

![like a nut from its shell](images/first-peel-out-the-text.svg)

*like a nut from its shell*

A web page does not consist only of text. There are menus, buttons, small programs, and the eternal question about cookies. Nobody wants to have a model that says, home, shop, login, in the middle of a sentence. So we first peel out the real text, like a nut from its shell. We throw away programs, menus and footers, and everything in angle brackets. What is left is: bread at home, mix flour, water, salt and yeast in a bowl. That is something you can read. And more than half of the page was only shell.

```text
Bread at home Mix flour, water, salt and yeast in a bowl. Let th ...
```

## What do we throw away?

![simple rules, but blunt ones](images/what-do-we-throw-away.svg)

*simple rules, but blunt ones*

Now simple rules are at work. Too few words: away. A page on which almost everything is in capital letters is shouting, and usually wants to sell something. Away. Then a clever trick. We pack each text, as you pack a folder to send it. If it becomes tiny, it always said the same thing: cheap shoes, best shoes, cheap shoes. And if small common words are missing, it is a list, or another language. One warning, though. Such rules are blunt. They would perhaps throw away a poem as well. So always look into the waste bin.

```text
bread copy  almost the same as bread
shouting    it shouts
looping     always the same
short       too short, or hardly any words
list        too short, or hardly any words
german      another language, or no sentences
exam        it gives the exam away
```

## Copies of copies

![what is there a hundred times is learned by heart](images/copies-of-copies.svg)

*what is there a hundred times is learned by heart*

The recipe for bread is there twice. But not exactly: once it says forty minutes, and once about forty minutes. If you only look for equal texts, you do not find it. So we cut both into groups of four words, and count how many they have in common. For the two recipes, it is seventy-eight percent. For bread and bicycle, zero. Why is that so important? What is there a hundred times is learned by heart by the model. Then it repeats it word for word, in place of thinking for itself.

```text
the two pages about bread are not equal: True; they share 78% of their word groups
bread and bicycle share 0%
```

## What is nobody's business

![the advice stays, the address goes](images/what-is-nobody-s-business.svg)

*the advice stays, the address goes*

In a forum, somebody gives away tomato seeds, and leaves their address and telephone number. They wrote that for a few neighbours, and not for a machine that later talks to millions of people. So we black it out. In place of the address, there is now only the word mail in brackets, and in place of the number, the word phone. The good advice about the tomatoes stays. Our simple rules do not find everything, of course. In real life, people use several methods for it, and there are also laws that have to be respected.

```text
... aves. It helped! Write to me at [mail] or call [phone] if you want some seeds.
```

## The exam in the textbook

![a good mark that means nothing](images/the-exam-in-the-textbook.svg)

*a good mark that means nothing*

One page looks perfectly good, and still has to go. It contains a question from the exam with which we later want to test the model. Imagine that you find the exam in your textbook a week before. You would get a wonderful mark, but nobody would know what you can really do. This happens with language models all the time, because the questions of well-known tests are somewhere on the internet. So whoever praises a model for its marks has to answer one question first: was the exam in the textbook?

```text
bread copy  almost the same as bread
shouting    it shouts
looping     always the same
short       too short, or hardly any words
list        too short, or hardly any words
german      another language, or no sentences
exam        it gives the exam away
```

## What is left?

![little, but good](images/what-is-left.svg)

*little, but good*

To sum up. Of ten pages, three are left: the bread, the bicycle and the tomatoes. That is only a quarter of all the letters. It sounds like a waste, but it is normal. In real projects, too, most of it is thrown away. We have peeled out the text, thrown away rubbish, found twins, blacked out private things, and kept the exam secret. A model that reads little, but good things, is often better than one that has read everything. Only, with ten pages it was easy to compare everybody with everybody. What about billions?

```text
3 of 10 pages: bread, bicycle, forum; 516 letters, 24% of the pile
```

## Everything the demo prints

```text
A pile of web pages
  10 pages, 2,186 letters; one of them begins with
  <html><nav>Home | Shop | Login</nav><h1>Bread at home</h1><p>Mix flour ...

Take the text out
  Bread at home Mix flour, water, salt and yeast in a bowl. Let th ...

What is thrown away
  bread copy  almost the same as bread
  shouting    it shouts
  looping     always the same
  short       too short, or hardly any words
  list        too short, or hardly any words
  german      another language, or no sentences
  exam        it gives the exam away

Twice the same
  the two pages about bread are not equal: True; they share 78% of their word groups
  bread and bicycle share 0%

Black out private things
  ... aves. It helped! Write to me at [mail] or call [phone] if you want some seeds.

What is left
  3 of 10 pages: bread, bicycle, forum; 516 letters, 24% of the pile
```

[Back to the project](../README.md)
