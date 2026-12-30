# Tool Use: the story

**A language model writes wonderfully, and calculates miserably. So give it a calculator. All it takes is one line of text.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Alone

![it writes what a result looks like](images/alone.svg)

*it writes what a result looks like*

What is three hundred and eighty-seven times forty-six? The model answers at once, and in a whole sentence: seventeen thousand four hundred and forty-two. It sounds convincing. But it is wrong. It should be seventeen thousand eight hundred and two. Why? A language model does not calculate. It writes down what a result usually looks like. It is the same with dates. On which day did people first land on the moon? A Thursday, it says. It was a Sunday. Of ten such questions, it gets four right. You would not calculate that in your head, either. You would reach for a calculator.

```text
What is 387 times 46? 387 times 46 is 17,442.
  the truth: 17802
Which day of the week was 1969-07-20? July 20, 1969, was a Thursday.
  the truth: Sunday
right: 3 of 5 calculations, 1 of 5 dates
```

## A line for the tool

![it says what it needs, and somebody hands it over](images/a-line-for-the-tool.svg)

*it says what it needs, and somebody hands it over*

So we give it one. But how can a model that only writes text press a button? It cannot. It writes a line instead. We agree on that beforehand: if you need the calculator, write calculator, a colon, and the sum. Our program reads along. As soon as it finds such a line, it stops the model, works out the sum, and writes the result underneath. Then the model may go on. It reads the result as if it had always been there, and says, seventeen thousand eight hundred and two. It is like a surgeon who holds out a hand and says, scissors. Somebody else puts them there.

```text
What is 387 times 46?
CALCULATOR: 387 * 46
RESULT: 17802
The result of 387 multiplied by 46 is 17802.
```

## The calendar

![every tool is text in, and text out](images/the-calendar.svg)

*every tool is text in, and text out*

The calendar works in just the same way. The model writes calendar, and the date of the moon landing. The program looks it up, and writes: Sunday. And the model says, Sunday. For the program, a tool is nothing but a small function: text goes in, and text comes out. So you can add as many as you like. The weather, the prices in your shop, the room temperature. The model does not have to be trained again for that. You only write one more line into the rules, saying what the tool is called, and how to use it. That is how a text machine gets hands and eyes.

```text
Which day of the week was 1969-07-20?
CALENDAR: 1969-07-20
RESULT: Sunday
Sunday
```

## Ten questions

![understanding is its part, calculating is not](images/ten-questions.svg)

*understanding is its part, calculating is not*

We ask all ten questions again, with the same model, and not a single number in it has changed. But now it has the two tools. Ten of ten are right, all the calculations and all the dates. Before, it was four. So the model has not become any cleverer. It has only learned to know its limits. It no longer guesses, but asks. What it does itself is the part that it is really good at. It understands the question, picks the right tool, and turns, how many minutes are there in thirty-seven hours, into a sum. A calculator could never do that.

```text
alone:      4 of 10
with tools: 10 of 10, namely 5 of 5 calculations and 5 of 5 dates
```

## Do not trust the line

![strict with the line, and friendly with the answer](images/do-not-trust-the-line.svg)

*strict with the line, and friendly with the answer*

Now for a warning. The line comes from a model, and a model can write anything. What if it says: delete all my files? Many people take a shortcut here, and simply run whatever the line says as a program. Never do that! Our calculator knows numbers, brackets, and the four kinds of sums. Everything else is refused. It also says why, and what a correct line looks like. If somebody writes, next Friday, the calendar answers: write the date like this. With such an answer, the model can correct itself. So be strict with what comes in, and friendly in how you say it.

```text
found in a chat: None
CALCULATOR: 3 + -> this does not work: write it like 3 * (4 + 5)
CALCULATOR: delete('all my files') -> this does not work: only numbers and + - * / are allowed
CALENDAR: next Friday -> this does not work: write the date like 2031-05-17
```

## What to remember

![the model asks, and the program acts](images/what-to-remember.svg)

*the model asks, and the program acts*

To sum up. A language model cannot calculate reliably, but it can ask. Agree on a line that it writes when it needs a tool. Your program finds the line, runs the tool, and puts the result into the conversation. The model reads it, and goes on. It decides what is needed, and the program does it. Allow only what you know, and explain what was wrong. And set a limit, so that it does not go on for ever. In the next version, you no longer have to look for the line yourself. The model fills in a card, and we will see how much depends on how the card is written.

```text
What is 387 times 46?
CALCULATOR: 387 * 46
RESULT: 17802
The result of 387 multiplied by 46 is 17802.
```

## Everything the demo prints

```text
Alone
  What is 387 times 46? 387 times 46 is 17,442.
    the truth: 17802
  Which day of the week was 1969-07-20? July 20, 1969, was a Thursday.
    the truth: Sunday
  right: 3 of 5 calculations, 1 of 5 dates

A line for the tool
  What is 387 times 46?
  CALCULATOR: 387 * 46
  RESULT: 17802
  The result of 387 multiplied by 46 is 17802.

The calendar
  Which day of the week was 1969-07-20?
  CALENDAR: 1969-07-20
  RESULT: Sunday
  Sunday

Ten questions
  alone:      4 of 10
  with tools: 10 of 10, namely 5 of 5 calculations and 5 of 5 dates

Do not trust the line
  found in a chat: None
  CALCULATOR: 3 + -> this does not work: write it like 3 * (4 + 5)
  CALCULATOR: delete('all my files') -> this does not work: only numbers and + - * / are allowed
  CALENDAR: next Friday -> this does not work: write the date like 2031-05-17
```

[Back to the project](../README.md)
