# Tool Use with LangChain4j: the story

**A note above a Java method is enough, and the model may ask for it. This time there is a tool for the whole bill, and the total is right.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A note is enough

![only what has a note is open](images/a-note-is-enough.svg)

*only what has a note is open*

In the garden shop, the model may ask for the methods of our Java program. By hand, we wrote a description for each of them, a check, and the call. Now a library takes that off our hands. We write a note above an ordinary method: how many pieces of an article are in the shop. That is all. The library reads the note and the parameters, makes the description for the model, and calls the method when it is asked for. It is almost as if the model could suddenly speak Java. But only the methods with such a note are open to it, and nothing else.

```text
bill: The bill for a shopping list: every line, and the total [lines]
count: How many pieces of an article are in the shop [article]
```

## The parameter without a name

![the model reads your names](images/the-parameter-without-a-name.svg)

*the model reads your names*

At first, there was a funny mistake. The model read that the tool had a parameter called arg zero. What is that supposed to be? An article? A number? It had to guess. Java normally forgets the names of parameters when it compiles, because the computer does not need them. But our reader does! One small setting in the build file, and the names are kept. Then it says: article. And we make the articles a fixed list, as a Java enum. So the model can only choose what really exists. Good names are not only for people any more.

```text
bill: The bill for a shopping list: every line, and the total [lines]
count: How many pieces of an article are in the shop [article]
```

## A tool for the whole bill

![do not ask for care, build a better tool](images/a-tool-for-the-whole-bill.svg)

*do not ask for care, build a better tool*

Do you remember the three rakes and the two wheelbarrows? The model had got both prices from Java, and then named a wrong total. We could now write into the rules: please add up carefully. That would be like telling somebody who cannot swim to swim carefully. We rather build a better tool. It takes a whole shopping list, and returns the bill with the total. The model only has to fill in the list. Three rakes, two wheelbarrows. Java adds up, and the answer is two hundred and thirteen euros fifty. Right! And it has only been asked once.

```text
How many rakes do you have?
  Java: count RAKE -> 12 pieces
  There are 12 rakes in the shop.
Do you have a spade for me?
  Java: count SPADE -> 0 pieces
  I don't have any spades available right now.
What do 14 watering cans cost?
  Java: bill 14 x watering can -> 14 x watering can: 138.60 euros in total
  14 x watering can: 138.60 euros in total.
What do 3 rakes and 2 wheelbarrows cost?
  Java: bill 3 x rake, 2 x wheelbarrow -> 3 x rake, 2 x wheelbarrow: 213.50 euros in total
  The total cost for 3 rakes and 2 wheelbarrows is 213.50 euros.
```

## Think about tasks, not about methods

![few tools, and each for a whole task](images/think-about-tasks-not-about-methods.svg)

*few tools, and each for a whole task*

There is an idea behind this that is worth more than any library. Most people simply give the model all the methods they already have. Get price, get name, get number. And then the model has to put the small pieces together, and that is where it makes its mistakes. Ask yourself instead: what does the customer want? A bill. Is it in stock? So there should be a tool for exactly that. Few tools, each of them for a whole task, with everything difficult on the Java side. Then even a small model on your own computer is enough.

```text
How many rakes do you have?
  Java: count RAKE -> 12 pieces
  There are 12 rakes in the shop.
Do you have a spade for me?
  Java: count SPADE -> 0 pieces
  I don't have any spades available right now.
What do 14 watering cans cost?
  Java: bill 14 x watering can -> 14 x watering can: 138.60 euros in total
  14 x watering can: 138.60 euros in total.
What do 3 rakes and 2 wheelbarrows cost?
  Java: bill 3 x rake, 2 x wheelbarrow -> 3 x rake, 2 x wheelbarrow: 213.50 euros in total
  The total cost for 3 rakes and 2 wheelbarrows is 213.50 euros.
```

## It may not go on for ever

