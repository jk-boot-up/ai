# Information and Entropy: the story

**Think of an animal. How many questions with yes or no does it take to find it? The answer judges language models too.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Think of an animal

![two questions are always enough](images/think-of-an-animal.svg)

*two questions are always enough*

Let us play. I think of one of four animals: a dog, a cat, a horse or an owl. You may only ask questions that I can answer with yes or no. What do you ask? You could ask: is it the owl? If you are unlucky, that takes three questions. Better ask: is it the dog or the cat? Whatever I answer, half of the animals are gone. One more question, and you know it. So two questions are always enough. With eight animals it would be three, and with sixteen it would be four. Each good question cuts the number in half. One such answer, yes or no, is called a bit.

```text
is it a dog or a cat? then: is it the first of the two?
always 2 questions, because 2 times 2 is 4
```

## How surprised are you?

![rare things tell you more](images/how-surprised-are-you.svg)

*rare things tell you more*

Now turn it round. How much does it tell you when something happens? The sun came up this morning. You knew that, so you learn nothing: zero bits. A coin shows heads. That is one bit, like one answer with yes or no. One of four animals is two bits. And something that happens only once in a thousand times is about ten bits, because you would need ten questions to find it among a thousand things. So the rarer something is, the more it surprises you, and the more you learn from it. Information is surprise, counted in questions.

```text
the sun rises           0 bits
a coin shows heads      1 bits
one of four animals     2 bits
one of 1,024           10 bits
```

## Most children think of a dog

![likely animals need few questions](images/most-children-think-of-a-dog.svg)

*likely animals need few questions*

Now we play with children, and we notice something. Half of them think of the dog. A quarter think of the cat, and the horse and the owl share the rest. Do you still ask the same questions? No! You ask first: is it the dog? Half of the time you are done after a single question. If not, you ask for the cat, and then for the horse. An owl now takes three questions, which is more than before. But owls are rare. On average, you need one and three quarter questions, and not two. The rule is: ask for the likely things first. Programs that make files smaller do just this.

```text
dog    chance 0.5    1 question
cat    chance 0.25   2 questions
horse  chance 0.125  3 questions
owl    chance 0.125  3 questions
on average 1.75 questions, less than 2
```

## The limit that nobody can beat

![the average surprise](images/the-limit-that-nobody-can-beat.svg)

*the average surprise*

Is there an even better way to ask? No. There is a limit, and it is easy to work out. Take the surprise of each animal, and average them, with the likely animals counting more. This average surprise is called entropy. If all four animals are equally likely, it is two bits. With mostly dogs, it is one and three quarters, and that is exactly what we reached. And if every child always thinks of the dog, it is zero, because you do not have to ask at all. So entropy measures how hard something is to predict.

```text
all equal     2.00 bits
mostly dogs   1.75 bits
always a dog  0.00 bits
```

## The price of a wrong belief

![wrong beliefs mean more surprise](images/the-price-of-a-wrong-belief.svg)

*wrong beliefs mean more surprise*

What if you are wrong about the children? Suppose you believe that most of them love owls. Then you ask for the owl first, almost always in vain. You are surprised again and again, on average by more than two and a half bits. Somebody who thinks that all animals are equally likely does better, with two bits. And somebody who knows the truth needs only one and three quarters. The average surprise of somebody with a wrong belief is called cross-entropy. It is never smaller than the entropy. The closer your belief is to the truth, the smaller it becomes.

```text
the truth is known:          1.75 bits
all are believed equal:      2.00 bits
owls are believed the most:  2.62 bits
```

## How a language model is judged

![the surprise at the word that really came](images/how-a-language-model-is-judged.svg)

*the surprise at the word that really came*

And now you understand how a language model learns. It reads a text, and before each word it says how likely every possible next word is. Then the real word appears. If the model gave it a chance of ninety percent, it is hardly surprised. With fifty percent, the surprise is one bit. With one percent, it is almost seven bits. The average of these surprises is the loss, the number that should become small. So training a language model means: be less and less surprised by what people write.

```text
it gave the word that really came a chance of 0.9: surprise 0.15 bits
it gave the word that really came a chance of 0.5: surprise 1.00 bits
it gave the word that really came a chance of 0.01: surprise 6.64 bits
```

## What to remember

![learning is being less surprised](images/what-to-remember.svg)

*learning is being less surprised*

To sum up. A bit is one answer with yes or no. Rare things surprise us, and surprise is information. Ask for the likely things first, and you need fewer questions. Entropy is the average surprise, and no way of asking can beat it. Cross-entropy is the average surprise of somebody whose belief is wrong. And learning, for very many models, simply means making that surprise as small as possible.

```text
all equal     2.00 bits
mostly dogs   1.75 bits
always a dog  0.00 bits
```

## Everything the demo prints

```text
Four animals, all equally likely
  is it a dog or a cat? then: is it the first of the two?
  always 2 questions, because 2 times 2 is 4

How surprising is an answer
  the sun rises           0 bits
  a coin shows heads      1 bits
  one of four animals     2 bits
  one of 1,024           10 bits

Most children think of a dog
  dog    chance 0.5    1 question
  cat    chance 0.25   2 questions
  horse  chance 0.125  3 questions
  owl    chance 0.125  3 questions
  on average 1.75 questions, less than 2

The entropy is the limit
  all equal     2.00 bits
  mostly dogs   1.75 bits
  always a dog  0.00 bits

The price of a wrong belief
  the truth is known:          1.75 bits
  all are believed equal:      2.00 bits
  owls are believed the most:  2.62 bits

How a language model is judged
  it gave the word that really came a chance of 0.9: surprise 0.15 bits
  it gave the word that really came a chance of 0.5: surprise 1.00 bits
  it gave the word that really came a chance of 0.01: surprise 6.64 bits
```

[Back to the project](../README.md)
