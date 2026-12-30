# Mixture of Experts with PyTorch: the story

**Inside the transformer, the thinking part is divided among eight. For each letter, only two of them get up.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Thirty-two secret codes

![many small facts to remember](images/thirty-two-secret-codes.svg)

*many small facts to remember*

Remember the secret writing from your childhood: every letter stands for another one. Here, there are thirty-two such codes. At the beginning of each row, there is a sign that says which code is used. After that, every letter has to be translated. So the network has to look back at the sign first. That is the job of the looking part. And then it has to know what this letter means in this code. That is the job of the thinking part. In total, it has to remember six hundred and forty little facts. Where does it put them all?

```text
code 12: letters 19 13 0 3 19 7 3 -> 16 0 11 6 16 18 6
```

## One thinker or many

![as good as the large one, with a third of the work](images/one-thinker-or-many.svg)

*as good as the large one, with a third of the work*

First, a single small thinker with about four hundred and fifty weights. It is right in eighty-nine percent of the cases. It is simply full. Then we give it seven times as many weights. Now it is ninety-eight percent. But all of these weights have to work for every letter. And now eight small ones, of which only two are asked. They are right in ninety-eight percent, too. So they are just as good as the large one. But for each letter, only eleven hundred weights had to work, in place of more than three thousand.

```text
one small                  454 weights,    454 of them work for a letter:  89% right
one large                3,184 weights,  3,184 of them work for a letter:  98% right
eight small, two asked   3,632 weights,  1,100 of them work for a letter:  98% right
```

## Who is asked?

![divided, but not as we would have done it](images/who-is-asked.svg)

*divided, but not as we would have done it*

We look at who is working. The work is spread quite evenly. The busiest expert does sixteen percent, and the laziest ten. And who is responsible for which code? In the house with the eight topics, there were clear specialists. Here, it is more mixed. The first code goes mostly to expert C, but only with twenty-five percent, and the rest to many others. So they have divided the work in their own way, not by codes, but by some mixture that we do not understand. In large models, it is the same. You will hardly ever find an expert for poems there.

```text
share of the work: A 13%, B 11%, C 13%, D 11%, E 13%, F 12%, G 10%, H 16%
code 0: mostly C 25%, A 15%, E 13%
code 1: mostly F 18%, C 16%, H 15%
code 2: mostly A 18%, E 18%, H 17%
```

## Is fairness necessary?

![not a big problem here, but in large models](images/is-fairness-necessary.svg)

*not a big problem here, but in large models*

And what if nobody watches the doorman? Then the busiest expert does nineteen percent of the work, and the laziest only six. So he is less fair, but nothing bad happens here. The result is even just as good. We have to be honest about that. With a small task like this, the problem hardly shows. In large models, it is different. There, the experts are on different chips. If one is overrun and the others are waiting, everybody has to wait. So fairness is above all a question of speed there.

```text
the busiest expert does 19% of the work, the laziest 6%; 99% right
with a fair one: 16% and 10%; 98% right
```

## In a large model

![it knows a lot, but only a few are working](images/in-a-large-model.svg)

*it knows a lot, but only a few are working*

How large does it get? A well-known open model has six hundred and seventy-one billion weights. That is gigantic. But for each word, only thirty-seven billion of them work, a good five percent. The rest are waiting for their turn. So it knows as much as a giant, but it answers as quickly as a much smaller one. It would never fit into your computer, though. All the experts have to be ready, and that takes several hundred gigabytes. It is like a hospital. You only see two doctors, but the building has to be large enough for all of them.

```text
a well-known open one has 671 billion weights, and 37 billion of them work for each word: 5.5%
```

## What to remember

![much knowledge, and little work](images/what-to-remember.svg)

*much knowledge, and little work*

To sum up. In a transformer, the thinking part can be divided among several experts, and for each word, only a few of them get up. With the same quality, only a third of the weights had to work here. In large models, it is even less. How they divide the work is their own secret, and rarely what we would expect. It does not save any memory, because everybody has to be ready. So we can have much knowledge at a low price. What is still expensive is a long text, because everybody looks at everybody there. That is what comes next.

```text
one small                  454 weights,    454 of them work for a letter:  89% right
one large                3,184 weights,  3,184 of them work for a letter:  98% right
eight small, two asked   3,632 weights,  1,100 of them work for a letter:  98% right
```

## Everything the demo prints

```text
Many secret codes
  code 12: letters 19 13 0 3 19 7 3 -> 16 0 11 6 16 18 6

One thinker or many
  one small                  454 weights,    454 of them work for a letter:  89% right
  one large                3,184 weights,  3,184 of them work for a letter:  98% right
  eight small, two asked   3,632 weights,  1,100 of them work for a letter:  98% right

Who is asked
  share of the work: A 13%, B 11%, C 13%, D 11%, E 13%, F 12%, G 10%, H 16%
  code 0: mostly C 25%, A 15%, E 13%
  code 1: mostly F 18%, C 16%, H 15%
  code 2: mostly A 18%, E 18%, H 17%

Without a fair doorman
  the busiest expert does 19% of the work, the laziest 6%; 99% right
  with a fair one: 16% and 10%; 98% right

In a large model
  a well-known open one has 671 billion weights, and 37 billion of them work for each word: 5.5%
```

[Back to the project](../README.md)
