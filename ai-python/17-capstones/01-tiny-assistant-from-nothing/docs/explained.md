# A Tiny Assistant from Nothing: the story

**In the beginning, it says a a a a a. A few minutes later, it answers questions that nobody has ever asked it before.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A village and a library

![a whole world, but without a single question](images/a-village-and-a-library.svg)

*a whole world, but without a single question*

Let us build an assistant, entirely from nothing. For that, it needs a world. Ours is a village with forty people. Each of them has a job, a pet and a house with a colour. That makes a hundred and twenty facts. About these people, we write a small library, a hundred and fifty thousand letters long. Kira lives in the white house. Kira works as a teacher. The parrot belongs to Anna. The same facts come up again and again, each time in other words. There is not a single question in there. Remember that, because it will be important later.

```text
40 people, 120 facts, 150,731 letters to read
Kira lives in the white house. Kira works as a teacher. The parrot belongs to Anna. The house of Anna is yellow.
```

## Pieces

![from letters to whole words](images/pieces.svg)

*from letters to whole words*

The network does not know any letters, only numbers. So we cut the texts into pieces. At the beginning, every letter is a piece of its own. Then we look at which two stand next to each other most often, and join them. The first ones are a space and an H, and then H and E. After a while, whole words come into being, all by themselves. The word house is a single piece now, and so is the name Greta. In the end, there are about three hundred. That is like with small children. First they know the letters, and at some point, they recognise a whole word at a glance.

```text
308 pieces, the first ones that were joined: ' h', 'he', ' t', ' a'
T | he |  house |  of |  Greta |  is |  green | .
```

## Reading

![from babbling to proper sentences](images/reading.svg)

*from babbling to proper sentences*

Now it goes to its first school. There, it has to do only one thing: read, and always guess the next piece. Its network has a quarter of a million weights, and at first, they are all random. If you begin a sentence for it, Greta has a, then it goes on: a a a a a. It is babbling. Then it reads the library, seven hundred times twenty-four small passages. And afterwards? Greta has a dog. The house of Dora is blue. These are proper sentences! Nobody has explained to it what a house is, or a name. It has only guessed, again and again.

```text
258,048 weights
before: Greta has a a a a a a a a a a a a a a a a a a a a a 
after:  Greta has a dog. The house of Dora is blue. The hous
the error falls from 17.1 to 0.8
```

## A question

![it knows a great deal, but it cannot answer](images/a-question.svg)

*it knows a great deal, but it cannot answer*

So let us ask it something. Which animal does Anna have? And what does it say? The house of Gina is blue. That has nothing to do with it! Is it stupid? No. It has never seen a question in its life. It thinks that this is a strange sentence from the library, and simply goes on writing, as it has always done. It is like a scholar who has spent all his life among books. He knows a great deal. But if you speak to him, he mumbles the next line. The knowledge is in there. We only have to teach him how to have a conversation.

```text
Which animal does Anna have? . The house of Gina is blue. In the village, Gina is the tea
```

## Good manners

![the knowledge from reading, and the manners from the lessons](images/good-manners.svg)

*the knowledge from reading, and the manners from the lessons*

That is what the second school is for. We show it questions with good answers. Which animal does Anna have? Anna has a parrot. And it only gets marks for the answers. With some people, however, we did a test. For the last eight, we never asked about their jobs and pets in the lessons. Now we do ask. How many can it answer? All of them! It got the knowledge from reading, and the good manners from the lessons, and it has put the two together. That did not work at first, because it kept mixing people up. Whole pages about the same person were what helped.

```text
Which animal does Anna have? Anna has a parrot.
jobs and pets that came up in the lessons: 100% right
jobs and pets that nobody had ever asked about: 100% right
```

## A conversation

![it answers, and it can also say no](images/a-conversation.svg)

*it answers, and it can also say no*

And now, our first real conversation. What does Inga do? Inga is a baker. Which animal does Jan have? Jan has a horse. Both are right, and nobody had ever asked about them. And what about Kai? Kai does not live in the village. Here, many large assistants would make something up. Ours says: I do not know anybody of that name. It was taught to do that, with questions about a dozen strangers. Kai was not among them. So it has not learned these names by heart, but it has understood that there are people whom it does not know.

```text
you: What does Inga do?
me:  Inga is a baker.
you: Which animal does Jan have?
me:  Jan has a horse.
you: What pet does Kai have?
me:  I do not know anybody of that name.
you: What is the job of Anna?
me:  Anna is a sailor.
```

## What to remember

![first read, and then learn to answer](images/what-to-remember.svg)

*first read, and then learn to answer*

To sum up. An assistant is made in a few steps. Cut the texts into pieces. Let a network guess the next one, until it knows the language and the world. Then teach it with questions and good answers how to have a conversation, and also how to say that it does not know something. The knowledge comes from reading, and the lessons only open the door. The large assistants are made in just the same way. But they do not know anything about your own company. How do you build a helper that answers with your own papers, and proves what it says?

```text
Which animal does Anna have? Anna has a parrot.
jobs and pets that came up in the lessons: 100% right
jobs and pets that nobody had ever asked about: 100% right
```

## Everything the demo prints

```text
A village and a library
  40 people, 120 facts, 150,731 letters to read
  Kira lives in the white house. Kira works as a teacher. The parrot belongs to Anna. The house of Anna is yellow.

Pieces
  308 pieces, the first ones that were joined: ' h', 'he', ' t', ' a'
  T | he |  house |  of |  Greta |  is |  green | .

Reading
  258,048 weights
  before: Greta has a a a a a a a a a a a a a a a a a a a a a 
  after:  Greta has a dog. The house of Dora is blue. The hous
  the error falls from 17.1 to 0.8

A question
  Which animal does Anna have? . The house of Gina is blue. In the village, Gina is the tea

Good manners
  Which animal does Anna have? Anna has a parrot.
  jobs and pets that came up in the lessons: 100% right
  jobs and pets that nobody had ever asked about: 100% right

A conversation
  you: What does Inga do?
  me:  Inga is a baker.
  you: Which animal does Jan have?
  me:  Jan has a horse.
  you: What pet does Kai have?
  me:  I do not know anybody of that name.
  you: What is the job of Anna?
  me:  Anna is a sailor.
```

[Back to the project](../README.md)
