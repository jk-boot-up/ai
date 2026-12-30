# Choosing the Next Word with PyTorch: the story

**One and the same model, but one, a hundred and sixty-five, or two hundred different stories. It only depends on the choice.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## One story, a hundred times

![a hundred stories, and all the same](images/one-story-a-hundred-times.svg)

*a hundred stories, and all the same*

We take the little model from before, which writes about children and animals. This time, it does not learn anything new. We only change how it chooses its words. First, always the likeliest one. One day Tom went to the forest. In the forest he met a cat. The cat purred loudly. He ate a cake, and the cat went home with Tom. A nice story, without any mistake! We ask for another one, and get the same. And again. A hundred requests, and always the same story. It is safe, but you will not buy a second book.

```text
one day tom went to the forest . in the forest he met a cat . the cat purred loudly . he ate a cake and the cat went home with tom .
100 stories, 1 different
```

## Warmer and warmer

![a little cool is often best](images/warmer-and-warmer.svg)

*a little cool is often best*

Now we make it warmer. With half the warmth, there are suddenly one hundred and sixty-five different stories among two hundred, and all of them are without a mistake! With normal warmth, there are a few more, but only eighty-one percent are right. At one and a half, it collapses: ten percent. So you do not pay for variety at first, and then you pay a lot. The best place is often a little on the cool side. There, the model still dares to do something, but does not say anything it hardly believes itself.

```text
warmth 0.0:   1 different stories of 200, 100.0% without a mistake
warmth 0.5: 165 different stories of 200, 100.0% without a mistake
warmth 1.0: 180 different stories of 200,  81.0% without a mistake
warmth 1.5: 199 different stories of 200,  10.5% without a mistake
warmth 2.5: 200 different stories of 200,   0.0% without a mistake
```

## Much too warm

![it has not forgotten anything](images/much-too-warm.svg)

*it has not forgotten anything*

What does it sound like if you turn the wheel all the way up? One day he any sang Ida cake read went tired in the Lea was dog not a along with the loudly could song. It is as if somebody were talking in a fever! And yet it is the same model that wrote perfect stories before. It has not forgotten anything. We have only forced it to take words that it finds quite unsuitable. So if a language model talks nonsense, it does not have to be a bad one. Perhaps it is only set badly.

```text
one day he any sang ida cake read went tired in the lea was dog not a along with the loudly could song the ...
```

## Cut off the nonsense

![a few bad words do most of the damage](images/cut-off-the-nonsense.svg)

*a few bad words do most of the damage*

Can we save the warm stories? With a warmth of one and a half, only ten percent were right. Now we only allow the five best words at each place. At once, it is fifty-six percent! And if we allow only the words that together make up ninety percent, it is just as many. There are still one hundred and ninety-four different stories. The few bad words had caused most of the damage. Each one was unlikely, but in thirty words, there is nearly always one of them. And one wrong word is enough to spoil a story.

```text
everything           199 different,  10.5% without a mistake
only the 5 best      195 different,  56.0% without a mistake
only the likely 90%  194 different,  56.0% without a mistake
```

## Sure and unsure

![generous here, and strict there](images/sure-and-unsure.svg)

*generous here, and strict there*

Why is the share cleverer than a fixed number? We look at two places in the text. After one day, a name must follow. Six children are possible, and all of them are needed to make up ninety percent. So the model may choose freely. Then comes a different place. One day Mia went to the park. In the. Here, only one word makes up ninety percent: park. The choice has shrunk to a single word, and a mistake is hardly possible. So the same rule is generous in one place, and strict in the other.

```text
one day ... 6 words make up 90%
one day mia went to the park . in the ... 1 word make up 90%
```

## What to remember

![the setting makes the difference](images/what-to-remember.svg)

*the setting makes the difference*

To sum up. The same model can be boring, lively or crazy. It only depends on how its next word is chosen. With no warmth, there is always the same text. With a little warmth, there are many, and hardly any mistakes. With too much, it becomes nonsense. Cutting off the unlikely words saves a lot, best with a share, which adapts by itself. So before you blame a model, look at how it is set. There is one more thing that you will have noticed in chat programs: the first word takes longer than all the others. Why is that?

```text
warmth 0.0:   1 different stories of 200, 100.0% without a mistake
warmth 0.5: 165 different stories of 200, 100.0% without a mistake
warmth 1.0: 180 different stories of 200,  81.0% without a mistake
warmth 1.5: 199 different stories of 200,  10.5% without a mistake
warmth 2.5: 200 different stories of 200,   0.0% without a mistake
```

## Everything the demo prints

```text
Always the likeliest word
  one day tom went to the forest . in the forest he met a cat . the cat purred loudly . he ate a cake and the cat went home with tom .
  100 stories, 1 different

Warmer and warmer
  warmth 0.0:   1 different stories of 200, 100.0% without a mistake
  warmth 0.5: 165 different stories of 200, 100.0% without a mistake
  warmth 1.0: 180 different stories of 200,  81.0% without a mistake
  warmth 1.5: 199 different stories of 200,  10.5% without a mistake
  warmth 2.5: 200 different stories of 200,   0.0% without a mistake

Much too warm
  one day he any sang ida cake read went tired in the lea was dog not a along with the loudly could song the ...

Cut off the nonsense
  everything           199 different,  10.5% without a mistake
  only the 5 best      195 different,  56.0% without a mistake
  only the likely 90%  194 different,  56.0% without a mistake

Sure and unsure
  one day ... 6 words make up 90%
  one day mia went to the park . in the ... 1 word make up 90%
```

[Back to the project](../README.md)
