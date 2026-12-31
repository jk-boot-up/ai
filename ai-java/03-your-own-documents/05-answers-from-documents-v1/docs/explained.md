# Answers from Documents: the story

**Without the handbook, the model invents 28 days of holiday. With the right page in front of it, it says 27, and where that is written.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A confident stranger

![it answers, although it cannot know](images/a-confident-stranger.svg)

*it answers, although it cannot know*

A new colleague asks: how many days of holiday do I get? We pass the question on to a language model. It says: you are entitled to twenty-eight days. That sounds like an official letter! Only, it is wrong. In this company, it is twenty-seven. The model has never seen our handbook. And may I bring my dog? Yes, it says, if it is properly trained. That is made up as well. Imagine that somebody plans a trip with this one extra day. The model is not malicious. It is a confident stranger, whom nobody has shown the rules.

```text
How many days of holiday do I get?
  You are entitled to 28 days of holiday per year.
Can I bring my dog?
  Yes, you may bring your dog to the workplace, provided it is properly trained and follows the company's policies.
```

## First look it up

![the right page, without a single common word](images/first-look-it-up.svg)

*the right page, without a single common word*

What would a good colleague do? Look it up first, and then answer. So we build exactly that. The handbook has seven pages, and each one gets its place on the map of meanings. When a question comes, we look for the two nearest pages. For the holidays, page three is clearly in front. And then something nice happens. Somebody writes: I feel terrible today. There is no such sentence in the handbook, and not even the word terrible. But the nearest page is the one about illness. This is where the search by meaning from the beginning of this chapter pays off.

```text
How many days of holiday do I get?             page 3 0.81, page 8 0.34
Can I bring my dog?                            page 20 0.38, page 5 0.17
I feel terrible today. What do I have to do?   page 5 0.43, page 3 0.11
How much may a hotel cost?                     page 11 0.41, page 17 0.28
My phone is gone!                              page 14 0.40, page 5 0.20
Does the company pay for my gym?               page 17 0.31, page 11 0.26
```

## The page on the table

![an exam with an open book](images/the-page-on-the-table.svg)

*an exam with an open book*

Now comes the trick, and it is surprisingly simple. We put the pages into the prompt. You answer questions of the staff. Use only the pages below. And under that is the page, with its number and its text. After that comes the question. So the model does not have to remember anything. It only has to read, and that is something it is really good at. It is like an exam with an open book. Nothing about the model has been changed, and nothing has been trained. The knowledge comes along with each question.

```text
You answer questions of the staff. Use only the pages below, and answer in one short sentence.
If the answer is not on these pages, write exactly: The handbook says nothing about that.

Page 20, Dogs: Dogs are welcome on the ground floor, if all colleagues in the room agree.
```

## Twenty-seven, on page three

![an answer that can be checked](images/twenty-seven-on-page-three.svg)

*an answer that can be checked*

We ask again. How many days of holiday? Twenty-seven, and twenty-five in the first year. Right! May I bring my dog? Yes, on the ground floor, if all colleagues in the room agree. Also right, and this time it is our own rule. My phone is gone! Tell the help desk at once, with the correct number. And for each answer, we show which pages were read. That is worth a lot. Whoever has doubts opens page three and reads it. An answer with a source can be checked. An answer without one has to be believed.

```text
How many days of holiday do I get?
  Everybody has 27 days of holiday a year. In the first year, it is 25. (read: page 3, page 8)
Can I bring my dog?
  Yes, you can bring your dog on the ground floor if all colleagues in the room agree. (read: page 20)
I feel terrible today. What do I have to do?
  Call the office before nine o'clock. A note from the doctor is needed from the third day on. (read: page 5)
How much may a hotel cost?
  A hotel may cost up to 120 euros a night. (read: page 11, page 17)
My phone is gone!
  Tell the help desk at once, on number 4455. (read: page 14, page 5)
Does the company pay for my gym?
  The handbook says nothing about that. (read: page 17, page 11)
```

## The handbook says nothing about that

![a good assistant is allowed to say no](images/the-handbook-says-nothing-about-that.svg)

*a good assistant is allowed to say no*

