# Structured Answers: the story

**An invoice arrives as a friendly mail. The model fills in a form, Java makes a record of it, and then Java does not believe a word.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## An invoice in a friendly mail

![people write text, programs need fields](images/an-invoice-in-a-friendly-mail.svg)

*people write text, programs need fields*

You have a small workshop, and invoices arrive as mails. Hello, thank you for your order. You get three wooden chairs for forty-five fifty each, and one table for two hundred and ten. Please pay three hundred and forty-six fifty. A person understands this at once. But your bookkeeping program wants fields. Seller, date, items, prices, total. Until now, somebody types this in every evening. Every seller writes a little differently, so a fixed pattern soon fails. Could a language model do the typing?

```text
Hello! Thank you for your order of 12 March 2026. You get 3 wooden chairs for 45.50 each
and 1 table for 210.00. Please pay 346.50 to us, the Oak Workshop.
```

## Asking nicely

![pretty, but useless for a program](images/asking-nicely.svg)

*pretty, but useless for a program*

We simply ask. Read the invoice out of the mail. And we get: sure! Here is the invoice from the workshop. Then a line, bold headings, and a list with the chairs. Everything is right, and for a person it even looks pretty. But our program can do nothing with it. Where does the price begin? And look closely: the model has written dollars. There was no currency in the mail at all. Tomorrow, with the next mail, it will look a little different again. We do not want a nice letter. We want a form that has been filled in.

```text
Sure! Here's the invoice from the Oak Workshop:
---
**Invoice for Order Date: 12 March 2026**  
**Items Purchased:**  
- 3 Wooden Chairs @ $45.50 each  
- 1 Table @ $210.00  
```

## A form to fill in

![it can only write what fits the form](images/a-form-to-fill-in.svg)

*it can only write what fits the form*

So we give it a form. It says: there is a seller, and that is a text. There is a list of items, each with a name, a whole number, and a price. And there is a total. This is called a schema. Now something clever happens. At each step, the model may only choose word pieces that fit the form. Where a number belongs, it cannot write a word, even if it wanted to. Out comes clean JSON, every time. Java makes a record of it in one line, and the three chairs are now three real objects. That was the hard part, wasn't it?

```text
Oak Workshop, 2026-03-12, total 346.50
  3 x Wooden Chair at 45.50
  1 x Table at 210.00
```

## Java does not believe a word

![a sum is quickly checked](images/java-does-not-believe-a-word.svg)

*a sum is quickly checked*

No, the hard part comes now. Two more mails arrive. We let Java check each invoice. Do the items really add up to the total? Is the price somewhere in the mail? The workshop is fine, and goes into the books. At the bakery, the rolls and the bread make twenty-four eighty. But the total says twenty-eight forty. Who is wrong here? This time it is not the model! The bakery itself has swapped two digits. The model has read it correctly, and the check has saved you some money. A person will write to the bakery.

```text
Oak Workshop  goes into the books
Bakery        to a person: the items make 24.80, but the total says 28.40
Green Thumb   to a person: the year 2026 is not in the text, the items make 94.80, but the total says 39.50
```

## Invented, and in perfect form

![the right shape, and the wrong content](images/invented-and-in-perfect-form.svg)

*the right shape, and the wrong content*

The third mail comes from the garden shop. Five bags of soil, and no date anywhere. What does the model do? It writes: the thirty-first of January. Where does it get that from? From us! In the instructions, we had shown what a date looks like, with exactly this example. It simply copied it. And because it was in full swing, it added seven more bags of soil. Everything is in perfect form. No program would complain. If you only look at the shape, then you now pay for twelve bags.

```text
Bakery, 2026-04-02, total 28.40
  20 x rolls at 0.60
  4 x loaves of bread at 3.20
Green Thumb, 2026-01-31, total 39.50
  5 x soil at 7.90
  7 x soil at 7.90
```

## Two questions catch it

![the model reads, and Java calculates](images/two-questions-catch-it.svg)

*the model reads, and Java calculates*

But our checks have noticed it, twice. The year is not in the text at all. And the items make ninety-four eighty, although the total says thirty-nine fifty. So this invoice also goes to a person. Notice how simple these checks are. No artificial intelligence, only a little addition, and a search in the text. Is what you claim written there? That is one of the most useful questions that you can ask a model. And money is calculated by Java, with exact decimal numbers. Never let a language model do sums if a computer is standing right next to it.

```text
Oak Workshop  goes into the books
Bakery        to a person: the items make 24.80, but the total says 28.40
Green Thumb   to a person: the year 2026 is not in the text, the items make 94.80, but the total says 39.50
```

## What to remember

![the shape is guaranteed, the truth is not](images/what-to-remember.svg)

*the shape is guaranteed, the truth is not*

To sum up. For a program, you need fields and not chat. Give the model a form, and it can only write what fits. Java turns that into a record. Allow a field to stay empty, or something will be invented for it. Put no example values into your instructions, because they like to come back. And then check. Does the sum match, and is it written in the text? What fails goes to a person. The form takes care of the shape. For the truth, you have to take care yourself.

```text
Oak Workshop, 2026-03-12, total 346.50
  3 x Wooden Chair at 45.50
  1 x Table at 210.00
```

## Everything the demo prints

```text
The mail
  Hello! Thank you for your order of 12 March 2026. You get 3 wooden chairs for 45.50 each
  and 1 table for 210.00. Please pay 346.50 to us, the Oak Workshop.

Just asking
  Sure! Here's the invoice from the Oak Workshop:
  ---
  **Invoice for Order Date: 12 March 2026**  
  **Items Purchased:**  
  - 3 Wooden Chairs @ $45.50 each  
  - 1 Table @ $210.00  

With a form
  Oak Workshop, 2026-03-12, total 346.50
    3 x Wooden Chair at 45.50
    1 x Table at 210.00

Checking
  Oak Workshop  goes into the books
  Bakery        to a person: the items make 24.80, but the total says 28.40
  Green Thumb   to a person: the year 2026 is not in the text, the items make 94.80, but the total says 39.50

The other two
  Bakery, 2026-04-02, total 28.40
    20 x rolls at 0.60
    4 x loaves of bread at 3.20
  Green Thumb, 2026-01-31, total 39.50
    5 x soil at 7.90
    7 x soil at 7.90
```

[Back to the project](../README.md)
