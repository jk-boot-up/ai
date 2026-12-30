# Many Heads with PyTorch: the story

**Three questions at once. Nobody assigns the work, and still each reader finds a task of its own.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Three questions for each card

![three ways of looking at the same time](images/three-questions-for-each-card.svg)

*three ways of looking at the same time*

We lay sixteen cards in a row. Each has a colour and a shape. And for every card, there are three questions. Which shape is on the card just before? Which shape did the first card of the same colour have? And which colour did the whole row begin with? For the first question, you look next door. For the second, you search the whole row for a colour. For the third, you look at the very beginning. So they are three quite different ways of looking, and the network has to answer all of them at the same time.

```text
colours [4, 7, 5, 0, 3, 3, 3, 7], shapes [0, 4, 2, 1, 6, 7, 7, 6]
shape on the card before     [0, 0, 4, 2, 1, 6, 7, 7]
first shape with this colour [0, 4, 2, 1, 6, 6, 6, 4]
colour at the beginning      [4, 4, 4, 4, 4, 4, 4, 4]
```

## How many readers are needed?

![the same size, but better organised](images/how-many-readers-are-needed.svg)

*the same size, but better organised*

With only one reader, the network gets fifty-nine percent right. It has to squeeze three questions into one look. With two readers, it is seventy-eight percent. Two of the questions now work, but the one about the colour still fails. With four readers, everything is right. With eight, too, but it cannot get any better than that. And all these networks have exactly the same number of weights! They are not larger. The work is only divided in another way. Good organisation is sometimes worth more than size.

```text
          before   same colour   beginning     all
1 head      60%           28%         90%     59%
2 heads     98%           37%        100%     78%
4 heads    100%          100%        100%    100%
8 heads    100%          100%        100%    100%
all of them have 11,928 weights
```

## Who does what?

![they have shared the work by themselves](images/who-does-what.svg)

*they have shared the work by themselves*

Now we become curious, and look at the four readers one by one. The first one looks at cards of the same colour, with ninety-nine percent. The third one looks at the card just before, with ninety-seven. And the other two both look at the beginning of the row. So they have shared the work among themselves! Nobody has asked them to. We only said what the right answers are. As it was easier to specialise than to do everything a little, that is how it turned out. It is rather like in a good team.

```text
head A: looks at the card before with 5%, at the beginning 13%, at the same colour 99%
head B: looks at the card before with 7%, at the beginning 100%, at the same colour 18%
head C: looks at the card before with 97%, at the beginning 7%, at the same colour 18%
head D: looks at the card before with 7%, at the beginning 100%, at the same colour 18%
```

## Send one of them home

![what is missing shows what somebody did](images/send-one-of-them-home.svg)

*what is missing shows what somebody did*

But is it really true that they do this work? There is a simple test: send one home, and see what goes wrong. Without the reader for colours, the question about the colour falls from one hundred to sixteen percent. Everything else stays perfect. Without the reader for the card before, only this question falls, to twelve percent, and that is pure guessing. So our suspicion is proved. You do not only watch where somebody looks. You also check what is missing when they are not there.

```text
all four       100%, 100%, 100%
without head A 100%, 16%, 100%
without head B 100%, 100%, 96%
without head C 12%, 100%, 100%
without head D 100%, 100%, 87%
```

## A job done twice

![if one is missing, the other steps in](images/a-job-done-twice.svg)

*if one is missing, the other steps in*

And the two readers who both look at the beginning? If one of them goes home, the question is still answered correctly in ninety-six or eighty-seven percent of the cases. The other one steps in. So one of them would almost be enough. The same is true for large language models. Researchers have switched off single readers there, and often hardly anybody noticed. Some could even be taken out for good, and the model became faster. But a few are important, and without them, a lot goes wrong.

```text
all four       100%, 100%, 100%
without head A 100%, 16%, 100%
without head B 100%, 100%, 96%
without head C 12%, 100%, 100%
without head D 100%, 100%, 87%
```

## What to remember

![watch it, and then switch it off](images/what-to-remember.svg)

*watch it, and then switch it off*

To sum up. Several readers can answer several questions at once, without a single extra weight. Nobody has to assign the work. In training, they specialise by themselves. If you want to know what one of them does, look at where it looks. Then switch it off, and see what is missing. Some are irreplaceable, and others do a job that is already being done. One thing helped us here without our mentioning it: each card knew its place in the row. How do words know where they stand?

```text
head A: looks at the card before with 5%, at the beginning 13%, at the same colour 99%
head B: looks at the card before with 7%, at the beginning 100%, at the same colour 18%
head C: looks at the card before with 97%, at the beginning 7%, at the same colour 18%
head D: looks at the card before with 7%, at the beginning 100%, at the same colour 18%
```

## Everything the demo prints

```text
Three questions for each card
  colours [4, 7, 5, 0, 3, 3, 3, 7], shapes [0, 4, 2, 1, 6, 7, 7, 6]
  shape on the card before     [0, 0, 4, 2, 1, 6, 7, 7]
  first shape with this colour [0, 4, 2, 1, 6, 6, 6, 4]
  colour at the beginning      [4, 4, 4, 4, 4, 4, 4, 4]

How many readers
            before   same colour   beginning     all
  1 head      60%           28%         90%     59%
  2 heads     98%           37%        100%     78%
  4 heads    100%          100%        100%    100%
  8 heads    100%          100%        100%    100%
  all of them have 11,928 weights

Who does what
  head A: looks at the card before with 5%, at the beginning 13%, at the same colour 99%
  head B: looks at the card before with 7%, at the beginning 100%, at the same colour 18%
  head C: looks at the card before with 97%, at the beginning 7%, at the same colour 18%
  head D: looks at the card before with 7%, at the beginning 100%, at the same colour 18%

Send one home
  all four       100%, 100%, 100%
  without head A 100%, 16%, 100%
  without head B 100%, 100%, 96%
  without head C 12%, 100%, 100%
  without head D 100%, 100%, 87%
```

[Back to the project](../README.md)
