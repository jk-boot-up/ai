# Measuring a Classifier with scikit-learn: the story

**Quiet, toast or fire: one table shows who is mistaken for whom, and rare fires need the right measure.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Quiet, toast or fire?

![each row is one kind of night](images/quiet-toast-or-fire.svg)

*each row is one kind of night*

The inventor has built a better alarm. It measures smoke and heat, and it gives one of three answers: a quiet night, burnt toast, or a fire. It is right in ninety-six of a hundred nights. We have learned not to be impressed by that. So we make a table. For each kind of night, we count what the alarm said. On nights with a fire, it said fire one hundred and forty-one times, toast fifty-four times, and quiet four times. So the total looked great, and yet more than a quarter of the fires were taken for something else.

```text
it was      said quiet  said toast  said fire
quiet            8,711         103          1
toast              202         763         21
fire                 4          54        141
right in 96% of all nights
```

## Ask for each kind

![the rarest kind is the worst](images/ask-for-each-kind.svg)

*the rarest kind is the worst*

We ask our two questions for each kind of night. Quiet nights: found ninety-nine percent. Of course, there are so many of them. Toast: seventy-seven percent. And fires: only seventy-one percent. The rarest kind is the most important one, and it is the worst. That is no accident. While learning, the model wants to be right as often as possible, and a few fires among ten thousand nights hardly count. So always look at the rare kinds one by one. An average hides them.

```text
quiet  found 99%, right when it says so 98%
toast  found 77%, right when it says so 83%
fire   found 71%, right when it says so 87%
```

## Set the screw on other nights

![three piles, once more](images/set-the-screw-on-other-nights.svg)

*three piles, once more*

Seventy-one percent is not enough. We want to find ninety-five of a hundred fires. So we do not wait until fire is the likeliest answer. We ring much earlier. But from which chance on? We must not look that up in the exam nights, because then we would fool ourselves. So we take a separate pile of nights, and find the limit there. It is only three percent! Then comes the exam, on new nights: ninety-six percent of the fires are found. The price is about three hundred false alarms in ten thousand nights.

```text
chosen on other nights: ring when the chance of a fire is above 3%
on new nights: 96% of the fires found, 323 false alarms in 10,000 nights
```

## A number that flatters

![the same alarm, in a town with fewer fires](images/a-number-that-flatters.svg)

*the same alarm, in a town with fewer fires*

There is a popular number that sums up an alarm: how often it puts a fire before a quiet night. Ours gets practically one point zero, which is perfect. Now we move to a town where fires are ten times rarer. The number stays the same, practically perfect. But life there is different. There are ten times fewer fires, and just as many burnt toasts. So most alarms are false. The other measure, which looks at precision, tells the truth: it falls from eighty-five to fifty-eight. For rare things, do not trust the number that always looks good.

```text
 20 fires in 1,000 nights: area under the ROC curve 1.00, under precision and recall 0.85
  2 fires in 1,000 nights: area under the ROC curve 1.00, under precision and recall 0.58
```

## Make the rare ones count more

![more fires found, more false alarms](images/make-the-rare-ones-count-more.svg)

*more fires found, more false alarms*

There is another way to help the fires. While learning, we let each fire count as much as many quiet nights together, so that all three kinds weigh the same. It is one word in the code. Now the alarm finds eighty-five percent of the fires, in place of seventy-one. But the false fire alarms go up from twenty-two to one hundred and eighteen. It is the same screw again, only in another place. Nothing is free. The model still knows just as much as before. It only decides more carefully.

```text
as it is  fires found 71%, false fire alarms 22
balanced  fires found 85%, false fire alarms 118
```

## What to remember

![look at the whole table once](images/what-to-remember.svg)

*look at the whole table once*

To sum up. With several kinds of answers, make a table: one row for what it was, one column for what was said. Look at the rare kinds one by one, because the average hides them. Set the limit on nights that are not in the exam. For rare things, use a measure that asks how many alarms were real. You can let rare examples count more, and then you get more finds and more false alarms. No single number tells everything. So always look at the whole table once, before you let a program loose on people.

```text
it was      said quiet  said toast  said fire
quiet            8,711         103          1
toast              202         763         21
fire                 4          54        141
right in 96% of all nights
```

## Everything the demo prints

```text
Three answers in one table
  it was      said quiet  said toast  said fire
  quiet            8,711         103          1
  toast              202         763         21
  fire                 4          54        141
  right in 96% of all nights

One look at each row
  quiet  found 99%, right when it says so 98%
  toast  found 77%, right when it says so 83%
  fire   found 71%, right when it says so 87%

A limit that finds 95 of 100 fires
  chosen on other nights: ring when the chance of a fire is above 3%
  on new nights: 96% of the fires found, 323 false alarms in 10,000 nights

Rare things need the right curve
   20 fires in 1,000 nights: area under the ROC curve 1.00, under precision and recall 0.85
    2 fires in 1,000 nights: area under the ROC curve 1.00, under precision and recall 0.58

Make the rare ones count more
  as it is  fires found 71%, false fire alarms 22
  balanced  fires found 85%, false fire alarms 118
```

[Back to the project](../README.md)
