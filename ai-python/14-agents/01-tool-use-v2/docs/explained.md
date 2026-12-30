# Tool Use: the story

**The model picks a card, fills it in, and hands it over. With good cards, it is always right. With bad ones, it gropes in the dark.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A card for each tool

![what the tool does, and what it needs](images/a-card-for-each-tool.svg)

*what the tool does, and what it needs*

You have a new colleague who is very willing, but sits in a room without windows. They can only reach the outside world with cards. On each card, there is a tool. One calculates with two numbers. One says which day of the week a date is. And one says which date it is some days later. Below that, there are fields: a number, a sign, another number. We do not write these cards by hand. The program reads them off the functions themselves, from the name, the description, and the notes in the code. So the card always fits the tool.

```text
calculate: Calculates with two numbers. The sign is one of + - * /
  needs first (number), sign (string), second (number)
weekday: Says which day of the week a date is. The date looks like 2031-05-17.
  needs day (string)
date_after: Says which date it is some days after a given date. The date looks like 2031-05-17.
  needs day (string), days (integer)
```

## It fills in the card

![an order form instead of a napkin](images/it-fills-in-the-card.svg)

*an order form instead of a napkin*

My parcel was sent on the twenty-fifth of February, and takes nine days. When will it arrive? Nobody has mentioned a tool. But the model takes the third card, and fills it in: the date, and the number nine. The program works it out: the sixth of March. And the model turns it into a friendly sentence. By hand, we had to look for a line in the text, and hope that it was written properly. Now a form comes back, neatly divided into fields. Today's models have practised that in their training. It is like the difference between a note on a napkin, and an order form.

```text
What is 387 times 46?
  calculate {"first": 387, "second": 46, "sign": "*"} -> 17802
  The result of 387 multiplied by 46 is 17802.
My parcel was sent on 2027-02-25 and takes 9 days. On which date does it arrive?
  date_after {"day": "2027-02-25", "days": 9} -> 2027-03-06
  The parcel will arrive on 2027-03-06.
```

## No tool at all

![not everything is a nail](images/no-tool-at-all.svg)

*not everything is a nail*

What is the opposite of cold? For that, nobody needs a calculator. Does our model notice? Yes, it leaves all the cards on the table, and answers by itself. The answer is a bit long-winded, but it says warm. That sounds like a small thing, but it is not. Imagine somebody who has just got a new hammer, and now treats everything like a nail. Each needless call costs time, and perhaps money. So whoever tests an assistant with tools should also ask questions for which no tool is needed. We have three of those among our eleven, and it gets all three right.

```text
What is the opposite of cold?
  no tool: The opposite of cold is not a numerical value, but rather a concept. In some contexts, the opposite of cold could be warm. However, this depends on the specific context or field of study.
```

## Check what was filled in

![first check, and only then run](images/check-what-was-filled-in.svg)

*first check, and only then run*

The form is tidy, but is the content right, too? The field for the date might say, the ninth of March. That is a date for you and me, but not for our function. Or a field stays empty. Or the model invents a tool that does not exist, a weather service, for example. So before we run anything, we check it. And as before, we do not just say no. We say which field is missing, or which tools there really are. This text goes back to the model, and it can try again. A good shop assistant would do the same: we do not have that one, but we have these three.

```text
weekday with the ninth of March -> this does not work: ValueError Invalid isoformat string: 'the ninth of March'
weekday without a day -> missing: day
weather -> there is no tool weather, only calculate, weekday, date_after
```

## Good cards and bad cards

![the same tools, with different words on them](images/good-cards-and-bad-cards.svg)

*the same tools, with different words on them*

Now an experiment. We take the same tools and the same model, and change only the text on the cards. The names are now tool A, tool B and tool C, and for each of them it says: a useful tool. That is about what many programmers write in a hurry. What happens? With the good cards, the choice was right eleven times out of eleven. With the bad ones, it is four. And instead of eight right answers, there are two. Nothing is broken. The model is simply groping in the dark, because it sees nothing but the card. These few words are the most important lines in the whole program.

```text
good cards: the right choice 11 of 11 times, right answers 8 of 8
bad cards: the right choice 4 of 11 times, right answers 2 of 8
```

## What to remember

![write each card as if for a new colleague](images/what-to-remember.svg)

*write each card as if for a new colleague*

To sum up. A tool is an ordinary function with a card. On the card, it says what the tool does, and what it needs. The model decides whether it needs one, and which, and fills in the form. Your program checks it, runs it, and gives back the result, or a helpful complaint. Take your time over the words on the card, and write them as if for a new colleague. And test questions that need no tool as well. So far, one tool was enough each time. But often, one step only leads to the next. For that, we need a loop, and this is how a tool user becomes an agent.

```text
good cards: the right choice 11 of 11 times, right answers 8 of 8
bad cards: the right choice 4 of 11 times, right answers 2 of 8
```

## Everything the demo prints

```text
A card for each tool
  calculate: Calculates with two numbers. The sign is one of + - * /
    needs first (number), sign (string), second (number)
  weekday: Says which day of the week a date is. The date looks like 2031-05-17.
    needs day (string)
  date_after: Says which date it is some days after a given date. The date looks like 2031-05-17.
    needs day (string), days (integer)

The model fills in the card
  What is 387 times 46?
    calculate {"first": 387, "second": 46, "sign": "*"} -> 17802
    The result of 387 multiplied by 46 is 17802.
  My parcel was sent on 2027-02-25 and takes 9 days. On which date does it arrive?
    date_after {"day": "2027-02-25", "days": 9} -> 2027-03-06
    The parcel will arrive on 2027-03-06.

No tool at all
  What is the opposite of cold?
    no tool: The opposite of cold is not a numerical value, but rather a concept. In some contexts, the opposite of cold could be warm. However, this depends on the specific context or field of study.

Check what was filled in
  weekday with the ninth of March -> this does not work: ValueError Invalid isoformat string: 'the ninth of March'
  weekday without a day -> missing: day
  weather -> there is no tool weather, only calculate, weekday, date_after

Good cards and bad cards
  good cards: the right choice 11 of 11 times, right answers 8 of 8
  bad cards: the right choice 4 of 11 times, right answers 2 of 8
```

[Back to the project](../README.md)
