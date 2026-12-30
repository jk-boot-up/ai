# Better Retrieval: the story

**One shop assistant knows every article number, and the other one understands what you need. And in the back, there is a boss who looks very closely.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Three customers

![three people, three kinds of questions](images/three-customers.svg)

*three people, three kinds of questions*

In a shop for hikers, there are seventy-two articles, and three customers come in. The first one puts a slip of paper on the counter, with an article number on it. They want this one, and nothing else. The second one says: I need something for the cellar and for a cave. They do not know what it is called, but you guess that they mean a lamp. And the third one wants something for the cellar, with a strap, but without a battery. Three people, and three quite different questions. Can one single search serve all of them?

```text
72 articles, for example: kx111 jacket with hood and zip
by number: i need the kx137
by meaning: something for the cellar and cave
with a wish: something for the cellar with strap without battery
```

## Two shop assistants

![each is perfect where the other one fails](images/two-shop-assistants.svg)

*each is perfect where the other one fails*

We have two shop assistants. The first one searches for words. Give them a number, and they bring you the right article, every single time. But if you say cellar and cave, they shrug their shoulders. These words are not on any label. The second one searches by meaning. With cellar and cave, they bring a lamp, always. But with the number, they are right in only five percent of the cases. A number means nothing to them. One of them is perfect where the other one fails. You surely know two people like that.

```text
by words    by number 100%, by meaning 0%, with a wish 0%
by meaning  by number 5%, by meaning 100%, with a wish 30%
```

## They work together

![only the rank counts, not the points](images/they-work-together.svg)

*only the rank counts, not the points*

So let them work together. Both search, and each one gives us a list. But how do we join the two lists? They give points, but they count differently, like marks from two countries. So we ignore the points, and only look at the rank. Whoever is at the very top of a list gets a lot, and further down, there is less and less. Then we add it up. With this, both the first and the second customer always get the right article. Only the third one is unlucky. With a strap and without a battery, only twenty percent are right.

```text
both        by number 100%, by meaning 100%, with a wish 20%
```

## The boss takes a second look

![question and article, side by side](images/the-boss-takes-a-second-look.svg)

*question and article, side by side*

What went wrong with the third customer? They got a torch with a battery and a strap. But they had said, without a battery! Both assistants only notice that the battery was mentioned. So we call the boss. The boss takes the question in one hand, and an article in the other, and reads both side by side. A strap, yes. A battery, no, the customer did not want one. The article is put back. Then comes a lamp with a hook and a strap, and that fits. With the boss, all the customers with a wish are served correctly, one hundred percent.

```text
the question: something for the cellar with strap without battery
first before: kx187 torch with battery and strap
first after:  kx136 lamp with hook and strap
with a second look: by number 100%, by meaning 100%, with a wish 100%
```

## A shortlist for the boss

![quickly choose a few, then look closely](images/a-shortlist-for-the-boss.svg)

*quickly choose a few, then look closely*

Then why does the boss not do everything? Because they are slow. With seventy-two articles, it would be possible, but not with a million. So the two assistants quickly make a shortlist, and the boss only looks at that. How long should the list be? If only one article is on it, there is nothing to choose from, and twenty percent of the wishes are fulfilled. With five, it is already eighty-five. With twenty, all of them. Looking at the whole shop does not make it any better. But be careful. What is not on the shortlist, the boss will never see.

```text
 1 candidates: 20% of the wishes fulfilled
 5 candidates: 85% of the wishes fulfilled
20 candidates: 100% of the wishes fulfilled
72 candidates: 100% of the wishes fulfilled
```

## What to remember

![first quick, and then careful](images/what-to-remember.svg)

*first quick, and then careful*

To sum up. A search for words knows names and numbers, and a search by meaning understands the purpose. Let both of them search, and join their lists by rank. Then, somebody who is slow but careful takes a second look at the best ones. So first, make sure that nothing is missed, and after that, sort out carefully. Nearly all good searches are built like that. Our boss still follows rules that we have written by hand. In the next version, a network takes this place, and learns by itself what fits together.

```text
both        by number 100%, by meaning 100%, with a wish 20%
```

## Everything the demo prints

```text
Three customers
  72 articles, for example: kx111 jacket with hood and zip
  by number: i need the kx137
  by meaning: something for the cellar and cave
  with a wish: something for the cellar with strap without battery

Two shop assistants
  by words    by number 100%, by meaning 0%, with a wish 0%
  by meaning  by number 5%, by meaning 100%, with a wish 30%

They work together
  both        by number 100%, by meaning 100%, with a wish 20%

A second look
  the question: something for the cellar with strap without battery
  first before: kx187 torch with battery and strap
  first after:  kx136 lamp with hook and strap
  with a second look: by number 100%, by meaning 100%, with a wish 100%

How many for the second look
   1 candidates: 20% of the wishes fulfilled
   5 candidates: 85% of the wishes fulfilled
  20 candidates: 100% of the wishes fulfilled
  72 candidates: 100% of the wishes fulfilled
```

[Back to the project](../README.md)
