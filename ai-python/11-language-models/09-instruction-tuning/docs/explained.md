# Instruction Tuning: the story

**After reading, a model knows a lot. But if you ask it something, it just goes on chatting. It has to learn what a question is.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## It reads a lot

![it knows everything about everybody](images/it-reads-a-lot.svg)

*it knows everything about everybody*

First, our small model reads. It is about sixteen people, and there are only plain sentences. Pia lives in Paris. The baker is called Zoe. Leo works as a farmer. There is not a single question among them. It learns as all language models do, by guessing the next word again and again. After that, we test what it knows. We begin sentences about all the people, and let it finish them. Forty-eight out of forty-eight are right. So it knows everything that there is to know about these people. Shall we ask it something, then?

```text
pia lives in paris . the baker is called zoe . in paris you can meet pia . leo works as a farmer . ida lives in paris . the pilot is called ben .
afterwards it finishes 48 of 48 sentences about them correctly
```

## It does not answer

![the knowledge is there, the manners are not](images/it-does-not-answer.svg)

*the knowledge is there, the manners are not*

We ask: which pet has Mia? And what does it say? Pia. The snake of Lea is hungry. Excuse me? It simply goes on chatting, as if nothing had happened! Not a single one of our questions gets a right answer. Is it stupid, then? No, it knows the pet very well. But it has never learned what a question is. It only knows one game: how could this text go on? Think of somebody who has read a thousand books, but has never talked to anybody. The knowledge is there. What is missing are the manners.

```text
question : which pet has mia ? answer : pia . the snake of lea is hungry
right answers: 0%
```

## A few lessons

![only the answer is graded](images/a-few-lessons.svg)

*only the answer is graded*

So it gets lessons. We show it thirty examples, about ten of the people. Question: where does Mia live? Answer: Lima. And then a sign that says, finished. That is important, or it would never stop talking. We only grade the answer, and not the question, because it does not have to learn how to ask. In between, it goes on reading a little, so that it does not forget anything. The lessons take only a few seconds. Then we ask again: which pet has Mia? And it says, snake. One word, right, and then it is quiet.

```text
30 examples about 10 people, such as: question : where does mia live ? answer : lima
question : which pet has mia ? answer : snake
```

## People it was never asked about

![it has understood what a question is](images/people-it-was-never-asked-about.svg)

*it has understood what a question is*

Now comes the most beautiful moment. In the lessons, there were only ten people. About the other six, nobody has ever asked it anything. It has only read about them. We ask: where does Uma live? Rome, it says, and that is right. All the questions about the other six are right as well! So it has not simply learned thirty answers by heart. It has understood what a question is. And now it can use everything that it has ever read. A short lesson has opened the door to the whole library.

```text
in the lessons: 100% right, never in the lessons: 100% right
question : where does uma live ? answer : rome   (really: rome)
```

## Lessons without reading

![manners alone are not enough](images/lessons-without-reading.svg)

*manners alone are not enough*

Would the lessons be enough on their own, then? We take a new model that has hardly read anything, and give it the same thirty examples. The answers from the lessons are all right, one hundred percent. It has learned them by heart. But for the other people, only eleven percent are right, and that is no more than guessing. It knows the manners, but it has nothing to say. That is an important difference. Knowledge comes from reading, and the lessons only teach how to use it. If you want to bring in new facts through the lessons, the model learns to bluff.

```text
in the lessons: 100% right, never in the lessons: 11% right
```

## How many lessons?

![a few, but good and varied](images/how-many-lessons.svg)

*a few, but good and varied*

How many examples does it take? With three, about one single person, only seventeen percent of the others are right. It believes that everything is about this one person. With nine examples, it is a third. With thirty, all of them. So variety matters. If all the examples are similar, the model learns the wrong lesson. For large models, a thousand carefully written examples have been enough to turn a chatterbox into a good assistant. That is almost nothing, compared with the billions of pages it had read before. A few good ones are worth more than many sloppy ones.

```text
 3 examples: 17% right about the others
 9 examples: 33% right about the others
30 examples: 100% right about the others
```

## What to remember

![first the knowledge, then the manners](images/what-to-remember.svg)

*first the knowledge, then the manners*

To sum up. By reading, a model gets to know the world, but it can only go on with texts. With a few examples of questions and good answers, it learns to answer, and it knows when to stop. That also works for questions that were never in the lessons. But the lessons do not bring any knowledge. They only open the door. Here, all the weights were changed for it. With a large model, that needs a gigantic computer. Luckily, there is a trick by which you leave the model alone, and only add something small.

```text
in the lessons: 100% right, never in the lessons: 100% right
question : where does uma live ? answer : rome   (really: rome)
```

## Everything the demo prints

```text
It reads about people
  pia lives in paris . the baker is called zoe . in paris you can meet pia . leo works as a farmer . ida lives in paris . the pilot is called ben .
  afterwards it finishes 48 of 48 sentences about them correctly

It does not answer
  question : which pet has mia ? answer : pia . the snake of lea is hungry
  right answers: 0%

Teach it what a question is
  30 examples about 10 people, such as: question : where does mia live ? answer : lima
  question : which pet has mia ? answer : snake

People it was never asked about
  in the lessons: 100% right, never in the lessons: 100% right
  question : where does uma live ? answer : rome   (really: rome)

Lessons without reading before
  in the lessons: 100% right, never in the lessons: 11% right

How many lessons
   3 examples: 17% right about the others
   9 examples: 33% right about the others
  30 examples: 100% right about the others
```

[Back to the project](../README.md)
