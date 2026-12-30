# Fairness: the story

**Two people pay back their debts equally reliably. One of them gets the loan, and the other one does not. Nobody has told the model to do that.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Two parts of a town

![both parts pay back equally often](images/two-parts-of-a-town.svg)

*both parts pay back equally often*

In a town, there is a hill, and there is a valley. Anna lives on the hill, and Ben in the valley. Both of them want to borrow money for a small shop. Both are careful with money, and both would pay it back. Let us look at the whole town. On the hill, fifty-seven out of a hundred people pay back their loans, and in the valley, it is fifty-six. So there is practically no difference. But many people in the valley have their savings at a small bank that sends no reports. On paper, they look poorer than they are. Keep that in mind.

```text
hill    11,950 people, 57% of them pay back
valley   8,050 people, 56% of them pay back
```

## Learned from old decisions

![a good pupil of bad teachers](images/learned-from-old-decisions.svg)

*a good pupil of bad teachers*

The bank wants to save time, and lets a model decide. What does it learn from? From twenty thousand old decisions, made by its clerks. That sounds sensible. But the clerks had always trusted the valley a little less. The model does not ask whether that was right. It copies it. Now we measure separately. Of those people on the hill who would pay back, seventy-three percent get a loan. In the valley, it is only thirty-eight percent. So Anna will probably get her shop, and Ben will not. Nobody has programmed that. The model has only been a good pupil.

```text
hill    54% get a loan, of the good payers 73%
valley  24% get a loan, of the good payers 38%
```

## Just leave out the group?

![the street gives it away](images/just-leave-out-the-group.svg)

*the street gives it away*

That is easy to solve, you might say. We simply do not tell the model where somebody comes from. So we delete this column, and train again. The result: seventy-two percent on the hill, and forty percent in the valley. Nearly nothing has changed! How is that possible? The model still knows the street. And from the street, you can tell quite well whether somebody lives in the valley. It is like covering a name on an envelope, but leaving the address. Closing your eyes does not make you fair. On the contrary, now you do not even notice it any more.

```text
hill    53% get a loan, of the good payers 72%
valley  26% get a loan, of the good payers 40%
```

## Ask the right question

![a different question gives a different answer](images/ask-the-right-question.svg)

*a different question gives a different answer*

Where does the mistake really lie? We have asked: what would the clerk have decided? But what we want to know is something else: will this person pay back? So we train again, this time with what really happened. And this time, the model may know the group. That sounds wrong, but now it can learn that the savings from the valley are written down too low. The result: sixty-seven percent on the hill, and sixty-seven percent in the valley. The gap has gone! The most important decision was not a formula. It was the question that we asked.

```text
hill    48% get a loan, of the good payers 67%
valley  49% get a loan, of the good payers 67%
```

## The same chance for good payers

![somebody has to decide what is fair](images/the-same-chance-for-good-payers.svg)

*somebody has to decide what is fair*

In some countries, a bank must not use the group at all for its decision. What then? One idea is to set the bar at a different height, so that good payers have the same chance everywhere. We choose seventy-five percent, and both parts get exactly this. But in order to set the bar, you have to know the group again, and in some places, that is forbidden, too. There are also people who find something else fair, for example that each part gets the same share of loans. You often cannot have everything at the same time. So this is not a question for a computer, but for all of us.

```text
hill    56% get a loan, of the good payers 75%
valley  56% get a loan, of the good payers 75%
```

## What does fairness cost?

![turning away good customers is expensive](images/what-does-fairness-cost.svg)

*turning away good customers is expensive*

Surely fairness is expensive for the bank? We work it out. A loan that is paid back brings in one, and a lost one costs two. The unfair copy of the clerks earns about sixteen with a hundred people. The model with the right question earns more, almost eighteen! That makes sense. The bank had turned away good customers in the valley, only because it did not know them. With the separate bars, it earns fifteen, a little less, because it also lends more money. So fairness sometimes costs something, and sometimes, it even pays off.

```text
earned with a hundred people
the copy of the clerks    16.2
the group left out        16.7
the right question        17.6
the same chance           15.3
```

## What to remember

![closing your eyes does not make you fair](images/what-to-remember.svg)

*closing your eyes does not make you fair*

To sum up. A model learns from people, and that includes their prejudices. Deleting the group does not help, because other columns give it away. So measure for each group separately, and look above all at those who deserve a yes, but get a no. Ask yourself what the model has really learned from. And remember that there are several kinds of fairness, and that people have to choose. But even with a fair model, Ben may be turned down one day. Then he will want to know why, and he has a right to an answer. That is our next topic.

```text
hill    53% get a loan, of the good payers 72%
valley  26% get a loan, of the good payers 40%
```

## Everything the demo prints

```text
Two parts of a town
  hill    11,950 people, 57% of them pay back
  valley   8,050 people, 56% of them pay back

Learned from old decisions
  hill    54% get a loan, of the good payers 73%
  valley  24% get a loan, of the good payers 38%

Just leave out the group
  hill    53% get a loan, of the good payers 72%
  valley  26% get a loan, of the good payers 40%

Ask the right question
  hill    48% get a loan, of the good payers 67%
  valley  49% get a loan, of the good payers 67%

The same chance for good payers
  hill    56% get a loan, of the good payers 75%
  valley  56% get a loan, of the good payers 75%

What does it cost
  earned with a hundred people
  the copy of the clerks    16.2
  the group left out        16.7
  the right question        17.6
  the same chance           15.3
```

[Back to the project](../README.md)
