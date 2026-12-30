# Training Data with Libraries: the story

**Three thousand pages, and more than four million possible pairs. Fingerprints and drawers find the twins in a moment.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A larger pile

![adverts and copies, well hidden](images/a-larger-pile.svg)

*adverts and copies, well hidden*

Now there are three thousand pages. About half of them are good, and the rest are adverts. More than a quarter are copies of another page, with a few words changed. The pages are invented, so that we know exactly what is what, and can check ourselves. With real pages, it would be the same, only dirtier. Simple rules are no longer enough here. An advert can be written quite properly, without capital letters. You notice only from the sound of it that somebody wants to sell you something. But how do you write a rule for a sound?

```text
3,000 pages, 52% of them good, 27% copied from another one
If the flour is too dry, the dough will suffer. We learned in 1692 that the oven is ol ...
Click here for sail storm deals! Top 1550 storm offers, order now. Win a free harbour  ...
```

## A nose for good texts

![it has the taste of its teachers](images/a-nose-for-good-texts.svg)

*it has the taste of its teachers*

You do not write a rule. You let a small model learn to smell. People read two hundred pages, and say for each one: good, or not good. From this, the model learns which words belong to which side. Then it judges the other two thousand eight hundred, and in our small world, it is always right. In the real world, that is harder, of course. But it is done in the same way. People judge a few thousand pages, and the nose sorts billions. One should remember, though, that the nose has the taste of its teachers.

```text
people have judged 200 pages; for the other 2,800, the nose is right in 100.0%
```

## Everybody with everybody?

![too many pairs to compare](images/everybody-with-everybody.svg)

*too many pairs to compare*

Next, the copies. By hand, we compared every page with every other one. With three thousand pages, that would be four and a half million comparisons. That is still possible. With one million pages, it would be five hundred billion! Nobody can wait for that. Think of a large lost property office. If somebody asks for a blue umbrella, you do not search all the shelves. You go straight to the drawer with the blue umbrellas. Can we build such drawers for texts, too? So that almost equal texts always land in the same one?

```text
everybody with everybody would be 4,498,500 comparisons; with drawers, it was 11,525
thrown away: 803; copies found 100%, honest pages lost 5
```

## A fingerprint for texts

![a long text becomes a tiny card](images/a-fingerprint-for-texts.svg)

*a long text becomes a tiny card*

For that, each text gets a fingerprint of sixty-four numbers. It is made in such a way that similar texts get similar fingerprints. How does that work? Imagine that you shuffle all the word groups in the world, and note which one of this text comes first. If two texts share most of their groups, it is usually the same one. Then you shuffle again, sixty-four times. A page and its copy agree in ninety-eight percent of the numbers. With a different page, it is zero. So a long text has become a tiny card.

```text
page 23 and its original 20: 98% of the 64 numbers are the same; with another page 0%
```

## Into the drawers

![only those who meet are compared](images/into-the-drawers.svg)

*only those who meet are compared*

Now to the drawers. We cut each fingerprint into sixteen parts. Each part says into which drawer a copy of the card goes. So every text lies in sixteen drawers. Twins agree in so many numbers that they meet in at least one of them. And only those who meet are compared. In place of four and a half million comparisons, there were only about eleven and a half thousand! All the copies were found, and only five honest pages were thrown away by mistake. That is a really good deal.

```text
everybody with everybody would be 4,498,500 comparisons; with drawers, it was 11,525
thrown away: 803; copies found 100%, honest pages lost 5
```

## What is left?

![as many words as in one book](images/what-is-left.svg)

*as many words as in one book*

In the end, we put both together. Of three thousand pages, one thousand one hundred and thirty-two are left, and all of them are good. That makes about ninety-five thousand words, as many as in one book. A large language model reads more than ten million times as much. If a person wanted to read that, day and night, without sleeping, it would take them over ten thousand years. That is why nobody can check it all by hand. The machines that choose decide what the great model will think of the world.

```text
1,132 of 3,000 pages, 100.0% of them good
94,854 words; a large model reads more than ten million times as many
```

## What to remember

![a nose, fingerprints and drawers](images/what-to-remember.svg)

*a nose, fingerprints and drawers*

To sum up. With large piles, a small model learns from a few judged pages what a good text looks like. For the copies, every text gets a fingerprint, and similar texts get similar ones. With drawers, only those are compared that have a chance of being twins. Both ideas are useful for much more than language models, for example for photos or customer lists. And do not forget that whoever chooses the texts also chooses the taste of the model. Now we have clean text. In the next project, a model finally gets to read it.

```text
everybody with everybody would be 4,498,500 comparisons; with drawers, it was 11,525
thrown away: 803; copies found 100%, honest pages lost 5
```

## Everything the demo prints

```text
A larger pile
  3,000 pages, 52% of them good, 27% copied from another one
  If the flour is too dry, the dough will suffer. We learned in 1692 that the oven is ol ...
  Click here for sail storm deals! Top 1550 storm offers, order now. Win a free harbour  ...

A nose for good texts
  people have judged 200 pages; for the other 2,800, the nose is right in 100.0%

Find the twins
  everybody with everybody would be 4,498,500 comparisons; with drawers, it was 11,525
  thrown away: 803; copies found 100%, honest pages lost 5

The fingerprint
  page 23 and its original 20: 98% of the 64 numbers are the same; with another page 0%

What is left
  1,132 of 3,000 pages, 100.0% of them good
  94,854 words; a large model reads more than ten million times as many
```

[Back to the project](../README.md)
