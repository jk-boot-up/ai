# Structured Answers: the story

**A model likes to chat. A program wants data: company, date, items, total. How do you bring the two together, and who does the sums?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A letter with numbers

![everybody writes differently, but the table is always the same](images/a-letter-with-numbers.svg)

*everybody writes differently, but the table is always the same*

A letter arrives. Hello, this is Lee's Bikes. You got two tyres for twenty-five euros each, and a bell for eight. That makes fifty-eight euros. You read it, and know at once what matters. But the program that does your accounts wants a table: company, date, items, total. For each kind of invoice, you could write a special program, but every company writes differently. A language model can read all of them. It only has one bad habit. It likes to chat. And a program that expects data cannot do anything with chatting.

```text
Hello, this is Lee's Bikes. On 1 June 2026 you got two tyres for 25 euros each and a bell for 8. That makes 58 euros.
```

## Ask nicely

![friendly words, and the program gets stuck](images/ask-nicely.svg)

*friendly words, and the program gets stuck*

First, we simply ask: please turn this invoice into data. And the model does a good job. But it begins with, here is the invoice, converted. Only then come the data, wrapped up in decoration. For a person, that is friendly. For a program, it is as if somebody had stuck a greeting card into a coin slot. It gets stuck at the very first word. Of our twelve invoices, not one can be used directly. You could cut off the friendly words afterwards. But tomorrow, they will be different ones. We need something that always works.

