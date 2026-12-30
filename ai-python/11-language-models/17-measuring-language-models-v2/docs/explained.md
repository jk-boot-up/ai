# Measuring Language Models with PyTorch: the story

**Three real small models take the same exam. One of them chooses well and writes badly. How can that be?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Which sentence sounds wrong?

![the surprise gives the answer away](images/which-sentence-sounds-wrong.svg)

*the surprise gives the answer away*

One day Ben went to the town. In the town, he. Or, in the town, she? You notice at once which one is wrong. But how do you ask a model that only goes on with texts? It cannot raise its hand. There is a trick. We show it both sentences, and measure how much each of them surprises it. The one that surprises it less is its answer. The two differ in only one single word. So we know exactly what we are testing. We write four hundred such questions, about animals, about he and she, about things, and about memory.

```text
right: one day ben went to the town . in the town he
wrong: one day ben went to the town . in the town she
```

## Three models in the exam

![a single number hides a great deal](images/three-models-in-the-exam.svg)

*a single number hides a great deal*

Three models take part. The small one has five thousand weights, the middle one sixteen thousand, and the big one one hundred and seven thousand. All of them have read the same stories. Whoever guesses gets fifty percent, because there are always two choices. The small one gets seventy-one. The middle one, eighty-three. And the big one is always right, one hundred percent. The surprise at new stories falls in the same order. So far, that is what we expected. But a single number hides a great deal. What exactly can the small one do, and what can it not do?

```text
small     5,152 weights: 71.5% right, surprise 0.44
middle   16,448 weights: 83.0% right, surprise 0.36
big     107,200 weights: 100.0% right, surprise 0.19
```

## One mark for each ability

![like a school report](images/one-mark-for-each-ability.svg)

*like a school report*

We split the mark up. Which sound belongs to which animal? The small model can do that perfectly, one hundred percent. He or she? Ninety percent. But for who was in the story at the beginning, it has sixty, and for what you can do with which thing, only forty-two. That is worse than guessing! So it is not simply a little weaker everywhere. It has understood some things completely, and others not at all. Think of a school report. Nobody writes down just one mark for all the subjects. With models, it should be the same.

```text
           animals     memory  she or he     things
small         100%        60%        90%        42%
middle        100%        71%       100%        65%
big           100%       100%       100%       100%
```

## Choosing is easier than writing

![tasting is easier than cooking](images/choosing-is-easier-than-writing.svg)

*tasting is easier than cooking*

Now they have to write for themselves. The middle model chose correctly in eighty-three percent of the cases. How many of its own stories are without a mistake? Three percent! With the small one, not a single one. Only the big one manages ninety. How can that be? In the exam, it has to make one decision. In a story, there are thirty in a row, and if only one of them goes wrong, the whole story is spoiled. Recognising a good meal is also easier than cooking one. So a good mark in a choosing exam says little about whether a model can really do it.

```text
small   chooses  71% correctly, and writes   0% of its stories without a mistake
middle  chooses  83% correctly, and writes   3% of its stories without a mistake
big     chooses 100% correctly, and writes  90% of its stories without a mistake
```

## Is it only luck?

![ask enough, and only then celebrate](images/is-it-only-luck.svg)

*ask enough, and only then celebrate*

Is the big model really better than the middle one? With twenty questions, it is one hundred percent against eighty. That looks clear, but it is only four questions. By pure luck, that would happen in about twelve percent of the cases. That is not proof. With all four hundred questions, luck is practically out of the question. The clever thing about this test is that it only looks at the questions in which exactly one of the two is right. Where both know it, or neither of them does, you learn nothing about the difference. So ask enough, and only then celebrate.

```text
middle against big with  20 questions: 80% and 100%, by pure luck in 12.5% of the cases
middle against big with 400 questions: 83% and 100%, by pure luck in 0.0% of the cases
```

## What to remember

![many marks, and not just one](images/what-to-remember.svg)

*many marks, and not just one*

To sum up. A language model shows what it can do by what surprises it. With pairs of sentences that differ in one word, you can test each ability on its own. A single mark hides strengths and weaknesses. Choosing is much easier than writing, so let it write, too. And calculate whether a difference could be luck. With this, our chapter about large language models is finished. You know how they are made, taught, shrunk and examined. So far, they have only known words, though. In the next chapter, they learn to see and to hear.

```text
           animals     memory  she or he     things
small         100%        60%        90%        42%
middle        100%        71%       100%        65%
big           100%       100%       100%       100%
```

## Everything the demo prints

```text
An exam with two choices
  right: one day ben went to the town . in the town he
  wrong: one day ben went to the town . in the town she

The marks
  small     5,152 weights: 71.5% right, surprise 0.44
  middle   16,448 weights: 83.0% right, surprise 0.36
  big     107,200 weights: 100.0% right, surprise 0.19

What exactly can they do
             animals     memory  she or he     things
  small         100%        60%        90%        42%
  middle        100%        71%       100%        65%
  big           100%       100%       100%       100%

Choosing is easier than writing
  small   chooses  71% correctly, and writes   0% of its stories without a mistake
  middle  chooses  83% correctly, and writes   3% of its stories without a mistake
  big     chooses 100% correctly, and writes  90% of its stories without a mistake

Is it only luck
  middle against big with  20 questions: 80% and 100%, by pure luck in 12.5% of the cases
  middle against big with 400 questions: 83% and 100%, by pure luck in 0.0% of the cases
```

[Back to the project](../README.md)
