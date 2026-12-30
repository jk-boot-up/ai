# The Agent Loop: the story

**Six chairs and a folding table, what does that cost? A real model finds it out by itself, step by step, and with a wrong turning or two.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The first day

![four tools, and no instructions about the order](images/the-first-day.svg)

*four tools, and no instructions about the order*

It is the first day in a small shop. The new colleague is a language model. It is friendly, and it speaks well, but it knows nothing about the shop. There are eight articles: lamps, tables, chairs, and a blanket. And there are four tools. One finds the number of an article. One shows the price and the stock. One calculates. And with the last one, it gives the answer to the customer. Eight customers are already waiting. Nobody has told it in which order to use the tools. It has to find that out by itself, just like our seeker in the strange flat.

```text
8 articles, and four tools: find, details, calculate, answer
8 customers with questions
```

## Only talking

![whoever fills in the form has to act](images/only-talking.svg)

*whoever fills in the form has to act*

What do three floor lamps cost together? The model says: I need to find the numbers of the floor lamps, and then calculate the total cost. Let me find them first. That sounds excellent. And then? Nothing. It only talked, and did not touch a single tool. It was like that with all eight customers. You surely know somebody like that, too. So we give it a form. In every round, there are three fields: what are you thinking, which tool are you using, and what goes into it. All of them have to be filled in. So it still may talk, but it cannot get away without acting.

```text
What do 3 floor lamps cost together?
  I need to find the numbers of the floor lamps and then calculate their total cost. Let me find the numbers of the floor lamps first.
only talked, without using a tool: 8 of 8 times
```

## Think, act, look

![after each result: what is still missing?](images/think-act-look.svg)

*after each result: what is still missing?*

Now it works. First, it thinks: I need the number of the lamp. It uses find, and gets number A ten. Then it thinks: now I need the price. It uses details, and reads: forty-nine euros, three in stock. Then it calculates three times forty-nine, and gets a hundred and forty-seven. And at last, it tells the customer. Nobody has told it this order. After every result, it has asked itself: what do I know now, and what is still missing? It is the same loop as with the lost key. Only that the thinking is no longer done by our rules, but by a model.

```text
What do 3 floor lamps cost together?
  thinks: I need to find the numbers of the 3 floor lamps first.
  find floor -> A10 floor lamp
  thinks: I found that there is a floor lamp called A10. Now I need to get the details of this lamp to find out its cost.
  details A10 -> floor lamp: 49 euros, 3 in stock
  thinks: The cost of 3 floor lamps is 49 euros.
  calculate 3 * 49 -> 147
  answer: The total cost for 3 floor lamps is 147 euros.
```

## A longer way

![one helpful sentence, and it finds its way back](images/a-longer-way.svg)

*one helpful sentence, and it finds its way back*

Six wooden chairs and a folding table. What does the new colleague do? They are in a hurry, and simply guess a number. They end up with the lamp. They guess again, and there is no such article. But the tool does not just say no. It says: use find first, to get the number. And then something nice happens. The model thinks: I need to use find. From then on, it does everything properly. The chairs forty-five euros each, the table sixty, together three hundred and thirty. Correct! It took eight tools, where five would have been enough. But it found its own way out of the mess.

```text
I want 6 wooden chairs and one folding table. What does that cost together?
  thinks: I need to find the details of the wooden chairs and the folding table to calculate the total cost.
  details A10 -> floor lamp: 49 euros, 3 in stock
  thinks: I need to find the details of the wooden chairs and the folding table to calculate the total cost.
  details B10 -> there is no article B10. Use find first, to get the number.
  thinks: I need to use the 'find' tool to locate the correct article number for the wooden chairs before proceeding with the details.
  find wooden chairs -> C30 wooden chair
  thinks: I found the correct article number for the wooden chairs. Now I will get the details for the wooden chairs and the folding table to calculate the total cost.
  details C30 -> wooden chair: 45 euros, 12 in stock
  thinks: I have the details for the wooden chair. Now I will get the details for the folding table to calculate the total cost.
  details D10 -> there is no article D10. Use find first, to get the number.
  thinks: I need to use the 'find' tool to locate the correct article number for the folding table before proceeding with the details.
  find folding table -> B21 folding table
  thinks: I found the correct article number for the folding table. Now I will get the details for the folding table to calculate the total cost.
  details B21 -> folding table: 60 euros, 5 in stock
  thinks: I have the details for all items. Now I will calculate the total cost.
  calculate 6 * 45 + 60 -> 330
  answer: The total cost for 6 wooden chairs and 1 folding table is 330 euros.
```

