# Pictures from Words: the story

**A blue square at the bottom left. The painter has never seen one, but it knows what blue is, and what a square is.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Pictures and their descriptions

![a picture, and the words that go with it](images/pictures-and-their-descriptions.svg)

*a picture, and the words that go with it*

You type a few words, and a machine paints a picture. How does it know what you want? It has learned with pairs: a picture, and the description that belongs to it. We build a small world for that. There are five colours, six shapes and four corners. A green cross at the top left. A yellow ring at the bottom right. Our painter gets to see one hundred such pictures. But we hide some of them, on purpose. It never sees a red cross, a green ring, or a blue square. Remember that, because we will come back to it.

```text
100 pictures, for example: a red square at the top left
never shown: a red cross, a green ring, a blue square, a yellow corner, a black bar
```

## The wish is read at every step

![your words pull in the right direction](images/the-wish-is-read-at-every-step.svg)

*your words pull in the right direction*

The painter works as you know it: from noise to a picture, step by step, always asking for the direction. The only new thing is that it gets your sentence along with it. The words become numbers, and these are added in every part of the network. So at each step, it does not only ask, which way is a picture? It asks, which way is this picture? In the noise at the beginning, there is neither green nor a cross. But your words pull it gently in the right direction, and step by step, what you wished for appears.

```text
the error falls from 1.94 to 0.14
g . . g . . . . .      . . . . . . . . .
. g g . . . . . .      . . . . . . . . .
. g g . . . . . .      . . . . . . . . .
g . . g . . . . .      . . . . . . . . .
. . . . . . . . .      . . . . . . . . .
. . . . . . . . .      . . . . . . b b .
. . . . . . . . .      . . . . . b . . b
. . . . . . . . .      . . . . . b . . b
. . . . . . . . .      . . . . . . b b .
```

## It listens!

![what was wished for has appeared](images/it-listens.svg)

*what was wished for has appeared*

We say: a green cross at the top left. And there it is, clean and in the right place. We say: a blue ring at the bottom right. It is there, too. None of these pictures is stored anywhere. Each one has been made fresh from random noise. If you ask twice, you get two slightly different ones. The painter has found out by itself which word means what. Nobody told it that green is a colour and cross is a shape. It has only noticed that, whenever this word was there, the picture looked like that.

```text
the error falls from 1.94 to 0.14
g . . g . . . . .      . . . . . . . . .
. g g . . . . . .      . . . . . . . . .
. g g . . . . . .      . . . . . . . . .
g . . g . . . . .      . . . . . . . . .
. . . . . . . . .      . . . . . . . . .
. . . . . . . . .      . . . . . . b b .
. . . . . . . . .      . . . . . b . . b
. . . . . . . . .      . . . . . b . . b
. . . . . . . . .      . . . . . . b b .
```

## Something it has never seen

![put together from what it knows](images/something-it-has-never-seen.svg)

*put together from what it knows*

Now comes the best part. Do you remember what we have hidden? We wish for a blue square, and a red cross. The painter has never seen either of them in its life. And it paints them without a mistake! In two hundred attempts, the colour, the shape and the place were right every time. It knows blue from the blue rings, and it knows squares from the red squares. It puts the two together. That is why large machines can paint an astronaut on a horse. They have never seen one either. But they know astronauts, and they know horses.

```text
the colour is right in 100%, the place in 100%, the shape in 100%, everything in 100%
. . . . . . . . .      . . . . . r . . r
. . . . . . . . .      . . . . . . r r .
. . . . . . . . .      . . . . . . r r .
. . . . . . . . .      . . . . . r . . r
. . . . . . . . .      . . . . . . . . .
b b b b . . . . .      . . . . . . . . .
b b b b . . . . .      . . . . . . . . .
b b b b . . . . .      . . . . . . . . .
b b b b . . . . .      . . . . . . . . .
```

## It takes enough variety

![variety teaches the parts](images/it-takes-enough-variety.svg)

*variety teaches the parts*

