# Matrices: the story

**A recipe book is a grid of numbers. Orders go in, and the shopping list comes out.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A recipe book as a grid

![two rows, two columns](images/a-recipe-book-as-a-grid.svg)

*two rows, two columns*

A small bakery makes two things: bread and cake. For one bread it needs two hundred grams of flour and three eggs. For one cake it needs one hundred grams of flour and five eggs. We write this down as a grid. The columns are the two things we bake, bread and cake. The rows are what we have to buy, flour and eggs. So the grid has two rows and two columns. Such a grid is called a matrix. And now the question of every baker: when the orders come in, what do I have to buy?

```text
           bread   cake
flour        200    100
eggs           3      5
```

## Orders go in, a shopping list comes out

![each row meets the order](images/orders-go-in-a-shopping-list-comes-out.svg)

*each row meets the order*

On Friday, the guests order two breads and one cake. How much flour is that? Take the row for flour, two hundred and one hundred, and lay the order next to it, two and one. Multiply place by place, and add up: two hundred times two is four hundred, and one hundred times one is one hundred. Together that is five hundred grams. For the eggs we do the same with the other row: three times two, plus five times one, is eleven. So the order goes in, two and one, and the shopping list comes out, five hundred and eleven. That is why it helps to think of a matrix as a machine.

```text
Friday: 2 breads and 1 cake
flour: 200 * 2 + 100 * 1 = 500 grams
eggs:  3 * 2 + 5 * 1 = 11
```

## Three days at once

![one shopping list for each day](images/three-days-at-once.svg)

*one shopping list for each day*

There are orders for three days: Friday, Saturday and Sunday. Do we need three calculations? We can write the orders side by side, one column for each day. That is a matrix too. Then every row of the recipe book meets every column of the orders, and out comes a table with a shopping list for each day. Friday needs five hundred grams of flour, Saturday also five hundred, and Sunday two hundred. This is called multiplying two matrices. It is nothing new. It is only the same small calculation, done for all days in one go.

```text
           Friday  Saturday  Sunday
flour         500       500     200
eggs           11        18      10
```

## The shapes have to fit

![the inner numbers must be the same](images/the-shapes-have-to-fit.svg)

*the inner numbers must be the same*

Can we multiply any two grids? No. The recipe book has one column for each thing we bake. So the orders need one row for each thing we bake. The recipe book is two by two, and the orders are two by three. The two numbers in the middle are the same, so they fit, and the outer numbers give the shape of the result: two by three. The other way round, two by three meets two by two, and three is not two. It does not work, and it would not mean anything either. So with matrices, the order matters. When you program neural networks, most of your error messages will be about shapes. Just write the shapes down.

```text
2 by 2 times 2 by 3 gives 2 by 3: the two inner numbers are the same
the other way round it does not work: the left one has 3 columns, the right one 2 rows
turned, the orders have 3 rows and 2 columns
```

## Can we go back?

![there and back again](images/can-we-go-back.svg)

*there and back again*

On another evening, the baker finds an empty kitchen: five hundred grams of flour and eleven eggs are gone. What was baked? We want to run the machine backwards. For many matrices there is a second one that undoes the first, called the inverse. We put in the shopping list, and out come two breads and one cake. But it does not always work. Imagine that bread and cake had exactly the same recipe. Then nobody could tell from the missing flour what was baked. When two columns say the same, there is no way back.

```text
500 grams of flour and 11 eggs were used: [2.0, 1.0] breads and cakes
recipe, then undone, changes nothing: True
```

## The price of large grids

![ten times the size, a thousand times the work](images/the-price-of-large-grids.svg)

*ten times the size, a thousand times the work*

What does it cost? For two grids of ten by ten, there are one hundred results, and each one needs ten multiplications. That makes a thousand. For a hundred by a hundred, it is a million. For a thousand by a thousand, it is a billion. So ten times the size is a thousand times the work. A language model multiplies grids of that size, again and again, for every single word it writes. This is why it needs special chips that can do thousands of small multiplications at the same moment.

```text
two grids of   10 by 10  :         1,000 multiplications
two grids of  100 by 100 :     1,000,000 multiplications
two grids of 1000 by 1000: 1,000,000,000 multiplications
NumPy gives the same: True, more than ten times as fast: True
```

## What to remember

![in goes a list, out comes a list](images/what-to-remember.svg)

*in goes a list, out comes a list*

To sum up. A matrix is a grid of numbers, and it works like a machine: a list goes in, and a list comes out. Each row meets the list, multiplies place by place, and adds up. With several lists side by side, you get several answers at once. The inner numbers of the shapes have to be the same. And large grids are expensive, because the work grows much faster than the size. In a recipe book, a person writes the numbers. In a neural network, they are learned. But the calculation stays the same.

```text
Friday: 2 breads and 1 cake
flour: 200 * 2 + 100 * 1 = 500 grams
eggs:  3 * 2 + 5 * 1 = 11
```

## Everything the demo prints

```text
A recipe book as a grid
             bread   cake
  flour        200    100
  eggs           3      5

One order
  Friday: 2 breads and 1 cake
  flour: 200 * 2 + 100 * 1 = 500 grams
  eggs:  3 * 2 + 5 * 1 = 11

Three days at once
             Friday  Saturday  Sunday
  flour         500       500     200
  eggs           11        18      10

The shapes have to fit
  2 by 2 times 2 by 3 gives 2 by 3: the two inner numbers are the same
  the other way round it does not work: the left one has 3 columns, the right one 2 rows
  turned, the orders have 3 rows and 2 columns

Back from the shopping list to the order
  500 grams of flour and 11 eggs were used: [2.0, 1.0] breads and cakes
  recipe, then undone, changes nothing: True

What it costs
  two grids of   10 by 10  :         1,000 multiplications
  two grids of  100 by 100 :     1,000,000 multiplications
  two grids of 1000 by 1000: 1,000,000,000 multiplications
  NumPy gives the same: True, more than ten times as fast: True
```

[Back to the project](../README.md)
