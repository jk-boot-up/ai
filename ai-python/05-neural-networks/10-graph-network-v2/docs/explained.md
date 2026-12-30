# Graph Network with PyTorch: the story

**Six hundred pupils, and only the real friendships are written down. Then the network suggests new friends.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A table full of nothing

![write down only what is there](images/a-table-full-of-nothing.svg)

*write down only what is there*

The teacher has moved to a larger school, with six hundred pupils. If she draws a table of everybody with everybody, it has three hundred and sixty thousand fields. Almost all of them are empty, because nobody has six hundred friends. So she makes a list, and only writes down who is friends with whom. It has about three and a half thousand entries, a hundredth of the table. In a social network with a billion people, no table in the world would be large enough. But a list still works.

```text
600 pupils, 1,484 friendships
a full table would have 360,000 fields; the list has 3,568 entries
```

## Listening with a list

![walk through the list once](images/listening-with-a-list.svg)

*walk through the list once*

With the list, listening is easy. We walk through it once, and for each entry, one pupil passes on to the other what they know. At the end, everybody divides by the number of their voices. We know the interest of sixty pupils, and guess the rest. Without friends, sixty-four percent are right. With them, it is ninety-one. That fits with what we know. And because we only walk along real friendships, it would be just as fast in a school with a thousand times more pupils.

```text
80% of the friends share the interest
  alone                   64% right
  average of the friends  91% right
  friends with attention  89% right
60% of the friends share the interest
  alone                   64% right
  average of the friends  72% right
  friends with attention  69% right
```

## Should some friends count more?

![here, the simple average wins](images/should-some-friends-count-more.svg)

*here, the simple average wins*

Not every friend is equally important. So there is a cleverer form, in which the network learns how much each friend should count. This is called attention, and you will hear a lot about it later. Is it better? In our school it is not! It reaches eighty-nine percent, and the plain average ninety-one. Even if fewer friends share an interest, the average stays ahead. There are simply too few examples to learn who is important. So remember: the cleverer idea does not win by itself. Always measure it against the simple one.

```text
80% of the friends share the interest
  alone                   64% right
  average of the friends  91% right
  friends with attention  89% right
60% of the friends share the interest
  alone                   64% right
  average of the friends  72% right
  friends with attention  69% right
```

## Who could become friends?

![friends move closer, strangers move apart](images/who-could-become-friends.svg)

*friends move closer, strangers move apart*

Now to a question that every social network asks. Who might know each other, but is not connected yet? We hide a tenth of the friendships. From the others, the network learns to give each pupil a few numbers, so that friends get similar ones. For this, it also needs examples of no. We just take random pairs, because they are nearly always strangers. Then every pair gets points: the more similar the numbers, the more points. Whoever has many points without being connected gets a suggestion.

```text
a hidden friendship beats a pair of strangers in 53% of all cases before learning, and 69% after
```

## How good are the suggestions?

![better than chance, but never perfect](images/how-good-are-the-suggestions.svg)

*better than chance, but never perfect*

We check it with the hidden friendships. We take a hidden one, and a random pair of strangers. Which of them gets more points? Before learning, the hidden friendship wins in fifty-three percent of the cases, so it is almost like tossing a coin. After learning, it is sixty-nine percent. That is clearly better than chance, but far from perfect. And it could not be perfect, for in our school friends are found with a lot of luck. Whoever promises you perfect suggestions has probably looked at the answers.

```text
a hidden friendship beats a pair of strangers in 53% of all cases before learning, and 69% after
```

## What to remember

![only what is there needs to be stored](images/what-to-remember.svg)

*only what is there needs to be stored*

To sum up. For large networks, store only the connections that exist, as a list. Then listening takes only as long as the list is. Attention lets some friends count more, but it needs enough examples, and here the plain average was better. If you want to suggest new connections, let friends become similar, and random strangers different. And always hide some of the connections for the exam. With that, you know the basics of neural networks. Now they are going to learn to see.

```text
600 pupils, 1,484 friendships
a full table would have 360,000 fields; the list has 3,568 entries
```

## Everything the demo prints

```text
A large school
  600 pupils, 1,484 friendships
  a full table would have 360,000 fields; the list has 3,568 entries

Guess the interests
  80% of the friends share the interest
    alone                   64% right
    average of the friends  91% right
    friends with attention  89% right
  60% of the friends share the interest
    alone                   64% right
    average of the friends  72% right
    friends with attention  69% right

Who could become friends
  a hidden friendship beats a pair of strangers in 53% of all cases before learning, and 69% after
```

[Back to the project](../README.md)
