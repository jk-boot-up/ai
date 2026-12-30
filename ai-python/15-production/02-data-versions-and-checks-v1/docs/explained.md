# Data Versions and Checks: the story

**Overnight, a small bakery earns twenty-five times as much as before. Nobody has baked more bread. One till has begun to count in cents.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Four quiet days

![always right, so nobody looks any more](images/four-quiet-days.svg)

*always right, so nobody looks any more*

A small bakery has four tills. Every evening, they send their sales: which till, what kind of thing, the price, and how many pieces. A program adds it all up, and a model works out from it how much to bake tomorrow. For four days, everything is quiet. The takings are between two thousand five hundred and two thousand nine hundred euros. Nobody looks at the numbers any more, because they are always right. That is how trust begins, and unfortunately, also how trouble begins. For what the program gets to eat, nobody has ever checked.

```text
takings: 2,868, 2,805, 2,822, 2,588 euros
```

## The day the data changed

![wrong, but without any error message](images/the-day-the-data-changed.svg)

*wrong, but without any error message*

On the fifth day, the bakery takes in seventy-one thousand euros. Twenty-five times as much as usual! Has the whole town bought cake? No. During the night, one till got a new program, and since then, it has been sending its prices in cents. A roll for sixty cents now costs sixty euros, on paper. And there was no error message. Sixty is a perfectly good number. The program added it up diligently, and the model now wants to bake a mountain of bread. That is the nasty thing about data. If a program breaks, it is loud. If data break, it stays quiet.

```text
takings on day 5: 71,012 euros
no error message, and all programs are running
```

## A guard at the door

![whoever is strange has to wait outside, with a reason](images/a-guard-at-the-door.svg)

*whoever is strange has to wait outside, with a reason*

So we put a guard at the door. It has looked at sixteen hundred good rows, and has learned what is normal: which columns there are, which kinds of things, and how high a price can be. Now it looks at each new row. Sixty euros for a roll? You wait outside. A sale without any kind? You wait outside, too. On day four, everybody may come in. On day five, ninety-nine rows have to wait, and for each one, the guard says why. That matters, because something is wrong does not help anybody. The price is too high does help.

```text
learned from 1,600 good rows: a price lies between 0.21 and 4.18
day 4: 0 rows have to wait outside
day 5: 99 rows have to wait outside
  price is out of range: 99
  kind is missing: 23
```

## Stop, or let it through?

![a slip may wait, but a flood stops everything](images/stop-or-let-it-through.svg)

*a slip may wait, but a flood stops everything*

What do we do with the ninety-nine? We could simply leave them out, and go on with the others. With two or three rows, that would be fine. But here, it is a quarter of all the sales. If we left them out, the takings would be much too small, and that is just as wrong. So the guard has a second rule. If more than one in twenty is bad, everything stops, and a person has to have a look. And this person finds the cause within a minute, because all the bad rows come from till number three. One phone call, and the case is solved.

```text
25% are bad, more than 5%, so everything stops: yes
they all come from till 3
```

## Every state has a name

![never write over the original](images/every-state-has-a-name.svg)

*never write over the original*

Now we repair the data, and turn the cents into euros. But stop, we do not write over the original! Perhaps we make a mistake while repairing, and then it would be gone for ever. So every state goes into an archive, and gets a name. We work out the name from the content, like a fingerprint. If one single number changes, the name is a different one. And if somebody brings the same data again, the name is the same, and we do not have to keep them twice. Now you can say exactly with which data your model has learned, even a year later.

```text
1c1cafbd  as delivered: 71,012 euros
9c9b39e6  cents turned into euros: 2,499 euros
keep the same again: 1c1cafbd, still 2 states in the archive
```

## What is different?

![lay both side by side](images/what-is-different.svg)

*lay both side by side*

Finally, we lay both states side by side, and ask what is different. Nothing is new. Seventy-six rows were changed, those are the prices. And twenty-three have gone, because nobody knows what was sold there. That is honest. We can see what the repair has cost us, and so can everybody else. Then the guard looks at the repaired data once more. Nobody has to wait outside. The takings are two thousand five hundred euros, a little less than usual, because of the missing rows. The bakery is not rich after all. But it does not bake a mountain of bread, either.

```text
new: 0, gone: 23, changed: 76
after the repair, 0 rows have to wait outside
```

## What to remember

![trust is good, and a guard is better](images/what-to-remember.svg)

*trust is good, and a guard is better*

To sum up. Data break silently, so check them before anybody uses them. A guard learns from good days what is normal, and says for each bad row what is wrong. Let single slips wait outside, but if there are many, stop everything, and ask a person. Keep every state under its own name, and never write over the original. Then you can always go back, and see what has changed. Our guard is home-made. In the next version, a finished library does this, and its rules can be read like a contract.

```text
learned from 1,600 good rows: a price lies between 0.21 and 4.18
day 4: 0 rows have to wait outside
day 5: 99 rows have to wait outside
  price is out of range: 99
  kind is missing: 23
```

## Everything the demo prints

```text
Four quiet days
  takings: 2,868, 2,805, 2,822, 2,588 euros

The day the data changed
  takings on day 5: 71,012 euros
  no error message, and all programs are running

A guard at the door
  learned from 1,600 good rows: a price lies between 0.21 and 4.18
  day 4: 0 rows have to wait outside
  day 5: 99 rows have to wait outside
    price is out of range: 99
    kind is missing: 23

Stop or let through
  25% are bad, more than 5%, so everything stops: yes
  they all come from till 3

Every state has a name
  1c1cafbd  as delivered: 71,012 euros
  9c9b39e6  cents turned into euros: 2,499 euros
  keep the same again: 1c1cafbd, still 2 states in the archive

What is different
  new: 0, gone: 23, changed: 76
  after the repair, 0 rows have to wait outside
```

[Back to the project](../README.md)
