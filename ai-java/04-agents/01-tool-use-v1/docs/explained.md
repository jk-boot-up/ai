# Tool Use: the story

**The model says that there are no rakes, although twelve are in the shop. Then it may ask a Java method, and suddenly it knows. But it should not add up.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Nobody has looked

![the answer is in your program](images/nobody-has-looked.svg)

*the answer is in your program*

You have a garden shop, and a language model answers the customers. How many rakes do you have? The model says: I do not have any rakes. That is a pity, because there are twelve of them standing behind you. How should it know? It has never been in your storeroom. In the last chapter, we put pages from a handbook in front of it. But the stock changes every hour. It is not on any page, it is in your Java program, and there is already a method for it. So could the model not simply ask this method?

```text
How many rakes do you have?
  I don't have any rakes.
```

## It writes a wish

![the model only asks, and Java does it](images/it-writes-a-wish.svg)

*the model only asks, and Java does it*

A model can only write text. So it writes a wish. With each question, we send along a description of our tools. There is one called count, and it tells how many there are. There is one called price. The model reads the question, and instead of an answer, it writes: please call count, with the article rake. And then it waits. Now it is our turn. Java reads the wish, calls the method, and sends the result back: twelve pieces. Only then does the model write its sentence. There are twelve rakes in the shop. The model has never touched anything. It only asked.

```text
How many rakes do you have?
  Java: count {"article":"rake","pieces":0} -> 12 pieces
  There are 12 rakes in the shop.
Do you have a spade for me?
  Java: count {"article":"spade"} -> 0 pieces
  I don't have any spades in the shop.
What do 14 watering cans cost?
  Java: price {"article":"watering can","pieces":14} -> 138.60 euros
  14 watering cans cost 138.60 euros.
What do 3 rakes and 2 wheelbarrows cost?
  Java: price {"article":"rake","pieces":3} -> 55.50 euros
  Java: price {"article":"wheelbarrow","pieces":2} -> 158.00 euros
  The total cost for 3 rakes and 2 wheelbarrows is 158.00 euros.
```

## First think, then ask

![a little patience makes it reliable](images/first-think-then-ask.svg)

*a little patience makes it reliable*

That did not work at once, by the way. At first, we let the model answer in a hurry. Do you have a spade? Yes, it says, without looking. But the spades are sold out! Another time, it wrote its wish as an ordinary text, and our program did not recognise it. Then we allowed it to think first. It makes some notes for itself, and then decides. Now it asks properly each time. The price for that is time, around ten seconds on a small computer. Larger models hardly need this help. With a small one, it is the difference between useless and useful.

```text
Do you have a spade for me?
  Yes, I have a spade in the shop.
What do 14 watering cans cost?
  {"name": "price", "arguments": {"article": "watering can", "pieces": 14}}
```

## A wish is not a command

![checked like a form on a website](images/a-wish-is-not-a-command.svg)

*checked like a form on a website*

Now look at the other side. The wish comes from outside, just like a form on a website. So do not trust it! At first, the model asked for rakes, in the plural, and our shop only knows the rake. So we give it a fixed list of articles to choose from. And we check every wish, before anything happens. Is the number of pieces missing? Is it a word instead of a number? Less than nothing? Then the method is not called, and the model gets a clear message back. Often it then corrects itself. Java has the last word, always.

```text
a wish without the pieces: error: pieces is missing, or it is not possible
pieces as a word: error: pieces is missing, or it is not possible
an article that does not exist: error: article is missing, or it is not possible
less than nothing: the number of pieces must be at least 1
```

## Please do not add up

![two right numbers, and a wrong total](images/please-do-not-add-up.svg)

*two right numbers, and a wrong total*

Fourteen watering cans: Java says one hundred and thirty-eight euros sixty, and the model passes that on. Right. But now three rakes and two wheelbarrows. The model asks for both prices, and that is clever. It gets fifty-five fifty, and one hundred and fifty-eight. Then it has to add them up. And it says: the total is one hundred and fifty-eight. It has simply forgotten the rakes! Two correct numbers, and still a wrong answer. Whoever believes that gives away fifty-five euros. So even a simple sum is a job for Java. We need a tool that gives the total.