That did not work straight away, to be honest. In a first attempt, our world had only three colours and four shapes. The painter then mixed things up. Asked for a red cross, it painted a red bar with green corners! With so few examples, it had learned whole pictures, and not their parts. Only when there were more colours and more shapes did it understand that these are two separate things. Variety in the examples is worth more than sheer quantity. Children, too, only understand what blue means when they have seen many different blue things.

```text
the colour is right in 100%, the place in 100%, the shape in 100%, everything in 100%
. . . . . . . . .      . . . . . r . . r
. . . . . . . . .      . . . . . . r r .
. . . . . . . . .      . . . . . . r r .
. . . . . . . . .      . . . . . r . . r
. . . . . . . . .      . . . . . . . . .
b b b b . . . . .      . . . . . . . . .
b b b b . . . . .      . . . . . . . . .
b b b b . . . . .      . . . . . . . . .
b b b b . . . . .      . . . . . . . . .
```

## How strictly should it obey?

![with the wish, without it, and the difference](images/how-strictly-should-it-obey.svg)

*with the wish, without it, and the difference*

There is one more wheel. At every step, the painter asks itself twice: where would I go with the wish, and where without it? The difference is exactly what your words change. You can make this difference stronger. With strength zero, it does not listen at all. Only one percent then happen to be right. With strength one or two, everything is right here. With large machines, more strength means that it follows your words more closely. But if you overdo it, the pictures become garish and stiff, like somebody who tries much too hard to please.

```text
strength 0:  63% are clear pictures,   1% show the wish
strength 1: 100% are clear pictures, 100% show the wish
strength 2: 100% are clear pictures, 100% show the wish
```

## What to remember

![known things, put together anew](images/what-to-remember.svg)

*known things, put together anew*

To sum up. A painter learns from pictures and their descriptions. Later, it reads your wish at every step, on the way from the noise to the picture. It can put things together that it has never seen together, if there was enough variety in its examples. With a wheel, you decide how closely it follows your words. And please use it honestly: say that a machine painted it, and respect other people. With that, our machines can read, write and paint. In the next chapter, we go back to the language models, and make them really useful.

```text
the error falls from 1.94 to 0.14
g . . g . . . . .      . . . . . . . . .
. g g . . . . . .      . . . . . . . . .
. g g . . . . . .      . . . . . . . . .
g . . g . . . . .      . . . . . . . . .
. . . . . . . . .      . . . . . . . . .
. . . . . . . . .      . . . . . . b b .
. . . . . . . . .      . . . . . b . . b
. . . . . . . . .      . . . . . b . . b
. . . . . . . . .      . . . . . . b b .
```

## Everything the demo prints

```text
Pictures and their descriptions
  100 pictures, for example: a red square at the top left
  never shown: a red cross, a green ring, a blue square, a yellow corner, a black bar

Tell it what to draw
  the error falls from 1.94 to 0.14
  g . . g . . . . .      . . . . . . . . .
  . g g . . . . . .      . . . . . . . . .
  . g g . . . . . .      . . . . . . . . .
  g . . g . . . . .      . . . . . . . . .
  . . . . . . . . .      . . . . . . . . .
  . . . . . . . . .      . . . . . . b b .
  . . . . . . . . .      . . . . . b . . b
  . . . . . . . . .      . . . . . b . . b
  . . . . . . . . .      . . . . . . b b .

Does it obey
  strength 0:  63% are clear pictures,   1% show the wish
  strength 1: 100% are clear pictures, 100% show the wish
  strength 2: 100% are clear pictures, 100% show the wish

Something it has never seen
  the colour is right in 100%, the place in 100%, the shape in 100%, everything in 100%
  . . . . . . . . .      . . . . . r . . r
  . . . . . . . . .      . . . . . . r r .
  . . . . . . . . .      . . . . . . r r .
  . . . . . . . . .      . . . . . r . . r
  . . . . . . . . .      . . . . . . . . .
  b b b b . . . . .      . . . . . . . . .
  b b b b . . . . .      . . . . . . . . .
  b b b b . . . . .      . . . . . . . . .
  b b b b . . . . .      . . . . . . . . .

Without a wish
  119 of 200 are clear pictures, 64 different ones
```

[Back to the project](../README.md)
