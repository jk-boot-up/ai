# Vision Language Model: the story

**You hold a receipt in front of the camera, and ask: what did the tea cost? How can a network look and answer at the same time?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A receipt

![each piece is treated like a word](images/a-receipt.svg)

*each piece is treated like a word*

You come home from shopping, and wonder: how much was the tea, actually? You take the receipt out of your pocket. Your eyes jump to the word tea, slide to the right, and there it is, six. You did not have to think about it for a moment. For a computer, the receipt is just eight hundred and sixty-four light and dark dots. It does not know where a line begins, or that a six is a number. So how do we teach it to look and answer? We cut the picture into thirty-six small pieces, and treat each of them like a word.

```text
TEA  6
JAM  1
FIG  7
PIE  7
SUM 21
as a picture: 864 dots, cut into 36 pieces
```

## Ask something

![just as your eyes did](images/ask-something.svg)

*just as your eyes did*

Now the question joins them. It stands in the same row as the pieces of the picture, and may look at all of them. What does the tea cost? The question first looks for the pieces with the word tea. Then it looks at what stands on the right in the same line. That is exactly what your eyes did. Nobody has programmed this into it. It has learned it from five thousand receipts with questions and answers. What does the tea cost? Six. What does the pie cost? Seven. What is the total? Twenty-one. How many things are there? Four. All of it is right.

```text
what does the tea cost? 6
what does the pie cost? 7
what is the total? 21
how many things are there? 4
```

## How often is it right?

![it reads the total, and does not add it up](images/how-often-is-it-right.svg)

*it reads the total, and does not add it up*

One receipt could be luck. So we test it with four hundred new ones that it has never seen. With prices, it is right in ninety-nine percent of the cases. With the total as well. When counting the things, it is right one hundred percent of the time. You might ask, does it add up the total? No, it reads it. It stands at the bottom, next to the word sum. That is a small but important difference. If the total on the receipt were wrong, our network would not notice. Even large models are better at reading than at calculating, so check the sums yourself.

```text
price      99%
total      99%
how many   100%
not on it  100%
```

## What is not on it

![it has to be allowed to say no](images/what-is-not-on-it.svg)

*it has to be allowed to say no*

Now we ask for something nasty. What does the egg cost? There is no egg on the receipt. Our network says, it is not on it. Very good! But that is only because it has practised such trick questions. We train a second one that was only ever asked about things that were really there. We put the same question to it. It answers, seven. Without blinking! And it does this every single time. It has never learned that there might be no answer. This is one reason why language models invent things. Nobody has shown them that they may also say, I do not know.

```text
what does the egg cost? it is not on it
a model that was never asked such a thing: 7, and it is wrong in 100% of such cases
```

## A crumpled receipt

![a good photo is half the battle](images/a-crumpled-receipt.svg)

*a good photo is half the battle*

Receipts are not always clean. Some have been in a trouser pocket for a week. We put noise over the picture, more and more of it. With a little, ninety-nine percent of the prices are right. With twice as much, only sixty-seven. With still more, twenty-five. The nasty thing is that it does not say, I cannot read that. It simply gives a number, and it looks just like a right one. You know that from people who do not have their glasses with them, but do not want to admit it. So a good picture is often worth more than a better model.

```text
noise 0.25: price 99%, total 99%
noise 0.5 : price 67%, total 79%
noise 0.8 : price 25%, total 40%
```

## What to remember

![pieces of a picture are words, too](images/what-to-remember.svg)

*pieces of a picture are words, too*

To sum up. A picture is cut into pieces, and each piece is treated like a word. The question stands in the same row, and looks for what it needs. In this way, one and the same network can see and answer. It reads very well, but it does not check the sums. And it only admits that something is missing if it has practised that. If the picture is poor, it guesses, without telling you. Now our network can see. But we have another sense that is just as important. In the next project, it learns to listen.

```text
what does the tea cost? 6
what does the pie cost? 7
what is the total? 21
how many things are there? 4
```

## Everything the demo prints

```text
A receipt
  TEA  6
  JAM  1
  FIG  7
  PIE  7
  SUM 21
  as a picture: 864 dots, cut into 36 pieces

Ask something
  what does the tea cost? 6
  what does the pie cost? 7
  what is the total? 21
  how many things are there? 4

How often is it right
  price      99%
  total      99%
  how many   100%
  not on it  100%

What is not on it
  what does the egg cost? it is not on it
  a model that was never asked such a thing: 7, and it is wrong in 100% of such cases

A crumpled receipt
  noise 0.25: price 99%, total 99%
  noise 0.5 : price 67%, total 79%
  noise 0.8 : price 25%, total 40%
```

[Back to the project](../README.md)
