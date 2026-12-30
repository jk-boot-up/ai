# Tool Protocol: the story

**We have six eggs, says the assistant, although it has never seen the kitchen. Then it gets a plug, and says seven. That is true.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Without a plug

![it has no eyes, and says six all the same](images/without-a-plug.svg)

*it has no eyes, and says six all the same*

A family asks its assistant: how many eggs do we have? We have six eggs, it says. That sounds helpful. But how does it know that? It has no eyes, and no connection to the kitchen. It has simply made up a likely number. In this kitchen, there are seven. Of five everyday questions, it gets only one right, and that is to say good morning. We could now write a tool for eggs into its program. But the kitchen was built by somebody else, and the calendar by yet another person. We do not want to rebuild the assistant for each of them. So we give it a socket.

```text
How many eggs do we have?
  We have 6 eggs.
right: 1 of 5
```

## Plug in the kitchen

![the same assistant, with a plug](images/plug-in-the-kitchen.svg)

*the same assistant, with a plug*

The kitchen is a program of its own. With the library, a tool takes only three lines: its name, a sentence about what it does, and the shelf where it looks. The library does everything else, the greeting, the cards, the numbers on the messages. All that we wrote by hand. Now we plug it in. Kitchen says hello, and brings a tool called in store. Nothing in the assistant had to be changed. We ask about the eggs once more. This time, the model uses the tool, reads seven, and says seven. It can see into the kitchen now.

```text
kitchen says hello, and brings: in_store
How many eggs do we have?
  in_store: eggs -> 7 eggs
  We have 7 eggs.
right: 3 of 5
```

## And the calendar as well

![every plug makes it more capable](images/and-the-calendar-as-well.svg)

*every plug makes it more capable*

Then comes the second plug, the calendar. It has been written by other people, and knows nothing about any kitchen. Now the assistant has two tools. What is on at the weekend, on Saturday? The model goes to the calendar, and not to the kitchen: the birthday of Ida, with eight guests. Nobody has told it that Saturday belongs to the calendar. It read that on the card. And when it is asked to say good morning to the children, it uses neither of them. All five questions are right now. Every new plug makes the assistant more capable, without anybody having to open it up.

```text
calendar says hello, and now there are: in_store, what_is_on
What is on at the weekend, on Saturday?
  what_is_on: Saturday -> birthday of Ida, eight guests
  There is a birthday party for Ida with eight guests.
Say good morning to the children.
  Good morning to the children!
right: 5 of 5
```

## More than tools

![a tool does something, a notice board is only read](images/more-than-tools.svg)

*a tool does something, a notice board is only read*

A server can do more than offer tools. It can also lay out something to read. In this kitchen, there is a note on the door: please buy new eggs when there are fewer than four. That is not a tool, because it does nothing. It is called a resource. The difference is important. A tool may change something in the world, and the model decides when it is used. A resource can only be read, like a notice board. So nothing can go wrong with it. If you build a server, think about it: does somebody have to act here, or is it enough to read?

```text
kitchen://rules: Please buy new eggs when there are fewer than four.
```

## Something goes wrong

![every strange plug is a guest in your house](images/something-goes-wrong.svg)

*every strange plug is a guest in your house*

Somebody asks for butter. The kitchen says: no butter, there are only eggs, milk and flour. That is a good answer, because the model can go on with it. If nothing is filled in at all, the library refuses the call, without our having to do anything. By hand, that was several lines of work. And if the assistant asks for a tool that does not exist, it gets told so. One more thing, and it is important. Whoever plugs in a strange server lets a strange program into the house. Its cards go directly into the head of your model. So only take plugs from people whom you trust.

```text
butter: no butter, there are only eggs, milk, flour
no thing at all: refused
dance: there is no tool dance
```

## What to remember

![built once, and used everywhere](images/what-to-remember.svg)

*built once, and used everywhere*

To sum up. With the library, a tool is a function with a good description, and the rest is done for you. Each server is a program of its own, and the assistant collects their tools when they are plugged in. The model chooses by the cards, no matter where a tool comes from. Besides tools, there are resources, which are only read. And you should only plug in what you trust. With so many tools, an assistant can do quite a lot. But should it really decide everything by itself, even about money? In an office, you would rather have fixed steps, and a person who approves it.

```text
calendar says hello, and now there are: in_store, what_is_on
What is on at the weekend, on Saturday?
  what_is_on: Saturday -> birthday of Ida, eight guests
  There is a birthday party for Ida with eight guests.
Say good morning to the children.
  Good morning to the children!
right: 5 of 5
```

## Everything the demo prints

```text
Without a plug
  How many eggs do we have?
    We have 6 eggs.
  right: 1 of 5

Plug in the kitchen
  kitchen says hello, and brings: in_store
  How many eggs do we have?
    in_store: eggs -> 7 eggs
    We have 7 eggs.
  right: 3 of 5

And the calendar as well
  calendar says hello, and now there are: in_store, what_is_on
  What is on at the weekend, on Saturday?
    what_is_on: Saturday -> birthday of Ida, eight guests
    There is a birthday party for Ida with eight guests.
  Say good morning to the children.
    Good morning to the children!
  right: 5 of 5

More than tools
  kitchen://rules: Please buy new eggs when there are fewer than four.

Something goes wrong
  butter: no butter, there are only eggs, milk, flour
  no thing at all: refused
  dance: there is no tool dance
```

[Back to the project](../README.md)
