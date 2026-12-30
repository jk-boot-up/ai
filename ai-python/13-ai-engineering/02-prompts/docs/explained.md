# Prompts: the story

**The same model, and the same twenty-four letters. Once it gets none right, and once twenty-one. The only difference is how it was asked.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Asked in a hurry

![a new colleague, and no idea what to do](images/asked-in-a-hurry.svg)

*a new colleague, and no idea what to do*

A new colleague is starting in your shop. You put a letter in their hand, say, what is this, and are gone. What are they supposed to do? That is just how many people talk to a language model. The letter says that a lamp arrived broken. We ask: what is this? And the model explains to us at length that this is a description of the condition of a lamp. That is not even wrong. But we wanted to know into which tray the letter belongs. We try it with twenty-four letters, and not one of the answers can be used. The model is not stupid. We have not told it what we want.

```text
asked:    What is this? The lamp arrived broken.
answered: The statement "The lamp arrived broken" is a **description of the condition of the lamp up ...
answers that fit into a tray: 0 of 24
```

## Say what you want

![clear for you is not always clear for others](images/say-what-you-want.svg)

*clear for you is not always clear for others*

So we say what we want. Sort this letter to a shop. Answer with exactly one word: complaint, question, praise or order. That is clear, isn't it? For the broken lamp, the model repeats the letter, thinks aloud, and at the end it says: complaint. That is right, but it is not one word. The program behind it cannot do anything with that. Only nine answers can be used, and five are right. With a large model, this prompt would perhaps be enough. A small one needs more help. And what you find clear is not always clear to somebody else.

```text
asked:    Sort this letter to a shop. Answer with exactly one word: complaint, question, praise or order. Letter: The lamp arrived broken.
answered: The lamp arrived broken.  
The word that fits best is: **complaint**.  
```

## Explain the words

![the rules help, but the feeling is missing](images/explain-the-words.svg)

*the rules help, but the feeling is missing*

What do these words mean in your shop? That is what you would explain to the new colleague. A complaint means that something went wrong, even if it sounds friendly. A question means that the customer wants to know something. We write that at the very top, as a rule, and the letter comes separately after it. Now thirteen are right, more than twice as many. But the model thinks that, do you also sell bulbs, is an order. And, what a lovely shop, is an order for it, too. It has understood the rules, but it does not yet have a feeling for them.

```text
right: 13 of 24
  wrong, order: Do you also sell bulbs?
  wrong, order: What a lovely shop, thank you!
  wrong, None: I have been waiting for three weeks now.
```

## Show how it is done

![watch how it is done, and then do it](images/show-how-it-is-done.svg)

*watch how it is done, and then do it*

How do you get a feeling for something? By watching. So we show the model four letters that have already been sorted, one for each tray. For example: wonderful, the wrong size again. That is a complaint, although it says wonderful. We write it like a conversation, as if the model had already answered four times. Now it knows exactly what an answer looks like, just one word. And twenty-one of twenty-four are right! We have not trained anything, and no weight has changed. Four examples were enough. It is important that these examples do not occur in our test, or we would be fooling ourselves.

```text
right: 21 of 24
  wrong, None: I will certainly come back.
  wrong, None: The parcel was here the very next day, wonderful.
  wrong, question: Is this what you call careful packing?
```

## Compare all four

![the same model, but four ways of asking](images/compare-all-four.svg)

*the same model, but four ways of asking*

Let us put them side by side. In a hurry, nothing is right. With a clear task, five, with an explanation, thirteen, and with examples, twenty-one. It is always the same model. But look at the price as well. The last way has seventy-seven words, and the first one only seven. They are read again for every single letter. That is still much cheaper than a larger model. And what about the last three? One of them says: is this what you call careful packing? The model takes it for a question. Even people have to think for a moment there. Perhaps that one is just what your next example should be like.

```text
way             usable   right   words to read
in a hurry           0       0               7
clear                9       5              21
explained           19      13              49
with examples       22      21              77
```

## What to remember

![like explaining it to a new colleague](images/what-to-remember.svg)

*like explaining it to a new colleague*

To sum up. Write to a model as you would talk to a new colleague. Say what is to be done, and which answers are possible. Explain what the words mean. Show a few solved examples, and above all the difficult ones. Then test it with letters whose answers you know, and count. There are no magic words, only clear ones. And before you buy a larger model, first ask better. But sometimes, one single word is not enough. From an invoice, you want the company, the date, every item and the total. How to get such data in a clean form comes next.

```text
right: 21 of 24
  wrong, None: I will certainly come back.
  wrong, None: The parcel was here the very next day, wonderful.
  wrong, question: Is this what you call careful packing?
```

## Everything the demo prints

```text
Asked in a hurry
  asked:    What is this? The lamp arrived broken.
  answered: The statement "The lamp arrived broken" is a **description of the condition of the lamp up ...
  answers that fit into a tray: 0 of 24

Say what you want
  asked:    Sort this letter to a shop. Answer with exactly one word: complaint, question, praise or order. Letter: The lamp arrived broken.
  answered: The lamp arrived broken.  
The word that fits best is: **complaint**.  

**Answer:** complaint
  right: 5 of 24
    wrong, None: The lamp arrived broken.
    wrong, None: Do you also sell bulbs?
    wrong, None: What a lovely shop, thank you!

Explain the words
  right: 13 of 24
    wrong, order: Do you also sell bulbs?
    wrong, order: What a lovely shop, thank you!
    wrong, None: I have been waiting for three weeks now.

Show examples
  right: 21 of 24
    wrong, None: I will certainly come back.
    wrong, None: The parcel was here the very next day, wonderful.
    wrong, question: Is this what you call careful packing?

Compare all four
  way             usable   right   words to read
  in a hurry           0       0               7
  clear                9       5              21
  explained           19      13              49
  with examples       22      21              77
```

[Back to the project](../README.md)