## What the tools say

![say what was wrong, and what to do](images/what-the-tools-say.svg)

*say what was wrong, and what to do*

Let us look at that sentence again, because it is worth gold. There is no article called lamp. Use find first, to get the number. The first part says what was wrong. The second part says what to do. Many programs only say, error four hundred and four. A person already gets annoyed with that, and a model is completely lost. The same with the search. If somebody looks for something bright, it answers: try a single word, such as lamp or table. So when you write a tool for an agent, do not only think of the case where everything works. The mistakes are where it learns.

```text
details lamp -> there is no article lamp. Use find first, to get the number.
find something bright -> nothing found for something bright, try a single word such as lamp or table
```

## How long may it work?

![more time only helps up to a point](images/how-long-may-it-work.svg)

*more time only helps up to a point*

How many rounds do we allow? With three, it solves nothing at all. That is hardly enough for the shortest way. With five, it is four of the eight tasks. With seven, five. With nine, six. And with twelve, it stays at six. So more time does not always help. At some point, whoever has not found the answer yet will not find it later, either. It is useful to know this number. If the limit is too low, you stop good work. If it is too high, you pay for running in circles. Here, nine rounds would be a good choice.

```text
at most 3 rounds: 0 of 8 solved, 2.8 tools on average
at most 5 rounds: 4 of 8 solved, 3.6 tools on average
at most 7 rounds: 5 of 8 solved, 4.1 tools on average
at most 9 rounds: 6 of 8 solved, 4.5 tools on average
at most 12 rounds: 6 of 8 solved, 4.5 tools on average
```

## Where it goes wrong

![wrong, but just as friendly](images/where-it-goes-wrong.svg)

*wrong, but just as friendly*

And the other two? Somebody asks about the garden chair. The model guesses a number, gets the lamp by accident, and says: the floor lamp is available. It did not notice that this was not the question at all. And with the two desk lamps and the blanket, it searches for both at the same time, finds only the blanket, and in the end charges for that twice. Seventy euros, it says, kindly and firmly. It should be eighty-five. That is the uncomfortable part. A wrong answer sounds exactly like a right one. So if money depends on it, somebody has to check.

```text
Do you have the garden chair in stock?
  details A10 -> floor lamp: 49 euros, 3 in stock
  answer: The floor lamp is available at 49 euros with 3 in stock.
What do 2 desk lamps and 1 wool blanket cost together?
  details A10, B10, C10 -> there is no article A10, B10, C10. Use find first, to get the number.
  find desk lamp, wool blanket -> nothing found for desk lamp, wool blanket, try a single word such as lamp or table
  find lamp, wool blanket -> nothing found for lamp, wool blanket, try a single word such as lamp or table
  find table, wool blanket -> nothing found for table, wool blanket, try a single word such as lamp or table
  find wool blanket -> D40 wool blanket
  details D40 -> wool blanket: 35 euros, 6 in stock
  details D40 -> wool blanket: 35 euros, 6 in stock
  details D40 -> wool blanket: 35 euros, 6 in stock
  calculate 2 * 35 + 1 * 0 -> 70
  answer: The total cost of 2 desk lamps and 1 wool blanket is 70 euros.
```

## What to remember

![the loop stays the same, and the model thinks](images/what-to-remember.svg)

*the loop stays the same, and the model thinks*

To sum up. An agent with a language model runs in the same loop as any other: think, act, look. Give it a form, so that it acts, and does not only announce things. Let it write down a thought before each step. Write tools that say what was wrong, and what to do next. Set a limit, but find out first how many steps are needed. And do not trust an answer because it sounds friendly. A small model already manages six of eight tasks in this way. But tomorrow, it will have forgotten all its customers. It could do with a good memory.

```text
I want 6 wooden chairs and one folding table. What does that cost together?
  thinks: I need to find the details of the wooden chairs and the folding table to calculate the total cost.
  details A10 -> floor lamp: 49 euros, 3 in stock
  thinks: I need to find the details of the wooden chairs and the folding table to calculate the total cost.
  details B10 -> there is no article B10. Use find first, to get the number.
  thinks: I need to use the 'find' tool to locate the correct article number for the wooden chairs before proceeding with the details.
  find wooden chairs -> C30 wooden chair
  thinks: I found the correct article number for the wooden chairs. Now I will get the details for the wooden chairs and the folding table to calculate the total cost.
  details C30 -> wooden chair: 45 euros, 12 in stock
  thinks: I have the details for the wooden chair. Now I will get the details for the folding table to calculate the total cost.
  details D10 -> there is no article D10. Use find first, to get the number.
  thinks: I need to use the 'find' tool to locate the correct article number for the folding table before proceeding with the details.
  find folding table -> B21 folding table
  thinks: I found the correct article number for the folding table. Now I will get the details for the folding table to calculate the total cost.
  details B21 -> folding table: 60 euros, 5 in stock
  thinks: I have the details for all items. Now I will calculate the total cost.
  calculate 6 * 45 + 60 -> 330
  answer: The total cost for 6 wooden chairs and 1 folding table is 330 euros.
```

