# Linear Regression: the story

**What is a fair price for a flat? Draw a straight line through twenty others, and read it off.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## What is a fair price?

![each dot is one flat](images/what-is-a-fair-price.svg)

*each dot is one flat*

You are looking for a flat. One with seventy-five square metres is on offer, and you want to know what a fair price would be. So you collect twenty other flats, with their size and their price. One has sixty square metres and costs two hundred and sixteen thousand. Another has eighty, and costs two hundred and eighty-six. Imagine a sheet of paper. To the right goes the size, and upwards goes the price. Each flat becomes a dot. The dots are scattered, but they clearly climb: the larger the flat, the higher the price. Could you lay a ruler through this cloud?

```text
 60 square metres: 216 thousand
 68 square metres: 304 thousand
 43 square metres: 204 thousand
 80 square metres: 286 thousand
```

## How wrong is a line?

![the distance from each dot to the line](images/how-wrong-is-a-line.svg)

*the distance from each dot to the line*

You can lay a ruler in many ways. Which one is best? We need a number that says how wrong a line is. For each flat, measure how far the dot lies above or below the line. Then square each of these distances, and take the average. Why square? Then a dot above and a dot below cannot cancel out, and a large mistake counts far more than a small one. This average is the loss. A flat line, which always says two hundred and fifty, has a loss of almost four thousand. A climbing line with three thousand for each square metre has about seven hundred.

```text
0 for each square metre, plus 250: loss 3,777
2 for each square metre, plus 100: loss 870
3 for each square metre, plus 40: loss 688
```

## The best line

![no other line is closer to the dots](images/the-best-line.svg)

*no other line is closer to the dots*

For a straight line, there is a direct way to the best one. You do not have to search. You look at two things: how size and price move together, and how much the size itself varies. Divide one by the other, and you have the slope. For our flats, each square metre more costs two point six thousand more, and the line starts at seventy-three. No other line in the world has a smaller loss for these dots. It is usually wrong by about twenty-three thousand, and it explains eighty-five percent of the differences in price. The rest is the kitchen, the view, or the neighbours.

```text
2.61 for each square metre, plus 73: loss 543
usually wrong by about 23 thousand; it explains 85% of the differences
```

## The same line, found downhill

![the line climbs towards the dots, step by step](images/the-same-line-found-downhill.svg)

*the line climbs towards the dots, step by step*

There is another way, and you already know it: walking downhill. We begin with a line that says zero for every flat. Its loss is enormous. We feel the slope of the loss, in two directions: what if the line were steeper, and what if it were higher? Then we take a small step. After three steps, the line already climbs. After ten, it is close. After thirty, it is the same as the exact one. So why do we need this, if there is a direct way? Because the direct way only exists for straight lines. For everything that comes later, walking downhill is all we have.

```text
after   0 steps: 0.00 for each square metre, plus    0, loss   61,252
after   1 steps: 0.52 for each square metre, plus   15, loss   39,397
after   3 steps: 1.27 for each square metre, plus   36, loss   16,458
after  10 steps: 2.33 for each square metre, plus   66, loss    1,243
after  30 steps: 2.61 for each square metre, plus   73, loss      543
after 200 steps: 2.61 for each square metre, plus   73, loss      543
```

## Ask the line

![between the smallest and the largest flat, the line can be trusted](images/ask-the-line.svg)

*between the smallest and the largest flat, the line can be trusted*

Now to your flat with seventy-five square metres. Go up to the line, and read off the price: about two hundred and seventy thousand. If somebody asks for three hundred and fifty, you may ask why. But be careful. What does the line say about a flat with zero square metres? Seventy-three thousand, for nothing at all! That is nonsense. The line knows only flats between thirty and one hundred and twenty square metres. Outside of that, it just keeps going, very sure of itself, and wrong. All models do that, even the largest.

```text
a flat with 75 square metres: about 269 thousand
a flat with 0 square metres: 73 thousand, which is nonsense
```

## One palace spoils everything

![one flat has changed the price of all others](images/one-palace-spoils-everything.svg)

*one flat has changed the price of all others*

Finally, somebody adds one more flat to the list: a palace for two million. What happens to the line? It is pulled up like a rope. Each square metre now seems to cost nine thousand in place of two point six, and your little flat would be worth four hundred and six thousand. One single dot has ruined everything. Why? Because we square the mistakes, and the palace makes a giant one. The line does all it can to make that one smaller. So before you calculate anything, draw the dots, and look at them.

```text
one flat for 2,000 thousand is added: 9.05 for each square metre; 75 square metres now cost 406
```

## What to remember

![two numbers that were learned from examples](images/what-to-remember.svg)

*two numbers that were learned from examples*

To sum up. Draw what you know as dots, and lay a line through them. The loss is the average of the squared distances, and the best line has the smallest loss. For a straight line, you can work it out directly, or you can walk downhill. The line has only two numbers: how steep it is, and where it starts. Trust it only where you have seen examples. And draw the dots first, because one palace can spoil it all. With these two numbers, you have built your first model that learns.

```text
2.61 for each square metre, plus 73: loss 543
usually wrong by about 23 thousand; it explains 85% of the differences
```

## Everything the demo prints

```text
Twenty flats
   60 square metres: 216 thousand
   68 square metres: 304 thousand
   43 square metres: 204 thousand
   80 square metres: 286 thousand

How wrong is a line
  0 for each square metre, plus 250: loss 3,777
  2 for each square metre, plus 100: loss 870
  3 for each square metre, plus 40: loss 688

The best line
  2.61 for each square metre, plus 73: loss 543
  usually wrong by about 23 thousand; it explains 85% of the differences

The same line, found downhill
  after   0 steps: 0.00 for each square metre, plus    0, loss   61,252
  after   1 steps: 0.52 for each square metre, plus   15, loss   39,397
  after   3 steps: 1.27 for each square metre, plus   36, loss   16,458
  after  10 steps: 2.33 for each square metre, plus   66, loss    1,243
  after  30 steps: 2.61 for each square metre, plus   73, loss      543
  after 200 steps: 2.61 for each square metre, plus   73, loss      543

A fair price
  a flat with 75 square metres: about 269 thousand
  a flat with 0 square metres: 73 thousand, which is nonsense

One palace
  one flat for 2,000 thousand is added: 9.05 for each square metre; 75 square metres now cost 406
```

[Back to the project](../README.md)