```text
How many rakes do you have?
  Java: count {"article":"rake","pieces":0} -> 12 pieces
  There are 12 rakes in the shop.
Do you have a spade for me?
  Java: count {"article":"spade"} -> 0 pieces
  I don't have any spades in the shop.
What do 14 watering cans cost?
  Java: price {"article":"watering can","pieces":14} -> 138.60 euros
  14 watering cans cost 138.60 euros.
What do 3 rakes and 2 wheelbarrows cost?
  Java: price {"article":"rake","pieces":3} -> 55.50 euros
  Java: price {"article":"wheelbarrow","pieces":2} -> 158.00 euros
  The total cost for 3 rakes and 2 wheelbarrows is 158.00 euros.
```

## Not every sentence needs a tool

![looking is harmless, acting is not](images/not-every-sentence-needs-a-tool.svg)

*looking is harmless, acting is not*

Good morning! What does our helper do with that? It simply greets back, without asking any tool. So it decides by itself whether it needs help. That is practical, but it is also the weak point. In a hurry, it decided wrongly with the spade. So look from time to time at which tools were called, and for which questions. Write it down. And begin with tools that only look something up. If they are called too often, nothing bad happens. As soon as a tool orders, pays, or deletes something, a person should say yes first. We will come to that in this chapter.

```text
Good morning!
  Good morning! How can I assist you today?
```

## What to remember

![the model understands, and Java knows](images/what-to-remember.svg)

*the model understands, and Java knows*

To sum up. A model cannot do anything but write. With tools, it writes down a wish, and your Java program decides and acts. Describe each tool in one clear sentence, and give a fixed list wherever only a few values are possible. Check every wish, as you would check a form. Let a small model think first. And let Java do all the arithmetic, even the simple sum at the end. So everybody does what they are good at. The model understands people, and your program knows the facts. Together, they are a really good shop assistant.

```text
How many rakes do you have?
  Java: count {"article":"rake","pieces":0} -> 12 pieces
  There are 12 rakes in the shop.
Do you have a spade for me?
  Java: count {"article":"spade"} -> 0 pieces
  I don't have any spades in the shop.
What do 14 watering cans cost?
  Java: price {"article":"watering can","pieces":14} -> 138.60 euros
  14 watering cans cost 138.60 euros.
What do 3 rakes and 2 wheelbarrows cost?
  Java: price {"article":"rake","pieces":3} -> 55.50 euros
  Java: price {"article":"wheelbarrow","pieces":2} -> 158.00 euros
  The total cost for 3 rakes and 2 wheelbarrows is 158.00 euros.
```

## Everything the demo prints

```text
Without tools
  How many rakes do you have?
    I don't have any rakes.

In a hurry
  Do you have a spade for me?
    Yes, I have a spade in the shop.
  What do 14 watering cans cost?
    {"name": "price", "arguments": {"article": "watering can", "pieces": 14}}

The model asks, and Java answers
  How many rakes do you have?
    Java: count {"article":"rake","pieces":0} -> 12 pieces
    There are 12 rakes in the shop.
  Do you have a spade for me?
    Java: count {"article":"spade"} -> 0 pieces
    I don't have any spades in the shop.
  What do 14 watering cans cost?
    Java: price {"article":"watering can","pieces":14} -> 138.60 euros
    14 watering cans cost 138.60 euros.
  What do 3 rakes and 2 wheelbarrows cost?
    Java: price {"article":"rake","pieces":3} -> 55.50 euros
    Java: price {"article":"wheelbarrow","pieces":2} -> 158.00 euros
    The total cost for 3 rakes and 2 wheelbarrows is 158.00 euros.

When no tool is needed
  Good morning!
    Good morning! How can I assist you today?

Java checks every wish
  a wish without the pieces: error: pieces is missing, or it is not possible
  pieces as a word: error: pieces is missing, or it is not possible
  an article that does not exist: error: article is missing, or it is not possible
  less than nothing: the number of pieces must be at least 1
```

[Back to the project](../README.md)