![a limit for rounds, and room for thoughts](images/it-may-not-go-on-for-ever.svg)

*a limit for rounds, and room for thoughts*

Two limits are important. A model could ask again and again, and never come to an end. So we say: four rounds at most, and then the library stops with an error. We even have a test for that, with a pretended model that never stops asking. The other limit is the length of the answer. Our model thinks before it asks, and these thoughts count as well. Once, it brooded for so long over the rakes that nothing was left for the answer. It was simply empty! So leave enough room, and always be prepared for an empty answer.

```text
How many rakes do you have?
  Java: count RAKE -> 12 pieces
  There are 12 rakes in the shop.
Do you have a spade for me?
  Java: count SPADE -> 0 pieces
  I don't have any spades available right now.
What do 14 watering cans cost?
  Java: bill 14 x watering can -> 14 x watering can: 138.60 euros in total
  14 x watering can: 138.60 euros in total.
What do 3 rakes and 2 wheelbarrows cost?
  Java: bill 3 x rake, 2 x wheelbarrow -> 3 x rake, 2 x wheelbarrow: 213.50 euros in total
  The total cost for 3 rakes and 2 wheelbarrows is 213.50 euros.
```

## What you should write down

![write down every wish and every result](images/what-you-should-write-down.svg)

*write down every wish and every result*

Under each answer in our demo, there is a line that says what Java was asked, and what it replied. Keep this habit in real programs. When a customer complains later, it is clear at once who was wrong. Was the right tool called? With the right article? Was the result right, and only the sentence wrong? Without such notes, you can only guess, and blame the model. With them, it takes one minute. And you will find out which tools are never used. Throw those out, because everything that the model has to read costs time and attention.

```text
How many rakes do you have?
  Java: count RAKE -> 12 pieces
  There are 12 rakes in the shop.
Do you have a spade for me?
  Java: count SPADE -> 0 pieces
  I don't have any spades available right now.
What do 14 watering cans cost?
  Java: bill 14 x watering can -> 14 x watering can: 138.60 euros in total
  14 x watering can: 138.60 euros in total.
What do 3 rakes and 2 wheelbarrows cost?
  Java: bill 3 x rake, 2 x wheelbarrow -> 3 x rake, 2 x wheelbarrow: 213.50 euros in total
  The total cost for 3 rakes and 2 wheelbarrows is 213.50 euros.
```

## What to remember

![build tools as if for a new colleague](images/what-to-remember.svg)

*build tools as if for a new colleague*

To sum up. With a library, a note above a Java method makes it a tool. The model reads your names and descriptions, so write them as if for a new colleague. Use fixed lists wherever you can. Think about what the customer wants, and build a few tools for whole tasks, with the arithmetic inside. Set a limit for the rounds, and leave room for thinking. And write down what was asked, and what came back. Then your model becomes an assistant that does not claim things, but looks them up.

```text
bill: The bill for a shopping list: every line, and the total [lines]
count: How many pieces of an article are in the shop [article]
```

## Everything the demo prints

```text
A note above the method
  bill: The bill for a shopping list: every line, and the total [lines]
  count: How many pieces of an article are in the shop [article]

The model asks, and Java answers
  How many rakes do you have?
    Java: count RAKE -> 12 pieces
    There are 12 rakes in the shop.
  Do you have a spade for me?
    Java: count SPADE -> 0 pieces
    I don't have any spades available right now.
  What do 14 watering cans cost?
    Java: bill 14 x watering can -> 14 x watering can: 138.60 euros in total
    14 x watering can: 138.60 euros in total.
  What do 3 rakes and 2 wheelbarrows cost?
    Java: bill 3 x rake, 2 x wheelbarrow -> 3 x rake, 2 x wheelbarrow: 213.50 euros in total
    The total cost for 3 rakes and 2 wheelbarrows is 213.50 euros.
```

[Back to the project](../README.md)
