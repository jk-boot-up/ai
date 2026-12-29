# Statistics by Shuffling: the story

**The new web page sells more than the old one. Is it better, or was it luck? Shuffle the cards, and count.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Sixteen is more than ten

![more, but is it better?](images/sixteen-is-more-than-ten.svg)

*more, but is it better?*

A shop on the internet has made its page new. To find out whether it is better, they show the old page to a hundred visitors, and the new page to another hundred. With the old page, ten people buy something. With the new one, sixteen do. The boss is delighted: sixty percent more! But one person in the team asks quietly: could that not simply be luck? If you throw a coin ten times, you do not always get five heads either. How can we find out, without believing the boss, and without believing the doubter?

```text
old page: 10 of 100 visitors bought something
new page: 16 of 100 visitors bought something
```

## Shuffle the cards

![luck does it in 30 of 100 rounds](images/shuffle-the-cards.svg)

*luck does it in 30 of 100 rounds*

Here is a beautiful idea. Pretend that the two pages are equally good. Then it does not matter which page a visitor saw. So write each visitor on a card, bought or did not buy. Two hundred cards, and on twenty-six of them it says: bought. Mix them well, and deal two piles of a hundred. Now the piles differ only by luck. Is the difference six or more? Make a note, mix again, and deal again. After five thousand rounds we count. In about thirty percent of all rounds, pure luck gave a difference as large as ours. That is almost every third time! So the boss should not celebrate yet.

```text
shuffled 5,000 times: a difference of 6 or more came up in 30% of all rounds
that happens too often to be sure
```

## What we do know

![from minus 3 to plus 15](images/what-we-do-know.svg)

*from minus 3 to plus 15*

That does not mean that the new page is not better. It only means that we cannot be sure. What do we know? We can work out a range. We draw a hundred visitors again and again from our own data, and look how much the difference changes. In ninety-five of a hundred cases, it lies between minus three and plus fifteen. So the new page may bring fifteen buyers more, or it may even lose three. No difference at all is possible too. This is an honest answer: with so few visitors, almost everything is still open.

```text
probably between -3 and +15 buyers in a hundred
no difference at all is possible: True
```

## More visitors, a clearer answer

![the same difference, more and more certain](images/more-visitors-a-clearer-answer.svg)

*the same difference, more and more certain*

What helps is more visitors. Let us say that it stays at ten and sixteen percent, but with five hundred people for each page. Now luck gives such a difference in only one round of a hundred. The range goes from plus two to plus ten, and zero is no longer in it. With two thousand visitors each, luck practically never does it, and the range is narrow, from four to eight. The difference was the same all the time. What grew is how sure we are. By habit, people say that a result counts when luck does it in fewer than five of a hundred cases.

```text
  100 visitors each: 10% and 16%, luck does it in 28.9% of all rounds, true difference from -3 to +15
  500 visitors each: 10% and 16%, luck does it in 1.0% of all rounds, true difference from +2 to +10
2,000 visitors each: 10% and 16%, luck does it in 0.0% of all rounds, true difference from +4 to +8
```

## The trap of looking too often

![100 pairs that are the same, and 2 false alarms](images/the-trap-of-looking-too-often.svg)

*100 pairs that are the same, and 2 false alarms*

Now for a trap that even experts fall into. We take a hundred pairs of pages, and in every pair the two pages are really the same. We test them all. Still, a few of them look different, by luck alone. In our demo it is two. In general it is up to five of a hundred, because that is where we have drawn the line. So if somebody tries out twenty ideas, and tells you proudly about the one that worked, be careful. One in twenty works by luck. Test that one idea again, with new visitors.

```text
100 pairs of pages that are really the same: 2 of them look different by luck
```

## What to remember

![how often would luck do it?](images/what-to-remember.svg)

*how often would luck do it?*

To sum up. When one thing looks better than another, ask how often luck alone would do that. Pretend that there is no difference, shuffle the results like cards, and count. Give not only the difference, but the range in which it probably lies. More data does not make the difference larger, it makes you more certain. And if you look at enough things, one of them will always look good by luck. Later in this course, we compare AI models in the same way.

```text
shuffled 5,000 times: a difference of 6 or more came up in 30% of all rounds
that happens too often to be sure
```

## Everything the demo prints

```text
The new page sells more
  old page: 10 of 100 visitors bought something
  new page: 16 of 100 visitors bought something

Could it be luck
  shuffled 5,000 times: a difference of 6 or more came up in 30% of all rounds
  that happens too often to be sure

The true difference
  probably between -3 and +15 buyers in a hundred
  no difference at all is possible: True

The same with more visitors
    100 visitors each: 10% and 16%, luck does it in 28.9% of all rounds, true difference from -3 to +15
    500 visitors each: 10% and 16%, luck does it in 1.0% of all rounds, true difference from +2 to +10
  2,000 visitors each: 10% and 16%, luck does it in 0.0% of all rounds, true difference from +4 to +8

Looking too often
  100 pairs of pages that are really the same: 2 of them look different by luck
```

[Back to the project](../README.md)
