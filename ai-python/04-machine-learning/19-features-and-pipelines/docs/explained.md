# Features and Pipelines: the story

**Holes, three spellings of the same city, dates as text. One recipe turns the mess into a model that you can trust.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A messy table

![holes, spellings, and dates as text](images/a-messy-table.svg)

*holes, spellings, and dates as text*

The treasurer of a sports club wants to know who will stay for another year. She has a table with fifteen hundred members. But look at it! One age is missing, and there is an income without a number. Basel is written in capital letters here, and in small ones there. For the computer, those are different cities. There are nine spellings for only three cities. And when somebody joined is written as a text. This is what nearly all real tables look like. Nobody shows you that in the brochure.

```text
 age  income   city pet      since
54.0  2630.0  Basel cat 2021-11-12
32.0     NaN ZURICH dog 2023-08-04
18.0  5050.0  BASEL NaN 2019-03-28
17.0 14820.0   Bern dog 2017-08-05
holes: age 11%, income 19%, pet 10%; spellings of the city: 9
```

## Throw it all away?

![a third of the rows is gone, for nothing](images/throw-it-all-away.svg)

*a third of the rows is gone, for nothing*

The quickest way is to throw away every row with a hole, and to use only the columns with numbers. Then nine hundred and sixty-four of fifteen hundred members are left. More than a third is gone! And the model is right in sixty-eight percent. That sounds acceptable, until you notice that sixty-seven percent of the members stay anyway. So whoever always says yes is nearly as good. We have thrown away exactly what was worth knowing.

```text
67% stay, so always saying the same is right in 67%
only whole rows and only numbers: 964 of 1,500 rows are left, 68% right
```

## One recipe for everything

![every row goes through the same kitchen](images/one-recipe-for-everything.svg)

*every row goes through the same kitchen*

So we do it properly, and write a recipe. Holes in the numbers are filled with the median, and we also note down that there was a hole. The names of the cities all get the same spelling. Then each city becomes a column of its own, with a one or a zero. The date becomes the number of years. In the end, five messy columns have become twelve clean ones, and the model learns from those. All rows may stay. Now it is right in seventy-seven percent.

```text
5 messy columns become 12 clean ones
age, income, missingindicator_age, missingindicator_income, city_basel, city_bern, city_zurich, pet_cat, pet_dog, pet_none, pet_unknown, since
77% right with all rows
```

## Why in one piece?

![the exam stays outside of the kitchen](images/why-in-one-piece.svg)

*the exam stays outside of the kitchen*

Why do we put all this into one object, and not simply do it beforehand? Because the recipe also has to learn. The median, for example, is learned from the data. If you calculate it before the exam, from all the rows, then the exam has a small share in it. That is cheating, even if nobody meant it. If everything is in one recipe, the library learns it anew for each exam, only from the rows that it may see. So the mistake cannot happen at all.

```text
5 messy columns become 12 clean ones
age, income, missingindicator_age, missingindicator_income, city_basel, city_bern, city_zurich, pet_cat, pet_dog, pet_none, pet_unknown, since
77% right with all rows
```

## What is each part worth?

![the words were the most valuable part](images/what-is-each-part-worth.svg)

*the words were the most valuable part*

Was the work worth it? We leave out one part of the recipe after the other. Without the numbers, it is still seventy-four percent. Without the date, seventy-two. And without the words, that is, without city and pet, only seventy. So the most valuable columns were just those that the hasty person had thrown away! No clever model can make up for that. Good columns are worth more than a famous name.

```text
without the numbers  74%
without the words    70%
without the dates    72%
```

## A surprise at the door

![holes and unknown words do not stop it](images/a-surprise-at-the-door.svg)

*holes and unknown words do not stop it*

Then a new member comes, and of course everything is different. She does not want to tell her age. And she lives in Geneva, a city that the model has never seen. A badly built program would now stop with an error, at the weekend, when nobody is there. The recipe stays calm. The hole is filled, and for an unknown city, all the city columns stay at zero. She will stay with ninety-one percent, mostly because she has been in the club for years, and has a dog.

```text
no age, and an unknown city: stays with 91%
```

## What to remember

![fill, tidy, change, learn](images/what-to-remember.svg)

*fill, tidy, change, learn*

To sum up. Real tables are messy, and cleaning them is most of the work. Do not throw away rows with holes, fill them, and note that there was a hole. Turn words into columns, and dates into something with a meaning. Put all steps and the model into one recipe. Then nothing from the exam can slip in, and you can store it, take it along, and get exactly the same answers later. And remember that a good column is worth more than a clever model.

```text
stored in 7 kB; the same answer after loading: True
```

## Everything the demo prints

```text
A messy table
   age  income   city pet      since
  54.0  2630.0  Basel cat 2021-11-12
  32.0     NaN ZURICH dog 2023-08-04
  18.0  5050.0  BASEL NaN 2019-03-28
  17.0 14820.0   Bern dog 2017-08-05
  holes: age 11%, income 19%, pet 10%; spellings of the city: 9

Throw it all away?
  67% stay, so always saying the same is right in 67%
  only whole rows and only numbers: 964 of 1,500 rows are left, 68% right

The recipe
  5 messy columns become 12 clean ones
  age, income, missingindicator_age, missingindicator_income, city_basel, city_bern, city_zurich, pet_cat, pet_dog, pet_none, pet_unknown, since
  77% right with all rows

What each part is worth
  without the numbers  74%
  without the words    70%
  without the dates    72%

What speaks for staying
  city_bern          +1.06
  since              +0.92
  pet_dog            +0.88
  city_zurich        -1.01
  pet_none           -0.57
  pet_cat            -0.39

A new member, never seen before
  no age, and an unknown city: stays with 91%

Take the recipe along
  stored in 7 kB; the same answer after loading: True
```

[Back to the project](../README.md)
