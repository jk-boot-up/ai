# Explaining a Decision: the story

**Nineteen out of a hundred, says the model. So, no loan. But why? A number is not an answer that anybody can accept.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Turned down

![the computer decided that, they say](images/turned-down.svg)

*the computer decided that, they say*

Ben would like to have a loan. He earns two thousand seven hundred euros, has five thousand in savings, and four thousand five hundred in debts, and he has been in his job for one year. The model of the bank gives him nineteen points out of a hundred. He would need fifty. So, no loan. Why not? asks Ben. The person at the counter shrugs their shoulders, and says, the computer decided that. Would you be satisfied with this? The computer cannot explain itself. But we can ask it as often as we like. And by asking cleverly, we find the reason.

```text
income 2,700, savings 5,000, debts 4,500, years in the job 1
the model says 19 of 100, and from 50 on, there is a loan
the average of all people is 45
```

## Hide one thing at a time

![added up, it is too much](images/hide-one-thing-at-a-time.svg)

*added up, it is too much*

The first idea is quite simple. We cover one line of the form, and ask again. How would the answer be if the bank did not know Ben's income? Then we cover his savings, then his debts, and then the years in his job. If the answer changes a lot, this line was important. The years in the job stand out: minus twenty-six. But something is wrong. If we add everything up, we get minus thirty-six. In truth, Ben is only twenty-five below the average. We have counted something twice, because some things only have an effect together.

```text
income              -5.7
savings             -2.9
debts               -1.5
years in the job   -26.3
together -36.3, but the difference from the average is -25.2
```

## Share it out fairly

![every order, and then the average](images/share-it-out-fairly.svg)

*every order, and then the average*

Four friends carry a cupboard up the stairs, and get some money for it. How do you share it fairly? You could let them come one after the other, and see how much each one helps when they join. But whoever comes last looks more important than they are. So we go through every possible order, and take the average. We do the same with the four lines on the form. Now it adds up exactly to twenty-five. The short time in the job costs Ben twenty-two points. And his debts even help him a little, because most other people have more.

```text
income              -3.6
savings             -2.1
debts               +2.5
years in the job   -22.1
together -25.2, exactly the difference
```

## What would have to be different?

![the reason is one thing, and the way out another](images/what-would-have-to-be-different.svg)

*the reason is one thing, and the way out another*

These numbers are nice, says Ben, but what am I supposed to do? That is the most useful question of all. So we turn one line at a time, step by step, until the answer becomes a yes. If he paid back his debts down to one thousand euros, he would get the loan. An income of three thousand seven hundred would also be enough. More savings alone do not help. And waiting for longer in the job alone is not quite enough, either. Now Ben has a plan. Notice that this advice is quite different from the reason. The reason was his job, and the way out is his debts.

```text
income            3,700 would be enough
savings           alone, this does not help
debts             1,000 would be enough
years in the job  alone, this does not help
```

## Is it the same for everybody?

![last for everybody, but first for Ben](images/is-it-the-same-for-everybody.svg)

*last for everybody, but first for Ben*

Ben failed because of the short time in his job. Is this the most important thing for the bank? We share out the points for sixty people, and take the average. Debts and income come first, with about thirteen points each. Savings are in third place. And the years in the job come last, with less than five! For most people, they hardly matter. But for Ben, they decided everything. So if the bank says, what counts for us is mainly income and debts, then that is true on average, and still wrong for Ben. A person is not an average.

```text
debts             moves the answer by 13.1 on average
income            moves the answer by 13.0 on average
savings           moves the answer by 8.5 on average
years in the job  moves the answer by 4.7 on average
```

## What to remember

![it explains the model, and not the world](images/what-to-remember.svg)

*it explains the model, and not the world*

To sum up. A model that only gives a number can still be asked. Hiding one thing at a time is quick, but it does not add up. Fair shares go through every order, and add up exactly. The most helpful question is what would have to be different. And what matters on average need not matter for you. But do not forget: all of this explains the model, and not the world. If the model is unfair, you now know how it is unfair, and that is worth a lot. In the next version, a library works out the shares, even with many columns.

```text
income              -3.6
savings             -2.1
debts               +2.5
years in the job   -22.1
together -25.2, exactly the difference
```

## Everything the demo prints

```text
Turned down
  income 2,700, savings 5,000, debts 4,500, years in the job 1
  the model says 19 of 100, and from 50 on, there is a loan
  the average of all people is 45

Hide one thing at a time
  income              -5.7
  savings             -2.9
  debts               -1.5
  years in the job   -26.3
  together -36.3, but the difference from the average is -25.2

Share it out fairly
  income              -3.6
  savings             -2.1
  debts               +2.5
  years in the job   -22.1
  together -25.2, exactly the difference

What would have to be different
  income            3,700 would be enough
  savings           alone, this does not help
  debts             1,000 would be enough
  years in the job  alone, this does not help

The same for everybody
  debts             moves the answer by 13.1 on average
  income            moves the answer by 13.0 on average
  savings           moves the answer by 8.5 on average
  years in the job  moves the answer by 4.7 on average
```

[Back to the project](../README.md)
