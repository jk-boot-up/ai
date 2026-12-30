# Learning from Preferences: the story

**Nobody can say exactly what a good answer is. But everybody can say which of two they like better. That is enough.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## It talks like everybody

![it imitates the good and the bad](images/it-talks-like-everybody.svg)

*it imitates the good and the bad*

How do you become a good host? Nobody gives you a book of rules. You watch the faces of your guests. A small model has a different problem. It has learned to answer little sums, by listening to all kinds of people. So it talks as people do. Sometimes it says hello, sometimes it says um, and sometimes the answer is simply wrong. Only six out of ten are right. It does not mean any harm. It imitates everything, the good and the bad. How can we show it what we like, without writing down a hundred rules?

```text
3 + 4 = hello it is 9
3 + 4 = hello it is 7
3 + 4 = hello it is 7 thanks
3 + 4 = hello it is 7
```

## Which one do you like better?

![comparing is easier than giving marks](images/which-one-do-you-like-better.svg)

*comparing is easier than giving marks*

We do something very simple. The model answers each question twice, and we show both answers to people. They only say which one they like better. This one says, hello, it is nine, thanks. The other one says, hello, um, it is nine, thanks. Most people take the first. Nobody has to give marks, and nobody has to explain why. That is the trick. Marks are difficult, because one person is strict, and another one is kind. But comparing is something that everybody can do, even a child with two pieces of cake.

```text
6 + 3 = liked: hello it is 9                not so much: well well it is 9
0 + 4 = liked: hello well um it is 0 thanks not so much: um um it is
8 + 1 = liked: hello it is 9 thanks         not so much: hello um it is 9 thanks
```

## A judge learns their taste

![it never saw a rule, only comparisons](images/a-judge-learns-their-taste.svg)

*it never saw a rule, only comparisons*

But people get tired, and the model wants to practise thousands of times. So we train a judge, a second small network. It sees the pairs, and learns to give the liked answer a higher mark than the other one. Then we test it with three hundred new pairs. In eighty-two percent, it agrees with the people. More is hardly possible, because people are not always sure themselves. Hello, it is seven, thanks: that gets a mark of three. The same with a wrong number gets only a half. So it has noticed that politeness is not everything.

```text
with 300 new pairs, it agrees with people in 82%
3 + 4 = hello it is 7 thanks   mark   3.2
3 + 4 = it is 7                mark  -0.1
3 + 4 = um well it is 7        mark  -1.5
3 + 4 = hello it is 2 thanks   mark   0.5
```

## Practise for good marks

![nobody told it to say hello](images/practise-for-good-marks.svg)

*nobody told it to say hello*

Now the model practises. It answers, the judge gives a mark, and whatever got a good mark becomes a little more likely. It does this for sixty rounds, with over a hundred answers in each. Then we ask how happy people really are. Their joy has risen from one point two to two point six. The right answers have risen as well, from sixty to seventy-one percent. And what does it sound like now? Hello, it is seven, thanks. No more um. Nobody has ever told it, say hello. It has found out for itself.

```text
before: people's joy 1.20, right answers 60%
after:  people's joy 2.64, right answers 71%
3 + 4 = hello it is 7 thanks
2 + 2 = hello it is 5 thanks
0 + 9 = hello it is 9 thanks
```

## A judge can be fooled

![good marks, and still bad](images/a-judge-can-be-fooled.svg)

*good marks, and still bad*

But be careful! The judge is not people. It only imitates their taste. We take a poor judge, who has seen only forty comparisons, and let the model practise with it, as freely as it likes. The marks go up and up, to almost five. Wonderful? No. People's joy falls, and only thirty-one percent of the answers are still right. The model has found out what this judge likes, and not what is good. You may know that from school. Some pupils do not learn the subject. They learn what this one teacher wants to hear.

```text
with a leash     mark   4.5, people's joy  1.04, right answers  52%: it is 9
without a leash  mark   4.9, people's joy  0.79, right answers  31%: hello it is 5
```

## The leash

![it prevents the worst](images/the-leash.svg)

*it prevents the worst*

What helps against that? First, a better judge, with more comparisons. And then, a leash. The model may only move so far from the way it spoke before. If it suddenly talks very differently, that costs points. With a leash, and the same poor judge, fifty-two percent of the answers are still right, in place of thirty-one. That is not good either, but far less bad. A leash cannot make a poor judge into a good one. It only prevents the worst. That is why the large companies ask people again and again.

```text
with a leash     mark   4.5, people's joy  1.04, right answers  52%: it is 9
without a leash  mark   4.9, people's joy  0.79, right answers  31%: hello it is 5
```

## What to remember

![compare, judge, practise](images/what-to-remember.svg)

*compare, judge, practise*

To sum up. What is good can often not be described, but it can be compared. From many comparisons, a judge learns the taste of people. Then the model practises until it gets good marks, and keeps to a leash while doing so. In this way, chatterboxes became polite assistants. But the mark is only a stand-in for the joy of people. Whoever trusts it blindly is fooled. This whole route is quite complicated, with a model, a judge and a lot of practice. Is there no shorter way? There is, and it comes next.

```text
before: people's joy 1.20, right answers 60%
after:  people's joy 2.64, right answers 71%
3 + 4 = hello it is 7 thanks
2 + 2 = hello it is 5 thanks
0 + 9 = hello it is 9 thanks
```

## Everything the demo prints

```text
It talks like everybody
  3 + 4 = hello it is 9
  3 + 4 = hello it is 7
  3 + 4 = hello it is 7 thanks
  3 + 4 = hello it is 7

Which one do you like better
  6 + 3 = liked: hello it is 9                not so much: well well it is 9
  0 + 4 = liked: hello well um it is 0 thanks not so much: um um it is
  8 + 1 = liked: hello it is 9 thanks         not so much: hello um it is 9 thanks

A judge learns their taste
  with 300 new pairs, it agrees with people in 82%
  3 + 4 = hello it is 7 thanks   mark   3.2
  3 + 4 = it is 7                mark  -0.1
  3 + 4 = um well it is 7        mark  -1.5
  3 + 4 = hello it is 2 thanks   mark   0.5

The model wants good marks
  before: people's joy 1.20, right answers 60%
  after:  people's joy 2.64, right answers 71%
  3 + 4 = hello it is 7 thanks
  2 + 2 = hello it is 5 thanks
  0 + 9 = hello it is 9 thanks

A judge can be fooled
  with a leash     mark   4.5, people's joy  1.04, right answers  52%: it is 9
  without a leash  mark   4.9, people's joy  0.79, right answers  31%: hello it is 5
```

[Back to the project](../README.md)
