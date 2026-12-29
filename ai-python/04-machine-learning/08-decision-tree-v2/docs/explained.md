# Decision Tree with scikit-learn: the story

**Not warm or cold, but 12.1 degrees: a tree that finds its own borders, and is cut back until it makes sense.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## From words to numbers

![three of six hundred days](images/from-words-to-numbers.svg)

*three of six hundred days*

The two tennis players have bought instruments. They no longer write down warm or cold, but twenty point eight degrees. The wind has a speed, and the rain is measured in millimetres. That is better, but now we have a new problem. With words, a question had three possible replies: sunny, cloudy, rainy. With numbers, there are endless possibilities. Nobody wants a tree with one branch for every tenth of a degree. So we ask in another way: is it warmer than, say, twelve degrees? Yes or no. But why twelve?

```text
20.8 degrees, wind  9.0, rain 0.0: played
24.6 degrees, wind 42.7, rain 3.3: stayed at home
20.6 degrees, wind 19.2, rain 0.0: played
```

## Try every border

![the rain gives the clearest groups](images/try-every-border.svg)

*the rain gives the clearest groups*

The computer simply tries them all. It sorts the days by temperature, and puts the border between the coldest and the next. How mixed are the two groups? Then it moves the border one day further, and looks again. After one walk through the list, it knows the best place. For the temperature that is twelve point one degrees, and for the wind twenty-four. For the rain it is one point one millimetres, and there the two groups are the least mixed. So the tree begins with the rain.

```text
temperature best cut at 12.1, still mixed 0.429
wind        best cut at 24.2, still mixed 0.441
rain        best cut at  1.1, still mixed 0.375
the library begins with rain at 1.1
```

## Call the gardener

![smaller, and better](images/call-the-gardener.svg)

*smaller, and better*

We let the tree grow until every old day is right. It gets one hundred and fifteen leaves, and one hundred percent on old days. On new ones it gets eighty. Now we call the gardener. The rule is: every leaf costs something. A branch may only stay if it brings more than it costs. How high should the price be? The library tries out thirty prices with five exams each. What is left is a small tree with five leaves. On old days it is a little worse. But on new days it gets eighty-eight percent, and more than ninety is not possible.

```text
full      115 leaves, known days 100%, new days 80%
cut back    5 leaves, known days 89%, new days 88%
```

## A tree that you can read

![four questions, five leaves](images/a-tree-that-you-can-read.svg)

*four questions, five leaves*

Now we can read it aloud. Is there more than about one millimetre of rain? Then stay at home. Is it colder than twelve degrees? Stay at home. Is the wind faster than twenty-five? Stay at home. Is it hotter than thirty-one? Stay at home. Otherwise: play! It sounds as if one of the two friends had said it. And in fact these are almost exactly the rules by which the days were made up. The tree has found them out again, from nothing but examples.

```text
- rain <= 1.1
  - temperature <= 12.1
    - class: False
  - temperature >  12.1
    - wind <= 24.6
      - temperature <= 30.9
        - class: True
      - temperature >  30.9
        - class: False
    - wind >  24.6
      - class: False
- rain >  1.1
  - class: False
```

## What mattered?

![what this tree has used](images/what-mattered.svg)

*what this tree has used*

The library can also tell us what helped the most: temperature thirty-nine percent, rain thirty-five, wind twenty-seven. So all three matter. But be careful with such numbers. They only say what this one tree has used. If we had measured the temperature twice, with two thermometers, they would have to share the credit, and each would look unimportant. It is the same trap as with the price list of the flats.

```text
temperature 39%
wind        27%
rain        35%
```

## A nervous model

![other days, another tree](images/a-nervous-model.svg)

*other days, another tree*

Now for the great weakness. We give the tree only sixty days, and repeat that with other sixty days, and with others again. Each time, it begins with the rain, but the rest looks different. One tree has twelve leaves, another eighteen. One is right in eighty-seven percent of the new days, another in only sixty-three. So the tree is nervous. A few other examples, and it changes its mind. With people like that, it helps to ask not one, but many, and to let them vote. And that is just what comes next.

```text
other sixty days: first question about rain at 0.8, 12 leaves, new days 77%
other sixty days: first question about rain at 0.7, 18 leaves, new days 63%
other sixty days: first question about rain at 1.0, 12 leaves, new days 80%
other sixty days: first question about rain at 1.0, 14 leaves, new days 87%
```

## What to remember

![stay, stay, stay, stay, otherwise play](images/what-to-remember.svg)

*stay, stay, stay, stay, otherwise play*

To sum up. With numbers, a tree asks: is it above or below a border? It tries every border, and takes the one that leaves the groups least mixed. Left alone, it grows until it knows everything by heart. So cut it back: every leaf has to earn its place. The small tree is better on new days, and you can read it aloud. But a single tree is nervous, and changes with every new handful of examples. If you want to explain a decision, take one tree. If you want to be right, take a forest.

```text
- rain <= 1.1
  - temperature <= 12.1
    - class: False
  - temperature >  12.1
    - wind <= 24.6
      - temperature <= 30.9
        - class: True
      - temperature >  30.9
        - class: False
    - wind >  24.6
      - class: False
- rain >  1.1
  - class: False
```

## Everything the demo prints

```text
Days as numbers
  20.8 degrees, wind  9.0, rain 0.0: played
  24.6 degrees, wind 42.7, rain 3.3: stayed at home
  20.6 degrees, wind 19.2, rain 0.0: played

Where to cut
  temperature best cut at 12.1, still mixed 0.429
  wind        best cut at 24.2, still mixed 0.441
  rain        best cut at  1.1, still mixed 0.375
  the library begins with rain at 1.1

Full tree and cut tree
  full      115 leaves, known days 100%, new days 80%
  cut back    5 leaves, known days 89%, new days 88%

Read the tree
  - rain <= 1.1
    - temperature <= 12.1
      - class: False
    - temperature >  12.1
      - wind <= 24.6
        - temperature <= 30.9
          - class: True
        - temperature >  30.9
          - class: False
      - wind >  24.6
        - class: False
  - rain >  1.1
    - class: False

What mattered
  temperature 39%
  wind        27%
  rain        35%

A nervous model
  other sixty days: first question about rain at 0.8, 12 leaves, new days 77%
  other sixty days: first question about rain at 0.7, 18 leaves, new days 63%
  other sixty days: first question about rain at 1.0, 12 leaves, new days 80%
  other sixty days: first question about rain at 1.0, 14 leaves, new days 87%
```

[Back to the project](../README.md)
