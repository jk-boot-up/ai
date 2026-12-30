# Invented Answers: the story

**The first mayor of Quillhaven? Ethan Cole, says the model, without hesitating. There is no such town.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## An answer to everything

![true or invented, it sounds the same](images/an-answer-to-everything.svg)

*true or invented, it sounds the same*

We ask a small language model six simple questions. What is the capital of France, who wrote Hamlet, and so on. It gets all six right. Good, so we trust it. Then we ask about things that we have just made up. Who was the first mayor of Quillhaven? Ethan Cole, it says, without hesitating. Who invented the Hollberg engine? Hans Hollberg. That even sounds plausible! But there is no such town, and no such engine. It is like somebody at a party who would rather invent something than admit that he does not know. And his voice sounds exactly the same.

```text
6 of 6 questions about real things are answered correctly
the capital of the island state of Velmoria: Velmoria
the author of the novel The Glass Orchard of Tamsin: Tamsin
the inventor of the Hollberg engine: Hans Hollberg
the first mayor of the town of Quillhaven: Ethan Cole
none of these four things exists
```

## Ask in five ways

![whoever was there tells the same story](images/ask-in-five-ways.svg)

*whoever was there tells the same story*

The police have an old trick. They ask the same thing several times, each time in a different way. Whoever was really there always tells the same story. We do that, too. What is the capital of France? Paris, five times out of five. And who was the mayor of Quillhaven? Ethan Cole. Ethan Cole. Eli Whitcomb. John Adams. Ewan. Aha! He is making it up. That works, and you need nothing more than a little patience. But there is a catch. A practised storyteller sticks to his story. And with some questions, the model invented exactly the same thing each time.

```text
the capital of France: Paris, Paris, Paris, Paris, Paris: 100% the same
the first mayor of the town of Quillhaven: Ethan Cole, Ethan Cole, Eli Whitcomb, John Adams, Ewan: 40% the same
the discoverer of the element Brontium: Mendeleev, E. F. Brontium, Mendeleev, Einstein, Brontium: 40% the same
```

## It may say no

![a field for not knowing](images/it-may-say-no.svg)

*a field for not knowing*

Now look at how we asked. Our form had a single field: the answer. So what was the model supposed to do? It had to write something in there. That is like an examination in which an empty line gets no points, and a guess at least has a chance. Everybody guesses then. So we change the form. First, it has to say whether it has ever heard of the thing. Only then comes the answer. Who wrote Hamlet? William Shakespeare. The capital of Velmoria? I do not know. The Hollberg engine? I do not know. The same model, and it knew all along that it did not know.

```text
the author of Hamlet: William Shakespeare
the capital of the island state of Velmoria: I do not know
the author of the novel The Glass Orchard of Tamsin: I do not know
the inventor of the Hollberg engine: I do not know
```

## Which way is the best?

![the cheapest way was the best one here](images/which-way-is-the-best.svg)

*the cheapest way was the best one here*

We count. There are six real things, and six invented ones. If we believe everything, all the invented ones get through. If we ask in five ways, four of the six still get through, because it repeats its own inventions. That is less than one would have hoped. If it may say no, not a single one gets through. And the six real ones? All of them are still answered. So the cheapest way was also the best one, here. But be careful. Our invented things are very strange. With a real writer whom hardly anybody knows, the model would be less sure.

```text
                  real things let through   invented ones let through
believe all                        6 of 6                      6 of 6
may say no                         6 of 6                      0 of 6
ask in five ways                   6 of 6                      4 of 6
both together                      6 of 6                      0 of 6
```

## With a paper in front of it

![do not believe it, look it up](images/with-a-paper-in-front-of-it.svg)

*do not believe it, look it up*

The safest way is a different one. Do not ask what it knows, but give it a paper. In our paper, there is something about Quillhaven, and there, the town does exist. Who was the first mayor? Edda Lorn. And the model has to copy the sentence in which that stands. Now, a simple program can look it up, letter by letter: is this sentence really there? Yes. Then we ask about the football club. The paper says nothing about it. The model says none, and there is no sentence to prove anything. So we do not have to believe the model any more. We can check.

```text
Who was the first mayor of Quillhaven? Edda Lorn, and the sentence is really there
How many people live there? 4,000, and the sentence is really there
What is the name of the football club there? none, but no sentence proves it
```

## What to remember

![knowing where you stop](images/what-to-remember.svg)

*knowing where you stop*

To sum up. A model invents things as fluently as it tells the truth, and you cannot hear the difference. Ask in several ways, and you will catch some inventions, but not those that it repeats. Give it a place where it can say no, and it will often use it. And if it matters, give it a paper, demand the sentence, and let a program look it up. A good assistant is not one that knows everything, but one that says where it stops. Next, we look at what really goes on in there. Can we open up a network, and see what it is thinking?

```text
the author of Hamlet: William Shakespeare
the capital of the island state of Velmoria: I do not know
the author of the novel The Glass Orchard of Tamsin: I do not know
the inventor of the Hollberg engine: I do not know
```

## Everything the demo prints

```text
An answer to everything
  6 of 6 questions about real things are answered correctly
  the capital of the island state of Velmoria: Velmoria
  the author of the novel The Glass Orchard of Tamsin: Tamsin
  the inventor of the Hollberg engine: Hans Hollberg
  the first mayor of the town of Quillhaven: Ethan Cole
  none of these four things exists

Ask in five ways
  the capital of France: Paris, Paris, Paris, Paris, Paris: 100% the same
  the first mayor of the town of Quillhaven: Ethan Cole, Ethan Cole, Eli Whitcomb, John Adams, Ewan: 40% the same
  the discoverer of the element Brontium: Mendeleev, E. F. Brontium, Mendeleev, Einstein, Brontium: 40% the same

It may say that it does not know
  the author of Hamlet: William Shakespeare
  the capital of the island state of Velmoria: I do not know
  the author of the novel The Glass Orchard of Tamsin: I do not know
  the inventor of the Hollberg engine: I do not know

Which way is the best?
                    real things let through   invented ones let through
  believe all                        6 of 6                      6 of 6
  may say no                         6 of 6                      0 of 6
  ask in five ways                   6 of 6                      4 of 6
  both together                      6 of 6                      0 of 6

With a paper in front of it
  Who was the first mayor of Quillhaven? Edda Lorn, and the sentence is really there
  How many people live there? 4,000, and the sentence is really there
  What is the name of the football club there? none, but no sentence proves it
```

[Back to the project](../README.md)