And now the most important question. Does the company pay for my gym? There is nothing about it in the handbook. The search still brings two pages, about bicycles and about trips, because it always brings something. A careless assistant would now make a gym out of the bicycle. But we have given it a way out. If the answer is not on these pages, write exactly: the handbook says nothing about that. And that is what it does. Such a sentence is part of every good prompt. A model that may not say no has to invent something.

```text
How many days of holiday do I get?
  Everybody has 27 days of holiday a year. In the first year, it is 25. (read: page 3, page 8)
Can I bring my dog?
  Yes, you can bring your dog on the ground floor if all colleagues in the room agree. (read: page 20)
I feel terrible today. What do I have to do?
  Call the office before nine o'clock. A note from the doctor is needed from the third day on. (read: page 5)
How much may a hotel cost?
  A hotel may cost up to 120 euros a night. (read: page 11, page 17)
My phone is gone!
  Tell the help desk at once, on number 4455. (read: page 14, page 5)
Does the company pay for my gym?
  The handbook says nothing about that. (read: page 17, page 11)
```

## Who made the mistake?

![look at the pages first](images/who-made-the-mistake.svg)

*look at the pages first*

Sooner or later, an answer will be wrong. Then do not change the prompt at once. First ask: was the right page found? If it is missing, the model had no chance, and you have to improve the search. If the page was there, and the answer is still wrong, then it was the model. This one question saves you days of work. That is why our search can be called on its own, and shows how near each page is. By the way, in practice, it is usually the search. The model gets the blame, because it is the one who speaks.

```text
How many days of holiday do I get?             page 3 0.81, page 8 0.34
Can I bring my dog?                            page 20 0.38, page 5 0.17
I feel terrible today. What do I have to do?   page 5 0.43, page 3 0.11
How much may a hotel cost?                     page 11 0.41, page 17 0.28
My phone is gone!                              page 14 0.40, page 5 0.20
Does the company pay for my gym?               page 17 0.31, page 11 0.26
```

## What to remember

![look it up first, then answer](images/what-to-remember.svg)

*look it up first, then answer*

To sum up. A language model does not know your documents, and will not tell you so. So look up first, and then answer. Put the pages on the map of meanings once. For each question, take the nearest ones, and place them in front of the model, with the rule to use nothing else. Allow it to say that nothing is written about it. Show the page along with the answer. If something is wrong, look at the search first. And if a rule changes tomorrow, you just replace the page. Nothing has to be trained again.

```text
You answer questions of the staff. Use only the pages below, and answer in one short sentence.
If the answer is not on these pages, write exactly: The handbook says nothing about that.

Page 20, Dogs: Dogs are welcome on the ground floor, if all colleagues in the room agree.
```

## Everything the demo prints

```text
Without the handbook
  How many days of holiday do I get?
    You are entitled to 28 days of holiday per year.
  Can I bring my dog?
    Yes, you may bring your dog to the workplace, provided it is properly trained and follows the company's policies.

Looking it up
  How many days of holiday do I get?             page 3 0.81, page 8 0.34
  Can I bring my dog?                            page 20 0.38, page 5 0.17
  I feel terrible today. What do I have to do?   page 5 0.43, page 3 0.11
  How much may a hotel cost?                     page 11 0.41, page 17 0.28
  My phone is gone!                              page 14 0.40, page 5 0.20
  Does the company pay for my gym?               page 17 0.31, page 11 0.26

What the model gets to read
  You answer questions of the staff. Use only the pages below, and answer in one short sentence.
  If the answer is not on these pages, write exactly: The handbook says nothing about that.
  
  Page 20, Dogs: Dogs are welcome on the ground floor, if all colleagues in the room agree.

With the handbook
  How many days of holiday do I get?
    Everybody has 27 days of holiday a year. In the first year, it is 25. (read: page 3, page 8)
  Can I bring my dog?
    Yes, you can bring your dog on the ground floor if all colleagues in the room agree. (read: page 20)
  I feel terrible today. What do I have to do?
    Call the office before nine o'clock. A note from the doctor is needed from the third day on. (read: page 5)
  How much may a hotel cost?
    A hotel may cost up to 120 euros a night. (read: page 11, page 17)
  My phone is gone!
    Tell the help desk at once, on number 4455. (read: page 14, page 5)
  Does the company pay for my gym?
    The handbook says nothing about that. (read: page 17, page 11)
```

[Back to the project](../README.md)
