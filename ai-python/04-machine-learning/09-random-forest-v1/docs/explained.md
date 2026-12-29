# Random Forest: the story

**Should you buy this used car? One adviser is nervous. A hundred who have seen different cars are wise.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Ask one, or ask many?

![the majority is right more often than its members](images/ask-one-or-ask-many.svg)

*the majority is right more often than its members*

You want to buy a used car, and you do not know much about cars. You could ask a friend. She is right in sixty-five of a hundred cases. That is better than a coin, but not good. Now ask eleven such friends, and do what most of them say. Then you are right in eighty-five of a hundred cases! With one hundred and one friends, you are practically always right. Not one of them has become any wiser. How can that be? Their mistakes lie in different places, and in the vote they cancel each other out.

```text
  1 advisers, each right in 65%: the majority is right in 65%
 11 advisers, each right in 65%: the majority is right in 85%
101 advisers, each right in 65%: the majority is right in 100%
```

## The same newspaper

![cars drawn with putting back: some twice, some never](images/the-same-newspaper.svg)

*cars drawn with putting back: some twice, some never*

But there is a catch, and it is a big one. The friends must think independently. If all of them have read the same newspaper, they make the same mistake, and a hundred of them are worth no more than one. Our advisers are decision trees. If we grow a hundred trees from the same cars, we get the same tree a hundred times. So we must make them different. For each tree, we draw three hundred cars from our three hundred, and after each draw we put the car back. Some come twice, and others never. So each tree sees about sixty-three percent of the cars.

```text
one full tree: 81% right on new cars
each tree draws 300 of 300 cars with putting back, and so sees 63% of them
```

## A forest is better than its trees

![weak alone, strong together](images/a-forest-is-better-than-its-trees.svg)

*weak alone, strong together*

And there is one more trick. At each question, a tree may not choose from all columns. We draw two of the four by chance, and it has to take one of those. So even the best column is sometimes missing, and the trees become really different. Each single tree is even worse now, right in seventy-seven of a hundred cases on average. But together, a hundred of them reach eighty-three. The best single tree has only eighty-two, and nobody could have told us before which one that would be. This is a random forest.

```text
the single trees: between 72% and 82%, on average 77%
  5 trees together: 81%
 25 trees together: 82%
100 trees together: 83%
```

## Now to your car

![most trees say: leave it](images/now-to-your-car.svg)

*most trees say: leave it*

The car that you want is seven years old. It has done one hundred and forty thousand kilometres, had two owners, and shows some rust. We ask the hundred trees. Twenty-eight say buy, and seventy-two say leave it. So better keep looking. The vote tells you more than yes or no. It tells you how much the advisers agree. If it were fifty-one to forty-nine, you should have the car checked by a mechanic. With ninety-nine to one, you would not need to.

```text
7 years, 140 thousand kilometres, 2 owners, some rust: 28% of the trees say buy
```

## An exam for free

![judged by the trees that have not seen the car](images/an-exam-for-free.svg)

*judged by the trees that have not seen the car*

A forest has a wonderful side effect. Each tree has never seen about a third of the cars. So we can ask it about exactly those. For every car, only the trees vote that do not know it. That is an honest exam, and we did not have to put any cars aside. Here the free exam says eighty-five percent. On a thousand really new cars, it is eighty-three. That is close enough. When you have only a few examples, this is worth a lot, because every single one can be used for learning.

```text
each car is judged by the trees that have not seen it: 85%
```

## What matters?

![spoil a column, and see what it costs](images/what-matters.svg)

*spoil a column, and see what it costs*

You can read one tree, but nobody can read a hundred. So how do we find out what the forest looks at? We play a trick on it. We take the column with the rust, and shuffle it, so that every car gets the rust of some other car. Then we ask again. The forest gets fourteen points worse. So the rust mattered a lot. The same with the kilometres costs ten points, and so does the age. The number of owners costs only one point. This works with any model, no matter how complicated it is inside.

```text
age         mixed up:  9.8 points worse
kilometres  mixed up: 10.3 points worse
owners      mixed up:  1.4 points worse
rust        mixed up: 13.9 points worse
```

## What to remember

![different advisers, one vote](images/what-to-remember.svg)

*different advisers, one vote*

To sum up. One tree is nervous, but many trees that differ are wise together. Each tree sees other examples, drawn with putting back. And each question may choose only from a few columns. Then all of them vote, and their mistakes cancel out. The examples that a tree has not seen give you an exam for free. You can no longer read a forest like a single tree, but you can spoil one column after the other, and see what matters. When you have a table and no time, begin with a forest.

```text
the single trees: between 72% and 82%, on average 77%
  5 trees together: 81%
 25 trees together: 82%
100 trees together: 83%
```

## Everything the demo prints

```text
The wisdom of a crowd
    1 advisers, each right in 65%: the majority is right in 65%
   11 advisers, each right in 65%: the majority is right in 85%
  101 advisers, each right in 65%: the majority is right in 100%

Friends who have read the same newspaper
  one full tree: 81% right on new cars
  each tree draws 300 of 300 cars with putting back, and so sees 63% of them

Asking more and more trees
  the single trees: between 72% and 82%, on average 77%
    5 trees together: 81%
   25 trees together: 82%
  100 trees together: 83%

One car
  7 years, 140 thousand kilometres, 2 owners, some rust: 28% of the trees say buy

An exam for free
  each car is judged by the trees that have not seen it: 85%

What matters
  age         mixed up:  9.8 points worse
  kilometres  mixed up: 10.3 points worse
  owners      mixed up:  1.4 points worse
  rust        mixed up: 13.9 points worse
```

[Back to the project](../README.md)
