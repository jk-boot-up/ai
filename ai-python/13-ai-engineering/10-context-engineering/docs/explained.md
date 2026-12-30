# Context Engineering: the story

**A model can only work with what lies on its desk. If something is missing, it guesses. And if something wrong lies there, it believes that.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## An empty desk

![an empty desk, and so it has to guess](images/an-empty-desk.svg)

*an empty desk, and so it has to guess*

Imagine somebody who starts working in a large office today. You ask them: in which room do I find the person who looks after parking? Their desk is empty. There is no list, and nobody has told them anything. What should they say? An honest person would say, I do not know. Our model has been told to answer only with a number. So it says: one. We ask for twelve rooms, and not one is right. That is not the fault of the model. It only knows what it has learned, and what lies on its desk. This office was in none of its books. So everything depends on what we put there.

```text
in which room is the person who looks after parking? 1
right: 0 of 12
```

## A mountain of paper

![all right, but expensive](images/a-mountain-of-paper.svg)

*all right, but expensive*

All right, then we put everything there. Twenty-four cards, one for each person, with name, task and room. Now all twelve answers are right! So should we always put everything there? Look at the price. For each question, the model reads more than five hundred pieces of words, although only a single card matters. With twenty-four people, you hardly notice that. With twenty-four thousand, it would no longer fit onto any desk. And when texts get very long, models tend to overlook something, above all in the middle. That happens to people as well, when they get a hundred pages in the morning.

```text
24 cards, for example: Emma Falk looks after parking. Room 162. They are friendly and like to help.
right: 12 of 12, 558 pieces read for each question
```

## Only what is needed

![a jumper just in case, but not the whole wardrobe](images/only-what-is-needed.svg)

*a jumper just in case, but not the whole wardrobe*

So we tidy up. Before we ask the model, a search by meaning looks for the three cards that fit best. Only these are put on the desk. All twelve answers are still right, but now only a hundred and ten pieces have to be read, a fifth of what it was before. It is quicker and cheaper, and nothing gets lost in the pile. Why three cards, and not one? Because the search is wrong now and then. The two others are a safety net. It is like packing a suitcase. You take what you need, and a jumper just in case. But not the whole wardrobe.

```text
right: 12 of 12, 110 pieces read for each question
```

## One wrong card

![do not warn, but take it away](images/one-wrong-card.svg)

*do not warn, but take it away*

Now a small accident. An old card has been left lying on the desk. It has the same name on it, and the same task, but a different room, and it says: this card is from last year. The right card is there, too. What does our model do? It takes the old one. Every time! From twelve right answers, we fall to zero. Then we write into the rules: cards from last year are wrong, ignore them. That helps in one single case. So asking is not enough. If the program sorts out the old card beforehand, all twelve are right again. What is not on the desk cannot confuse anybody.

```text
an old card lies on top: Emma Falk looks after parking. Room 362. This card is from last year.
right: 0 of 12
with a warning in the rules: 1 of 12
the program sorts out the old card before: 12 of 12
```

## A long conversation

![a cut in the wrong place can be dangerous](images/a-long-conversation.svg)

*a cut in the wrong place can be dangerous*

A conversation is also something that lies on the desk, and it gets longer and longer. A mother orders a cake. At the very beginning, she says: no nuts, please, my son is allergic. Then they talk about bread, parking and opening hours. At the end, she asks whether hazelnuts or raspberries would look nicer. To save room, we have only kept the end of the conversation. The model recommends hazelnuts! With the whole conversation, it says raspberries. So we have it write short notes, with fixed fields: how many people, for when, what must not be in it. With these notes, it says raspberries again, with only half as much to read.

```text
everything, 263 pieces: I suggest fresh raspberries because they are healthier and more natural for a birthday cake.
only the end, 107 pieces: I suggest roasted hazelnuts because they add a rich, nutty flavor that complements the cake's warmth and depth.
the end and notes, 134 pieces: I suggest fresh raspberries because they add a natural, vibrant flavor and texture that complements the cake nicely.
free notes: The baker needs to know the customer's dietary restrictions, the number of people, the delivery date, payment options, and the shop's operating hours and parking policy.
notes in fields: {"people": 8, "ready_on": "Friday", "must_not_contain": ["nuts"]}
```

## What to remember

![tidy the desk before you ask](images/what-to-remember.svg)

*tidy the desk before you ask*

To sum up. A model only knows what lies on its desk. Put there what it needs, and a small safety net. Leave out everything else, because it costs money and gets in the way. Take away outdated things yourself, and do not rely on a warning. And if a conversation gets long, make notes with fixed fields, above all about what must never be forgotten. Whenever a model gives a silly answer, first look at what it had in front of it. Very often, the mistake lies there. But how do you know whether a change has really helped? You need an exam, and somebody who marks it.

```text
an old card lies on top: Emma Falk looks after parking. Room 362. This card is from last year.
right: 0 of 12
with a warning in the rules: 1 of 12
the program sorts out the old card before: 12 of 12
```

## Everything the demo prints

```text
An empty desk
  in which room is the person who looks after parking? 1
  right: 0 of 12

A mountain of paper
  24 cards, for example: Emma Falk looks after parking. Room 162. They are friendly and like to help.
  right: 12 of 12, 558 pieces read for each question

Only what is needed
  right: 12 of 12, 110 pieces read for each question

One wrong card
  an old card lies on top: Emma Falk looks after parking. Room 362. This card is from last year.
  right: 0 of 12
  with a warning in the rules: 1 of 12
  the program sorts out the old card before: 12 of 12

A long conversation
  everything, 263 pieces: I suggest fresh raspberries because they are healthier and more natural for a birthday cake.
  only the end, 107 pieces: I suggest roasted hazelnuts because they add a rich, nutty flavor that complements the cake's warmth and depth.
  the end and notes, 134 pieces: I suggest fresh raspberries because they add a natural, vibrant flavor and texture that complements the cake nicely.
  free notes: The baker needs to know the customer's dietary restrictions, the number of people, the delivery date, payment options, and the shop's operating hours and parking policy.
  notes in fields: {"people": 8, "ready_on": "Friday", "must_not_contain": ["nuts"]}
```

[Back to the project](../README.md)
