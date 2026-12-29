# Linear Regression with scikit-learn: the story

**Size, floor and the way to the station: a fair price from three things at once.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A flat is more than its size

![almost the same size, but very different prices](images/a-flat-is-more-than-its-size.svg)

*almost the same size, but very different prices*

The line from size to price was a good start. But two flats of the same size can differ a lot. One is on the fifth floor, three minutes from the station. The other one is on the ground floor, half an hour away. So we write down more: the size, the floor, and the minutes to the station. That gives a table with three columns, and the price beside it. With one column, we had a line on a sheet of paper. With three columns, nobody can draw it any more. But the calculation does not mind.

```text
size  floor  minutes  price
  73      5        3    328
  76      0       29    244
  98      2       15    349
```

## Does more knowledge help?

![on flats that it has never seen](images/does-more-knowledge-help.svg)

*on flats that it has never seen*

We let the model learn from one hundred and fifty flats, and test it on five hundred new ones. If it knows only the size, it is usually wrong by twenty-three thousand. With the floor added, it is twenty-two, so that hardly helps. But when it also knows the way to the station, it is only sixteen. So the way to the station matters a lot, and the floor matters very little. And by the way, that is a cheap method to find out what is worth knowing: leave a column out, and see how much worse it gets.

```text
size                                    wrong by 23 thousand, explains 90%
size + floor                            wrong by 22 thousand, explains 90%
size + floor + minutes to the station   wrong by 16 thousand, explains 94%
```

## Read it like a price list

![the whole model, as a price list](images/read-it-like-a-price-list.svg)

*the whole model, as a price list*

What has the model learned? Four numbers, and you can read them like a price list. Start with eighty-five thousand. Add three thousand for each square metre. Add almost three for each floor. And take away a bit more than two for each minute to the station. That is the whole model. You can check it with a pencil, and you can explain it to your grandmother. With the huge models that come later, nobody can do that. So if a simple model is good enough, be glad, and take it.

```text
size                    +3.0 thousand for each one more
floor                   +2.9 thousand for each one more
minutes to the station  -2.2 thousand for each one more
start                   +84.9
```

## Three is not three

![what a usual difference does](images/three-is-not-three.svg)

*what a usual difference does*

Now watch out for a trap. One square metre counts three thousand, and one floor counts nearly three as well. So are they equally important? No! Sizes differ by dozens of square metres from flat to flat, but floors only by one or two. So the size moves the price by about seventy-eight thousand, and the floor by only five. The number alone tells you nothing, as long as you do not know the unit. Ask: how much does the price move, when this column moves as much as it usually does?

```text
size                    moves the price by about 78 thousand from flat to flat
floor                   moves the price by about 5 thousand from flat to flat
minutes to the station  moves the price by about 19 thousand from flat to flat
```

## Two columns that say the same

![thousands for each square metre](images/two-columns-that-say-the-same.svg)

*thousands for each square metre*

The other trap is even nastier. Somebody adds the size once more, but in square feet. Now the model has the same knowledge twice. What does it do? It gives almost nothing to the square metres, and everything to the square feet. The predictions are still fine. But whoever reads the price list will think: size does not matter! That is wrong, of course. When two columns say the same, the model cannot know which one deserves the credit. So before you believe the numbers, look for twins, and send one of them away.

```text
size +0.1, the same size in square feet +0.27; the size alone was +3.0
```

## What to remember

![multiply, add up, done](images/what-to-remember.svg)

*multiply, add up, done*

To sum up. A linear model takes several columns at once, gives each one a number, and adds everything up. More columns can help, but only if they say something new. You can read the numbers like a price list, and that is worth a lot. But mind the units, because the largest number is not always the most important one. And if two columns say the same, their numbers mean nothing. Test on new examples, as always. Many tasks in real offices need nothing more than this.

```text
size                    +3.0 thousand for each one more
floor                   +2.9 thousand for each one more
minutes to the station  -2.2 thousand for each one more
start                   +84.9
```

## Everything the demo prints

```text
Three columns and a price
  size  floor  minutes  price
    73      5        3    328
    76      0       29    244
    98      2       15    349

From one column to three
  size                                    wrong by 23 thousand, explains 90%
  size + floor                            wrong by 22 thousand, explains 90%
  size + floor + minutes to the station   wrong by 16 thousand, explains 94%

What the model has learned
  size                    +3.0 thousand for each one more
  floor                   +2.9 thousand for each one more
  minutes to the station  -2.2 thousand for each one more
  start                   +84.9

The same without the library
  NumPy finds the same numbers: True

The largest number is not the most important one
  size                    moves the price by about 78 thousand from flat to flat
  floor                   moves the price by about 5 thousand from flat to flat
  minutes to the station  moves the price by about 19 thousand from flat to flat

Two columns that say the same
  size +0.1, the same size in square feet +0.27; the size alone was +3.0
```

[Back to the project](../README.md)