```text
the answer begins with: Here's the invoice converted into JSON: ```json { "company":
a program says: this is not pure JSON
usable: 0 of 12 invoices
```

## Give it a form

![tidy is not the same as right](images/give-it-a-form.svg)

*tidy is not the same as right*

At a public office, nobody has to guess what to write. You get a form with fields. We give one to the model, too. Company: some text. Total: a number. And so on. The trick is that the model is not only asked to follow it. For each word, everything that does not fit into the form is crossed out beforehand. It cannot chat, even if it wanted to. Now all twelve answers are clean data. And nine of them are completely right! The two tyres and the bell are in there, with the right prices. But three are wrong, and you cannot tell by looking at them, because they are just as tidy.

```text
{"company": "Lee's Bikes", "date": "2026-06-01", "items": [{"name": "tyre", "pieces": 2, "price": 25}, {"name": "bell", "pieces": 1, "price": 8}], "total": 58}
pure data: 12 of 12, everything right: 9 of 12
```

## Check what can be checked

![the total gives the mistake away](images/check-what-can-be-checked.svg)

*the total gives the mistake away*

How do we find the three? A program can check a lot. Is the date a date? And above all, do the items add up to the total? For the tea house, they do not. It wrote: six cups, forty-eight euros. The model took this for the price of a single cup. Then the cups alone would cost two hundred and eighty-eight euros, and the whole invoice says ninety-eight. The check notices that at once. All three wrong ones are found in this way. An invoice brings along its own proof, so to speak. Always look for something like that in your data.

```text
Quick Print, 8 August 2026. 200 flyers, : the items add up to 9750, but the total is 105. The price has to be that of a single piece
Tea House, 17 November 2026: 6 cups 48 e: the items add up to 388, but the total is 98. The price has to be that of a single piece
Green Farm, 2 September 2026. A dozen eg: the items add up to 106.2, but the total is 24.6. The price has to be that of a single piece
```

## Send it back?

![do not ask a poet to do your taxes](images/send-it-back.svg)

*do not ask a poet to do your taxes*

So we send it back, and say what is wrong: the items add up to too much, please correct that. That often works with large models. Our small one tries three times, and still gets all three invoices wrong. It would have to divide forty-eight by six, and calculating is not its strong point. It is like asking a poet to do your taxes. They will try hard, and it will still not be right. And every attempt costs time and money. So before you ask for the third time, ask yourself whether you are asking the right one.

```text
Quick Print, 8 August 2026. 200 flyers, : 3 attempts, still wrong
Tea House, 17 November 2026: 6 cups 48 e: 3 attempts, still wrong
Green Farm, 2 September 2026. A dozen eg: 3 attempts, still wrong
everything right: 9 of 12
```

## Let the program do the sums

![each does what it is good at](images/let-the-program-do-the-sums.svg)

*each does what it is good at*

There is somebody here who can calculate very well, and that is our own program. A price can mean two things: for one piece, or for all of them together. The program simply tries both. Six times forty-eight, plus two times fifty, that is much too much. Forty-eight plus fifty makes ninety-eight, and that is the total! So the prices were meant for all the pieces, and the program divides. Now eleven of the twelve invoices are right, without a single further question to the model. The model reads, because it is good at that. The program calculates, because it is good at that.

```text
the model reads:      6 pieces at 48, 2 pieces at 50
the program divides:  6 pieces at 8, 2 pieces at 25
everything right: 11 of 12
```

## What no check can see

![a proper date, but the wrong one](images/what-no-check-can-see.svg)

*a proper date, but the wrong one*

Eleven are right. And the twelfth? It comes from the printing shop, and it passes every check. The items add up, everything is filled in, and the date is a proper date. Only it is the wrong one! The invoice says the eighth of August, and the data say the first. The model has misread it. No sum in the world would notice that. So a check finds many mistakes, but never all of them. That is why you should compare a few invoices by hand now and then, and count how many are wrong. Only then do you know how far you can trust the whole thing.

```text
Quick Print, 8 August 2026.: every check is passed
the date in the data: 2026-08-01, and on the invoice: 2026-08-08
```

## An invoice that is wrong itself

![whoever wants to please bends the truth](images/an-invoice-that-is-wrong-itself.svg)

*whoever wants to please bends the truth*

One last invoice. Three chairs at forty euros each, total one hundred and fifty euros. Do you notice it? Three times forty is a hundred and twenty. The company has made a mistake. If we send this back to the model, it wants to please us. After two attempts, the total is suddenly one hundred and twenty. Every check is satisfied, but on the paper, there is something else! It has invented a number so that everything fits. That is dangerous. If we only check, and do not send it back, the program says: this does not add up. And then a person has a look. That is exactly right.

```text
Miller Ltd, 5 May 2026. 3 chairs at 40 euros each. Total 150 euros.
sent back: after 2 attempts, the total is suddenly 120
only checked: the items add up to 120, but the total is 150. The price has to be that of a single piece
```

## What to remember

![the model reads, and the program calculates](images/what-to-remember.svg)

*the model reads, and the program calculates*

To sum up. Give the model a form, and every answer becomes clean data. But clean does not mean right. So check whatever can be checked, best of all with a sum that has to come out. Let the model read, and the program calculate. Be careful with sending things back, because the model may bend the data until you are satisfied. And if something does not add up, show it to a person. Now you can ask a model, and use its answers. But it only knows what it has learned. How it finds something in your own documents begins with a question about soup.

```text
the model reads:      6 pieces at 48, 2 pieces at 50
the program divides:  6 pieces at 8, 2 pieces at 25
everything right: 11 of 12
```

## Everything the demo prints

```text
A letter with numbers
  Hello, this is Lee's Bikes. On 1 June 2026 you got two tyres for 25 euros each and a bell for 8. That makes 58 euros.

Ask nicely
  the answer begins with: Here's the invoice converted into JSON: ```json { "company":
  a program says: this is not pure JSON
  usable: 0 of 12 invoices

Give it a form
  {"company": "Lee's Bikes", "date": "2026-06-01", "items": [{"name": "tyre", "pieces": 2, "price": 25}, {"name": "bell", "pieces": 1, "price": 8}], "total": 58}
  pure data: 12 of 12, everything right: 9 of 12

Check it
  Quick Print, 8 August 2026. 200 flyers, : the items add up to 9750, but the total is 105. The price has to be that of a single piece
  Tea House, 17 November 2026: 6 cups 48 e: the items add up to 388, but the total is 98. The price has to be that of a single piece
  Green Farm, 2 September 2026. A dozen eg: the items add up to 106.2, but the total is 24.6. The price has to be that of a single piece

Send it back
  Quick Print, 8 August 2026. 200 flyers, : 3 attempts, still wrong
  Tea House, 17 November 2026: 6 cups 48 e: 3 attempts, still wrong
  Green Farm, 2 September 2026. A dozen eg: 3 attempts, still wrong
  everything right: 9 of 12

Let the program do the sums
  the model reads:      6 pieces at 48, 2 pieces at 50
  the program divides:  6 pieces at 8, 2 pieces at 25
  everything right: 11 of 12

What no check can see
  Quick Print, 8 August 2026.: every check is passed
  the date in the data: 2026-08-01, and on the invoice: 2026-08-08

An invoice that is wrong itself
  Miller Ltd, 5 May 2026. 3 chairs at 40 euros each. Total 150 euros.
  sent back: after 2 attempts, the total is suddenly 120
  only checked: the items add up to 120, but the total is 150. The price has to be that of a single piece
```

[Back to the project](../README.md)