## Everything the demo prints

```text
The first day
  8 articles, and four tools: find, details, calculate, answer
  8 customers with questions

Only talking
  What do 3 floor lamps cost together?
    I need to find the numbers of the floor lamps and then calculate their total cost. Let me find the numbers of the floor lamps first.
  only talked, without using a tool: 8 of 8 times

Think, act, look
  What do 3 floor lamps cost together?
    thinks: I need to find the numbers of the 3 floor lamps first.
    find floor -> A10 floor lamp
    thinks: I found that there is a floor lamp called A10. Now I need to get the details of this lamp to find out its cost.
    details A10 -> floor lamp: 49 euros, 3 in stock
    thinks: The cost of 3 floor lamps is 49 euros.
    calculate 3 * 49 -> 147
    answer: The total cost for 3 floor lamps is 147 euros.

A longer way
  I want 6 wooden chairs and one folding table. What does that cost together?
    thinks: I need to find the details of the wooden chairs and the folding table to calculate the total cost.
    details A10 -> floor lamp: 49 euros, 3 in stock
    thinks: I need to find the details of the wooden chairs and the folding table to calculate the total cost.
    details B10 -> there is no article B10. Use find first, to get the number.
    thinks: I need to use the 'find' tool to locate the correct article number for the wooden chairs before proceeding with the details.
    find wooden chairs -> C30 wooden chair
    thinks: I found the correct article number for the wooden chairs. Now I will get the details for the wooden chairs and the folding table to calculate the total cost.
    details C30 -> wooden chair: 45 euros, 12 in stock
    thinks: I have the details for the wooden chair. Now I will get the details for the folding table to calculate the total cost.
    details D10 -> there is no article D10. Use find first, to get the number.
    thinks: I need to use the 'find' tool to locate the correct article number for the folding table before proceeding with the details.
    find folding table -> B21 folding table
    thinks: I found the correct article number for the folding table. Now I will get the details for the folding table to calculate the total cost.
    details B21 -> folding table: 60 euros, 5 in stock
    thinks: I have the details for all items. Now I will calculate the total cost.
    calculate 6 * 45 + 60 -> 330
    answer: The total cost for 6 wooden chairs and 1 folding table is 330 euros.

Learn from mistakes
  details lamp -> there is no article lamp. Use find first, to get the number.
  find something bright -> nothing found for something bright, try a single word such as lamp or table

How long may it work
  at most 3 rounds: 0 of 8 solved, 2.8 tools on average
  at most 5 rounds: 4 of 8 solved, 3.6 tools on average
  at most 7 rounds: 5 of 8 solved, 4.1 tools on average
  at most 9 rounds: 6 of 8 solved, 4.5 tools on average
  at most 12 rounds: 6 of 8 solved, 4.5 tools on average

Where it goes wrong
  Do you have the garden chair in stock?
    details A10 -> floor lamp: 49 euros, 3 in stock
    answer: The floor lamp is available at 49 euros with 3 in stock.
  What do 2 desk lamps and 1 wool blanket cost together?
    details A10, B10, C10 -> there is no article A10, B10, C10. Use find first, to get the number.
    find desk lamp, wool blanket -> nothing found for desk lamp, wool blanket, try a single word such as lamp or table
    find lamp, wool blanket -> nothing found for lamp, wool blanket, try a single word such as lamp or table
    find table, wool blanket -> nothing found for table, wool blanket, try a single word such as lamp or table
    find wool blanket -> D40 wool blanket
    details D40 -> wool blanket: 35 euros, 6 in stock
    details D40 -> wool blanket: 35 euros, 6 in stock
    details D40 -> wool blanket: 35 euros, 6 in stock
    calculate 2 * 35 + 1 * 0 -> 70
    answer: The total cost of 2 desk lamps and 1 wool blanket is 70 euros.
```

[Back to the project](../README.md)
