# Transformer Block with PyTorch: the story

**What happens if you take a part out? A secret recipe book shows what looking, thinking and the shortcut are for.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A secret recipe book

![look, and then know](images/a-secret-recipe-book.svg)

*look, and then know*

Imagine a kitchen with five ingredients that stand in a long row. At each place, the network has to mix the one here with the two before it, and say what comes out. That is written in a secret recipe book with one hundred and twenty-five recipes. Nobody shows the book to the network. It only sees results, and has to work out the recipes from them. It needs two things for that. It has to look: which two stood before me? And it has to know: what do these three make together?

```text
ingredients  4 4 3 0 3 4 2 3
what is made 2 2 1 9 9 1 1 4
for example, 4, 4 and 3 make 1; there are 125 recipes, and nobody tells them
```

## Take the looking out

![it knows a lot, but it sees nothing](images/take-the-looking-out.svg)

*it knows a lot, but it sees nothing*

A complete brick gets everything right, one hundred percent. Now we take out the looking. Each word only knows itself, and has no idea which ones stood before it. It falls to twenty-eight percent. That is a little better than blind guessing, because one of three ingredients is still known. But more is not possible, however long it learns. It is like a cook who has a lot of experience, but is standing in the dark. They cannot use their knowledge, because they do not know what is in the pot.

```text
one complete brick    100% right
without looking        28% right
without thinking       80% right
```

## Take the thinking out

![knowledge sits in the thinking part](images/take-the-thinking-out.svg)

*knowledge sits in the thinking part*

Next, we put the looking back in, and take out the thinking. Now it reaches eighty percent. That is surprisingly good! The looking can already do a bit of calculating on its own. But for the last fifth, it is not enough. There is no place where it could remember so many recipes. Researchers have found the same thing in large language models. A great deal of what they know about the world, for example which city is the capital of which country, sits in the thinking parts. Looking finds things, and thinking knows them.

```text
one complete brick    100% right
without looking        28% right
without thinking       80% right
```

## Stack them high

![high towers need shortcuts](images/stack-them-high.svg)

*high towers need shortcuts*

What is gained by a higher tower? We give narrower bricks only a short training. Two of them reach fifty-three percent, and eight of them ninety-one. With more floors, more can be worked out in the same time. Now we take the shortcuts away. With two floors, it hardly makes a difference. But with eight, it falls to eighteen percent! The higher tower is suddenly much worse than the low one. So the shortcut is no detail. It is what makes high towers possible in the first place.

```text
2 bricks complete             53% right
8 bricks complete             91% right
2 bricks without shortcuts    50% right
8 bricks without shortcuts    18% right
```

## How large is a brick?

![the same plan, only larger](images/how-large-is-a-brick.svg)

*the same plan, only larger*

Our brick has twenty-eight thousand weights. A small language model uses the very same plan, only wider, and has twelve of them on top of each other. That makes eighty-five million weights. A large one, with thirty-two very wide bricks, has more than six billion. But there is nothing new in it! The same four parts, only larger and more often. If you double the width, the weights become four times as many. That is why these models get so expensive so quickly. The plan itself fits on one page.

```text
this one                   48 numbers for each word,      28,272 weights in a brick,  1 bricks:        28,272
a small language model    768 numbers for each word,   7,087,872 weights in a brick, 12 bricks:    85,054,464
a large one              4096 numbers for each word, 201,379,840 weights in a brick, 32 bricks: 6,444,154,880
```

## What to remember

![each part has its own task](images/what-to-remember.svg)

*each part has its own task*

To sum up. If you want to know what a part is good for, take it out. Without looking, a word does not know what is around it. Without thinking, there is no room for what has been learned. Without the shortcuts, a high tower learns almost nothing. Only together do they make a good brick. And large models have the same plan as our small one, only wider and higher. Now we have what we need. With these bricks, we first build a model that fills in missing words.

```text
one complete brick    100% right
without looking        28% right
without thinking       80% right
```

## Everything the demo prints

```text
Look and think
  ingredients  4 4 3 0 3 4 2 3
  what is made 2 2 1 9 9 1 1 4
  for example, 4, 4 and 3 make 1; there are 125 recipes, and nobody tells them

Take something out
  one complete brick    100% right
  without looking        28% right
  without thinking       80% right

Stack them high
  2 bricks complete             53% right
  8 bricks complete             91% right
  2 bricks without shortcuts    50% right
  8 bricks without shortcuts    18% right

How large is a brick
  this one                   48 numbers for each word,      28,272 weights in a brick,  1 bricks:        28,272
  a small language model    768 numbers for each word,   7,087,872 weights in a brick, 12 bricks:    85,054,464
  a large one              4096 numbers for each word, 201,379,840 weights in a brick, 32 bricks: 6,444,154,880
```

[Back to the project](../README.md)
