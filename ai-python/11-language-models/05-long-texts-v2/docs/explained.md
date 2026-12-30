# Long Texts with PyTorch: the story

**In practice, it was always right. But then the texts got longer. What helps: squeezing, or practising?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Find it again

![find the name, and go one word further](images/find-it-again.svg)

*find the name, and go one word further*

Somebody reads you a list. Mia has the key, Tom has the ladder, Lea has the lamp, and in between there is a lot of small talk. At the end, you are asked: what did Tom have? This is exactly what our model has to do. In each text, there are six facts, each with a name and a thing right after it, and the rest is filling. It sounds easy. But the model has to find the name again, and then go one word further. This looking up is what language models do all day long, when they work with your documents.

```text
... ... name12 thing18 name35 thing3 ... ... ... name27 thing16 ... name2 thing9 name3 thing11 name34 thing17 ? name12 -> thing18
```

## Longer and longer

![it has never been so far out](images/longer-and-longer.svg)

*it has never been so far out*

The model practises with texts of thirty-two words, until it is always right. Now we make the texts longer. The task stays exactly the same, there is just more small talk in between. With sixty-four words, it is still right in ninety-two percent. With one hundred and twenty-eight, sixty-nine. And with five hundred and twelve, only every fourth answer is right. Why? It has never seen such places before. It is like a runner who has only ever trained for the hundred metres, and is suddenly put into a marathon. The legs are the same, but the distance is new.

```text
 32 words: 100% right
 64 words:  92% right
128 words:  69% right
256 words:  48% right
512 words:  25% right
```

## Squeeze the places

![a map with a different scale](images/squeeze-the-places.svg)

*a map with a different scale*

Now comes a trick that costs nothing. The model knows places only up to thirty-two. So we simply squeeze the long text. In a text that is four times as long, place one hundred becomes place twenty-five. Now everything lies in a region that it knows, only closer together. It is like a map with a different scale. And see what happens! With one hundred and twenty-eight words, it rises from sixty-nine to eighty-nine percent. With five hundred and twelve, from twenty-five to seventy. And we have not trained a single step for it.

```text
128 words, squeezed to the places of 32: 89% in place of 69%
512 words, squeezed to the places of 32: 70% in place of 25%
```

## Practise a little more

![sixty more steps are enough](images/practise-a-little-more.svg)

*sixty more steps are enough*

The other way is practice. We take the finished model, and let it practise for just sixty more steps, with short and with long texts. After that, it is right in ninety-three percent with one hundred and twenty-eight words, and in eighty-one with two hundred and fifty-six. Even with five hundred and twelve, which it has never practised, it more than doubles. And it has not forgotten the short ones. So you do not have to start from the beginning. In real life, both are combined: first squeeze the places, and then practise a little.

```text
 32 words: 100% right
128 words:  93% right
256 words:  81% right
512 words:  57% right
```

## Only look at the neighbours

![it depends on the task](images/only-look-at-the-neighbours.svg)

*it depends on the task*

And what about saving work? We let everybody look only at the last sixty-four words. That would be four times less work for a text of two hundred and fifty-six. But the right answers fall from eighty-one percent to twenty-eight. No wonder: most of the facts stand further in front than that. For this task, small windows are simply wrong. For others, where only the neighbourhood counts, they are excellent. So the question is never, which method is the best. The question is, what does my task need? And you only find that out by measuring.

```text
windows of 256, a text of 256 words: 81% right
windows of  64, a text of 256 words: 28% right
```

## What to remember

![do not believe the package, test it](images/what-to-remember.svg)

*do not believe the package, test it*

To sum up. A model is good at the lengths with which it has practised. Beyond that, it gets worse and worse, without telling you. If you squeeze the places, much of it comes back, and for free. A little practice with long texts brings even more. And if you only look at the neighbours, you lose what is far away. So before you trust a model with a whole book, hide a few needles in it. But all of these readers leaf back all the time. Could one also read without ever looking back?

```text
 32 words: 100% right
 64 words:  92% right
128 words:  69% right
256 words:  48% right
512 words:  25% right
```

## Everything the demo prints

```text
Find it again
  ... ... name12 thing18 name35 thing3 ... ... ... name27 thing16 ... name2 thing9 name3 thing11 name34 thing17 ? name12 -> thing18

Longer and longer
   32 words: 100% right
   64 words:  92% right
  128 words:  69% right
  256 words:  48% right
  512 words:  25% right

Squeeze the places
  128 words, squeezed to the places of 32: 89% in place of 69%
  512 words, squeezed to the places of 32: 70% in place of 25%

Practise a little with long texts
   32 words: 100% right
  128 words:  93% right
  256 words:  81% right
  512 words:  57% right

Only look at the neighbours
  windows of 256, a text of 256 words: 81% right
  windows of  64, a text of 256 words: 28% right
```

[Back to the project](../README.md)
