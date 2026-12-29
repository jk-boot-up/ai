# Python Basics: the story

**A small shop's sales: lines of text become data, and data becomes an answer.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## What brings in the most money?

![six lines of text, and one question](images/what-brings-in-the-most-money.svg)

*six lines of text, and one question*

Imagine a small shop on a busy morning. For each sale, the till writes a line of text: the item, how many were sold, and the price of one. For example: apple, three, fifty cents. By noon there are six lines. The owner asks a simple question: which item brings in the most money? A person could work it out with a pencil. We want a program to do it, for six lines or for six million.

```text
apple, 3, 0.50
bread, 1, 2.00
apple, 2, 0.50
milk, two, 1.20
bread, 2, 2.00
Milk, 1, 1.20
```

## Text becomes data

![in goes text, out comes data](images/text-becomes-data.svg)

*in goes text, out comes data*

The first problem is that a computer cannot calculate with text. For the computer, the line about the apples is only a row of letters. So we write a function. A function is a small machine with a name: something goes in, and something else comes out. Into this one goes a line of text. It cuts the line at the commas, and out comes a sale with three parts: the item is apple, the count is three, and the price is fifty cents. Now the computer can multiply. Three times fifty is one hundred and fifty cents.

```text
the text: 'apple, 3, 0.50'
the sale: item 'apple', count 3, price 50 cents
its total: 3 times 50 is 150 cents
```

## A line that makes no sense

![five are read, one is put aside](images/a-line-that-makes-no-sense.svg)

*five are read, one is put aside*

One of the six lines is a problem. Somebody has typed the word two, with letters, where a number belongs. The function cannot turn that into a number, so it reports an error. In Python, such an error is called an exception. Should the whole program stop because of one bad line? No. We put that line aside, go on with the others, and at the end we say honestly: five of six lines were read, and one was not. Real data always has such lines, and hiding them is one of the most common mistakes in the whole field.

```text
could not be read: ['milk, two, 1.20']
read: 5 of 6 lines, and the program did not stop
```

## One box for each item

![each amount goes into the box with its name](images/one-box-for-each-item.svg)

*each amount goes into the box with its name*

Now we have five good sales, and we want the money for each item. Think of a shelf with boxes, and each box has a name on it. A sale of apples comes, so its money goes into the box called apple. Bread goes into the box called bread. When apples come again, the money goes into the same box as before. In Python, such a set of boxes with names is called a dictionary. You say the name, and Python goes straight to the right box. After all five sales, bread has six hundred cents, apple has two hundred and fifty, and milk has one hundred and twenty.

```text
apple   150 cents more, so now {'apple': 150}
bread   200 cents more, so now {'apple': 150, 'bread': 200}
apple   100 cents more, so now {'apple': 250, 'bread': 200}
bread   400 cents more, so now {'apple': 250, 'bread': 600}
milk    120 cents more, so now {'apple': 250, 'bread': 600, 'milk': 120}
```

## The answer

![bread brings in the most](images/the-answer.svg)

*bread brings in the most*

The last step is to put the boxes in order, with the highest amount first. And there is the answer for the owner. Bread brings in the most, with six euros. Apples follow with two euros fifty, and milk with one euro twenty. Notice something about the path we took. We read text, turned it into data, put aside what was wrong, added up, and sorted. Almost every program in artificial intelligence begins with these same five moves.

```text
bread   6.00
apple   2.50
milk    1.20
```

## Good days and bad days

![the same answer, with very different work](images/good-days-and-bad-days.svg)

*the same answer, with very different work*

Why did we use boxes with names, and not simply a list? Let us count, with ten thousand sales. In a list, Python has to look at one name after another until it finds the right one. At best, everything sold is the same item. Then the first look is enough, and it takes about ten thousand comparisons. On average, with a hundred different items, it takes a little more than half a million. At worst, every item is different, and it takes fifty million! With the dictionary it is ten thousand steps, every time, because Python never searches.

```text
10,000 sales, added up by searching a list of names:
best: always the same item           9,999 comparisons
average: 100 different items       504,900 comparisons
worst: every item is different  49,995,000 comparisons
with a dictionary: 10,000 steps, every time
```

## What to remember

![the path of almost every AI program](images/what-to-remember.svg)

*the path of almost every AI program*

To sum up. A function turns something into something else, here a line of text into a sale. A list keeps things in a row. A dictionary keeps them in boxes with names, and finds each box at once. An exception is how a function says that something is wrong, and we decide what happens then. Text, data, checking, adding up, answering: with these few tools you can already read any program in this course.

```text
bread   6.00
apple   2.50
milk    1.20
```

## Everything the demo prints

```text
The till writes lines of text
  apple, 3, 0.50
  bread, 1, 2.00
  apple, 2, 0.50
  milk, two, 1.20
  bread, 2, 2.00
  Milk, 1, 1.20

A line becomes a sale
  the text: 'apple, 3, 0.50'
  the sale: item 'apple', count 3, price 50 cents
  its total: 3 times 50 is 150 cents

One line makes no sense
  could not be read: ['milk, two, 1.20']
  read: 5 of 6 lines, and the program did not stop

One box for each item
  apple   150 cents more, so now {'apple': 150}
  bread   200 cents more, so now {'apple': 150, 'bread': 200}
  apple   100 cents more, so now {'apple': 250, 'bread': 200}
  bread   400 cents more, so now {'apple': 250, 'bread': 600}
  milk    120 cents more, so now {'apple': 250, 'bread': 600, 'milk': 120}

The answer
  bread   6.00
  apple   2.50
  milk    1.20

Why the boxes have names
  10,000 sales, added up by searching a list of names:
  best: always the same item           9,999 comparisons
  average: 100 different items       504,900 comparisons
  worst: every item is different  49,995,000 comparisons
  with a dictionary: 10,000 steps, every time
```

[Back to the project](../README.md)
