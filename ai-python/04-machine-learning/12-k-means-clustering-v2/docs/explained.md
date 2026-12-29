# k-means with scikit-learn: the story

**A photo with nine thousand colours, and only sixteen pots of paint. And what a shop learns about its customers.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Nine thousand colours

![each colour is a point made of three numbers](images/nine-thousand-colours.svg)

*each colour is a point made of three numbers*

You have a printing shop, and somebody brings you a photo of a flower. In this small picture alone, there are more than nine thousand different colours. Look closely at a leaf: there are hundreds of greens, and no eye can tell them apart. But you have only a few pots of paint. Which colours should you mix, so that the flower still looks like itself? Each colour is three numbers: how much red, how much green, and how much blue. So each colour is a point in a space. And points can be grouped.

```text
107 rows, 160 columns, 9,371 different colours, 51,360 bytes
```

## Sixteen are enough

![sixteen pots, and a file that is six times smaller](images/sixteen-are-enough.svg)

*sixteen pots, and a file that is six times smaller*

We let k-means search for the best pots. With only two colours, the picture is a rough stamp. Each point is wrong by nineteen steps on average, out of two hundred and fifty-five. With sixteen colours, it is six, and most people would hardly notice. The pots are the centres of the groups. And there is a second gain. For each point, we no longer need to store three numbers, but only the number of the pot. The file shrinks from fifty-one thousand bytes to less than nine thousand.

```text
 2 colours: 19.0 of 255 wrong on average,  2,146 bytes
 4 colours: 12.3 of 255 wrong on average,  4,292 bytes
16 colours:  6.1 of 255 wrong on average,  8,608 bytes
64 colours:  3.6 of 255 wrong on average, 13,032 bytes
```

## Who comes to the shop?

![300 customers, nobody has sorted them](images/who-comes-to-the-shop.svg)

*300 customers, nobody has sorted them*

Now to a corner shop. The owner knows two things about each customer: how often they come in a month, and how much they spend each time. There are three hundred customers. The first one comes about sixteen times, and spends seven. She asks herself whether there are different kinds of customers. Nobody has ever sorted them. But be careful, the money goes up to two hundred, and the visits only to twenty-five. So we first bring both to the same scale. Otherwise the visits would hardly have a say.

```text
300 customers; the first: 16.4 visits a month, 7.0 for each visit
```

## A mark for the groups

![three groups get the best mark](images/a-mark-for-the-groups.svg)

*three groups get the best mark*

How many kinds are there? The library gives a mark for each grouping. For every customer, it asks: how near are you to your own group, and how near to the next one? If all of them are much nearer to their own, the mark comes close to one. If the groups touch, it is close to zero. Two groups get zero point six six. Three get zero point seven six. With four, it falls again. So three it is. This mark is called the silhouette.

```text
2 groups: silhouette 0.66
3 groups: silhouette 0.76
4 groups: silhouette 0.70
5 groups: silhouette 0.61
6 groups: silhouette 0.60
```

## Three kinds of people

![every day, every weekend, and rarely but a lot](images/three-kinds-of-people.svg)

*every day, every weekend, and rarely but a lot*

And who are they? The first group comes sixteen times a month, and spends six. Those are the people who buy their rolls every morning. The second comes four times, and spends fifty-four: the shopping for the weekend. The third comes only once or twice, but spends one hundred and sixty each time. Now a surprise. In a month, the rare guests bring the most money, and those who come every day the least. The owner had always thought that it was the other way round.

```text
99 customers: 16.3 visits a month, 6 for each visit, 96 a month
101 customers: 3.9 visits a month, 54 for each visit, 211 a month
100 customers: 1.5 visits a month, 160 for each visit, 246 a month
```

## Groups where there are none

![it finds groups even in pure chance](images/groups-where-there-are-none.svg)

*it finds groups even in pure chance*

One warning. We scatter three hundred points completely at random. There are no groups in there at all. But k-means does what it is told, and gives us three neat groups of about a hundred each. It never says: I have not found anything. The silhouette is only zero point three eight. That is much lower than for the customers, but it is not zero. So always compare with pure chance, before you tell your boss about three kinds of customers.

```text
300 random points still give 3 groups of [99, 99, 102], silhouette 0.38
```

## What to remember

![few typical ones in place of many](images/what-to-remember.svg)

*few typical ones in place of many*

To sum up. Grouping replaces many different things by a few typical ones. With sixteen pots of paint, a photo still looks good, and becomes much smaller. With three groups, a shop owner suddenly understands her customers. Bring all columns to the same scale first. Let the silhouette tell you how many groups there are. And compare with pure chance, because k-means always finds groups. What the groups mean, you have to find out yourself. The computer only knows points.

```text
99 customers: 16.3 visits a month, 6 for each visit, 96 a month
101 customers: 3.9 visits a month, 54 for each visit, 211 a month
100 customers: 1.5 visits a month, 160 for each visit, 246 a month
```

## Everything the demo prints

```text
A photo with too many colours
  107 rows, 160 columns, 9,371 different colours, 51,360 bytes

A few pots of paint
   2 colours: 19.0 of 255 wrong on average,  2,146 bytes
   4 colours: 12.3 of 255 wrong on average,  4,292 bytes
  16 colours:  6.1 of 255 wrong on average,  8,608 bytes
  64 colours:  3.6 of 255 wrong on average, 13,032 bytes

The customers of a shop
  300 customers; the first: 16.4 visits a month, 7.0 for each visit

How many groups
  2 groups: silhouette 0.66
  3 groups: silhouette 0.76
  4 groups: silhouette 0.70
  5 groups: silhouette 0.61
  6 groups: silhouette 0.60

The groups
  99 customers: 16.3 visits a month, 6 for each visit, 96 a month
  101 customers: 3.9 visits a month, 54 for each visit, 211 a month
  100 customers: 1.5 visits a month, 160 for each visit, 246 a month

Groups where there are none
  300 random points still give 3 groups of [99, 99, 102], silhouette 0.38
```

[Back to the project](../README.md)
