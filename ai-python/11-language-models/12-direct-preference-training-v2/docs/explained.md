# Direct Preference Training with PyTorch: the story

**The same small model, and the same people, but no judge. Is the short cut just as good?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The same people, the same pairs

![straight to the model, with no judge](images/the-same-people-the-same-pairs.svg)

*straight to the model, with no judge*

You remember the small model that answers sums, sometimes politely, sometimes with an um, and often wrongly. People have compared its answers. Hello, it is four, thanks: they like that. Um, it is two: not so much. We have about two thousand such pairs. Last time, a judge learned from them, and then the model practised for the judge. That was like a driving lesson with a teacher beside you. This time, we give the pairs straight to the model. It only looks at old answers, and never has to give one while it is learning.

```text
6 + 3 = liked: hello it is 9 thanks         not so much: well well it is 3 thanks
0 + 4 = liked: hello it is 4 thanks         not so much: um it is 2
8 + 1 = liked: hello it is 9 thanks         not so much: hello it is 9
```

## How good is the short cut?

![shorter, and even better here](images/how-good-is-the-short-cut.svg)

*shorter, and even better here*

After one hundred and twenty short steps, we compare. Before, people's joy was at one point two. Now it is two point nine. With the judge, it had been two point six. And the right answers? They have gone up from sixty to eighty-five percent. With the judge, it was seventy-one. So the short cut is not only shorter here, it is even better. Why? The judge had made mistakes of its own, and the model had learned these as well. If you leave out a stop on the way, nothing can get lost there.

```text
before  people's joy 1.20, right answers 60%, 0.0 away from the old model
after   people's joy 2.91, right answers 85%, 2.4 away from the old model
3 + 4 = hello it is 7 thanks
2 + 2 = hello it is thanks
0 + 9 = hello it is 9 thanks
```

## What has become likelier?

![the chances are shared out anew](images/what-has-become-likelier.svg)

*the chances are shared out anew*

Let us look inside. How likely are certain answers to three plus four? The polite and correct one had about four percent before, and now it has sixty-three. The short one, it is seven, has fallen from twelve percent to almost nothing. That one was right, too, but people liked the polite one better. The answers with um have disappeared, and so have the wrong ones. So the chances have simply been shared out anew. The model has not learned anything new about sums. It has learned which of its many answers we want to hear.

```text
3 + 4 = hello it is 7 thanks    4.4% ->  62.8%
3 + 4 = it is 7                12.0% ->   0.6%
3 + 4 = um it is 7              3.8% ->   0.0%
3 + 4 = it is 2                 0.3% ->   0.0%
```

## How many comparisons?

![the first few hundred bring the most](images/how-many-comparisons.svg)

*the first few hundred bring the most*

How many pairs does it take? With only fifty, joy hardly rises, and fewer answers are right than before. There is too much chance in them. With three hundred, it is already very good: a joy of two point six, and seventy-six percent right. With all two thousand, a little more is added. So the first few hundred bring the most. For large models, people usually collect some ten thousand pairs. That is a lot of work, but far less than writing just as many good answers. After all, comparing takes only a few seconds.

```text
   50 pairs: people's joy 1.38, right answers 54%
  300 pairs: people's joy 2.61, right answers 76%
2,002 pairs: people's joy 2.91, right answers 85%
```

## A loose and a tight leash

![the best place lies in between](images/a-loose-and-a-tight-leash.svg)

*the best place lies in between*

And the leash? If it is very loose, the model moves far away from its old self. Joy is good, but only sixty-nine percent of the answers are right. If it is very tight, it hardly moves at all. The answers are right, but joy only comes to two. In between lies the best place. It is a bit like walking a dog. If the leash is too long, it runs into the road. If it is too short, it never sees anything of the world. You have to try out where the right length is.

```text
leash 0.03 people's joy 2.71, right answers 69%,  3.9 away from the old model
leash 0.3  people's joy 2.91, right answers 85%,  2.4 away from the old model
leash 3.0  people's joy 2.05, right answers 83%,  0.3 away from the old model
```

## What to remember

![two models, many pairs, and a leash](images/what-to-remember.svg)

*two models, many pairs, and a leash*

To sum up. For learning from comparisons, two models are enough: the one that learns, and a copy of the old one. The liked answers get a lead, and a leash keeps everything within limits. It is quick, simple, and with good pairs, at least as good as the long way with a judge. But one thing is missing. The model only learns to choose among answers that it already knows. It does not discover anything new. For questions with a clear result, there is a way for that, and it leads to models that think.

```text
before  people's joy 1.20, right answers 60%, 0.0 away from the old model
after   people's joy 2.91, right answers 85%, 2.4 away from the old model
3 + 4 = hello it is 7 thanks
2 + 2 = hello it is thanks
0 + 9 = hello it is 9 thanks
```

## Everything the demo prints

```text
Pairs of answers
  6 + 3 = liked: hello it is 9 thanks         not so much: well well it is 3 thanks
  0 + 4 = liked: hello it is 4 thanks         not so much: um it is 2
  8 + 1 = liked: hello it is 9 thanks         not so much: hello it is 9

Without a judge
  before  people's joy 1.20, right answers 60%, 0.0 away from the old model
  after   people's joy 2.91, right answers 85%, 2.4 away from the old model
  3 + 4 = hello it is 7 thanks
  2 + 2 = hello it is thanks
  0 + 9 = hello it is 9 thanks

What has become likelier
  3 + 4 = hello it is 7 thanks    4.4% ->  62.8%
  3 + 4 = it is 7                12.0% ->   0.6%
  3 + 4 = um it is 7              3.8% ->   0.0%
  3 + 4 = it is 2                 0.3% ->   0.0%

How many comparisons
     50 pairs: people's joy 1.38, right answers 54%
    300 pairs: people's joy 2.61, right answers 76%
  2,002 pairs: people's joy 2.91, right answers 85%

A loose and a tight leash
  leash 0.03 people's joy 2.71, right answers 69%,  3.9 away from the old model
  leash 0.3  people's joy 2.91, right answers 85%,  2.4 away from the old model
  leash 3.0  people's joy 2.05, right answers 83%,  0.3 away from the old model
```

[Back to the project](../README.md)
