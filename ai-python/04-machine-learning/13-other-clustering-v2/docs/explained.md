# Clustering by Crowds and Family Trees with scikit-learn: the story

**Four ways to find villages compete in three landscapes. Which one wins? It depends on the land.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A competition

![four methods, three landscapes](images/a-competition.svg)

*four methods, three landscapes*

There are many ways to find groups, and everybody says that theirs is the best. So we hold a competition. Four methods take part. k-means, which looks for middles. The family tree, which joins the nearest groups. Then the one that follows crowds, with a fixed reach. And its younger sister, which looks for the right reach by itself. They have to explore three landscapes. We have made these ourselves, so we know the truth. For each, there is a mark. One means perfect, and zero is as good as pure chance.

```text
                        k-means  family tree       DBSCAN      HDBSCAN
a ring in a ring          -0.00         0.16         1.00         1.00
dense and thin             0.97         0.99         0.87         0.97
round clouds               0.93         0.92         0.76         0.67
1 is perfect, 0 is chance
```

## A ring in a ring

![k-means cuts the rings like a cake](images/a-ring-in-a-ring.svg)

*k-means cuts the rings like a cake*

The first landscape is a village in the shape of a ring, with a second ring around it. k-means gets a zero, which is as bad as guessing. Both rings have the same middle, so it does not know what to do, and cuts everything in half like a cake. The two methods that follow crowds are perfect. They simply walk along the ring from house to house. Between the rings, there is a gap that is too wide for them.

```text
                        k-means  family tree       DBSCAN      HDBSCAN
a ring in a ring          -0.00         0.16         1.00         1.00
dense and thin             0.97         0.99         0.87         0.97
round clouds               0.93         0.92         0.76         0.67
1 is perfect, 0 is chance
```

## The rule for joining

![one method, three rules](images/the-rule-for-joining.svg)

*one method, three rules*

What about the family tree? It only got zero point one six. But wait! The question is how it measures the way between two groups. The usual rule keeps the groups small and round, and that is no use here. If we measure from the nearest house to the nearest house, the same method gets a one. Then it also goes round the ring, step by step. If we measure between the farthest houses, it fails again. So a small change in the rule decides about everything. When you read that a method is bad, ask how it was set.

```text
nearest points   1.00 for the rings
farthest points  0.13 for the rings
smallest spread  0.16 for the rings
```

## Dense and thin

![no single reach fits every village](images/dense-and-thin.svg)

*no single reach fits every village*

In the second landscape, there are two tiny, crowded villages, and one large, thin one, where the houses stand far apart. Now the fixed reach gets into trouble. If you look only a short way, a third of the people in the thin village seem to be alone, and it even falls into two parts. If you look further, the two crowded ones melt into one. There is no reach that fits all. The younger sister tries out all of them, and keeps the groups that hold together for a long time. With her, only four percent stay alone.

```text
DBSCAN   groups: 4, alone in the thin village: 32%
HDBSCAN  groups: 3, alone in the thin village: 4%
```

## Clouds that touch

![round clouds are made for k-means](images/clouds-that-touch.svg)

*round clouds are made for k-means*

The third landscape has three round clouds that touch each other a little. And here the winner is good old k-means, with zero point nine three. Those who follow crowds have a hard time. Between the clouds there is no gap, so they walk across, or they declare the houses at the edge to be lonely. So the method that failed completely with the rings is the best one here. And it is by far the fastest, too.

```text
                        k-means  family tree       DBSCAN      HDBSCAN
a ring in a ring          -0.00         0.16         1.00         1.00
dense and thin             0.97         0.99         0.87         0.97
round clouds               0.93         0.92         0.76         0.67
1 is perfect, 0 is chance
```

## Who has won?

![nobody wins everywhere](images/who-has-won.svg)

*nobody wins everywhere*

So who has won? Nobody. Or everybody, once. Each method has its own idea of what a group is. For k-means, it is a round crowd around a middle. For those who follow crowds, it is everything that hangs together. For the family tree, it depends on the rule for joining. If you know what a group means in your task, you know who will win. If you do not know, try several. When different methods find the same groups, they are probably real.

```text
                        k-means  family tree       DBSCAN      HDBSCAN
a ring in a ring          -0.00         0.16         1.00         1.00
dense and thin             0.97         0.99         0.87         0.97
round clouds               0.93         0.92         0.76         0.67
1 is perfect, 0 is chance
```

## What to remember

![first the question, then the method](images/what-to-remember.svg)

*first the question, then the method*

To sum up. There is no best way to group things, there are only different ideas of what a group is. If the groups are round, take k-means. If they are long and bent, or if there are lonely points, follow the crowd. If some are dense and others thin, take the one that finds its reach by itself. If you want to see who is related to whom, build a family tree, and think about the rule for joining. And do not trust a grouping that only one method has found.

```text
                        k-means  family tree       DBSCAN      HDBSCAN
a ring in a ring          -0.00         0.16         1.00         1.00
dense and thin             0.97         0.99         0.87         0.97
round clouds               0.93         0.92         0.76         0.67
1 is perfect, 0 is chance
```

## Everything the demo prints

```text
Three landscapes, four ways
                          k-means  family tree       DBSCAN      HDBSCAN
  a ring in a ring          -0.00         0.16         1.00         1.00
  dense and thin             0.97         0.99         0.87         0.97
  round clouds               0.93         0.92         0.76         0.67
  1 is perfect, 0 is chance

One reach does not fit all
  DBSCAN   groups: 4, alone in the thin village: 32%
  HDBSCAN  groups: 3, alone in the thin village: 4%

The rule for joining
  nearest points   1.00 for the rings
  farthest points  0.13 for the rings
  smallest spread  0.16 for the rings
```

[Back to the project](../README.md)
