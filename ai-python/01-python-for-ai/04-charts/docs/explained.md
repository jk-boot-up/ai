# Charts: the story

**The same numbers as a line, as bars and as a histogram, and how a picture can mislead without one wrong number.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Numbers hide their message

![twelve numbers, and their message is hidden](images/numbers-hide-their-message.svg)

*twelve numbers, and their message is hidden*

Listen to these numbers: minus one, one, five, nine, fourteen, eighteen, twenty-one, twenty, sixteen, ten, five, one. They are the average temperatures of twelve months. Did you see the summer in them? Probably not, or only with some effort. Our eyes are far better with shapes than with rows of numbers. So the question of this project is: which picture tells the truth about the numbers, quickly and honestly?

```text
Jan -1  Feb 1  Mar 5  Apr 9  May 14  Jun 18  Jul 21  Aug 20  Sep 16  Oct 10  Nov 5  Dec 1
```

## A line for something that changes

![a hill with its top in July](images/a-line-for-something-that-changes.svg)

*a hill with its top in July*

First question: how does the temperature change during the year? For anything that changes over time we draw a line. Time goes from left to right, and the temperature goes up and down. Now the story is clear in one second. The line begins just below zero in January, climbs like a hill until July, where it reaches twenty-one degrees, and falls again until December. A line tells the eye that the points belong together, one after the other. That is why you use it for time, and not for things without an order, like the names of towns.

```text
Jan *  -1
Feb   *  1
Mar       *  5
Apr           *  9
May                *  14
Jun                    *  18
Jul                       *  21
the line climbs until July, and falls again after it
```

## Bars to compare

![almost the same: 150 and 156 days](images/bars-to-compare.svg)

*almost the same: 150 and 156 days*

Next question: which town has more rain? Northtown has one hundred and fifty rainy days in a year, and Southtown has one hundred and fifty-six. To compare a few things, we draw bars. The longer the bar, the larger the number. Drawn honestly, the two bars are almost equally long, because six days more is only four percent. The right conclusion is: there is hardly any difference. A little boring, but true.

```text
Northtown: ############################## 150 rainy days
Southtown: ############################### 156 rainy days
the difference is 6 days, or 4%
```

## The oldest trick

![the same numbers, a very different message](images/the-oldest-trick.svg)

*the same numbers, a very different message*

Now comes the oldest trick in the world. We change nothing about the numbers. We only let the ruler beside the bars begin at one hundred and forty-five in place of zero. So we cut off the lower part of both bars. What is left is a piece of five for Northtown, and a piece of eleven for Southtown. Suddenly one bar looks more than twice as long as the other, and everybody believes that it always rains in Southtown. Yet every number is still right! So remember: bars must begin at zero. And whenever a chart surprises you, first look where its ruler begins.

```text
axis from   0: bars of 150 and 156, so one looks 1.04 times as long
axis from 100: bars of  50 and  56, so one looks 1.12 times as long
axis from 145: bars of   5 and  11, so one looks 2.20 times as long
the difference is blown up 2.1 times
```

## Many values of one kind

![most days are mild, one is not](images/many-values-of-one-kind.svg)

*most days are mild, one is not*

Last question: what were the days of July like? We have eighteen measurements. We could give the average, which is about twenty-one degrees. But an average hides a lot. So we take five boxes. The first box is for fourteen to seventeen degrees, the next one for eighteen to twenty-one, and so on. We put every day into its box, and count. Ten days fall into the second box, so most days were pleasant. And far away from all others there is one single day in the last box, with thirty-three degrees. Such a picture is called a histogram. It shows the shape of the data, and the odd values that an average keeps to itself.

```text
14 to 17 degrees: ## 2
18 to 21 degrees: ########## 10
22 to 25 degrees: #### 4
26 to 29 degrees: # 1
30 to 33 degrees: # 1
the average is 21.2, but it does not tell of the one day with 33
```

## What to remember

![one question, one kind of chart](images/what-to-remember.svg)

*one question, one kind of chart*

To sum up. Ask first which question the picture has to answer. For something that changes over time, take a line. To compare a few things, take bars, and let them begin at zero. For many values of one kind, take a histogram. Give every chart a title that says its message, and name what is measured and in which unit. And always draw your data before you calculate with it. Many mistakes that stay hidden in a table jump out of a picture.

```text
two pictures were drawn: ['year.png', 'rain.png']
each has a title that says the message, names on the axes, and the unit
```

## Everything the demo prints

```text
Twelve numbers in a row
  Jan -1  Feb 1  Mar 5  Apr 9  May 14  Jun 18  Jul 21  Aug 20  Sep 16  Oct 10  Nov 5  Dec 1

A line for something that changes
  Jan *  -1
  Feb   *  1
  Mar       *  5
  Apr           *  9
  May                *  14
  Jun                    *  18
  Jul                       *  21
  the line climbs until July, and falls again after it

Bars to compare a few things
  Northtown: ############################## 150 rainy days
  Southtown: ############################### 156 rainy days
  the difference is 6 days, or 4%

The same bars, made to mislead
  axis from   0: bars of 150 and 156, so one looks 1.04 times as long
  axis from 100: bars of  50 and  56, so one looks 1.12 times as long
  axis from 145: bars of   5 and  11, so one looks 2.20 times as long
  the difference is blown up 2.1 times

A histogram for many values of one kind
  14 to 17 degrees: ## 2
  18 to 21 degrees: ########## 10
  22 to 25 degrees: #### 4
  26 to 29 degrees: # 1
  30 to 33 degrees: # 1
  the average is 21.2, but it does not tell of the one day with 33

Real charts, as files
  two pictures were drawn: ['year.png', 'rain.png']
  each has a title that says the message, names on the axes, and the unit
```

[Back to the project](../README.md)
