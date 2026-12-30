# Direct Preference Training: the story

**Why hire a judge, if the guests have already said what they like? A waiter learns from them directly.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A waiter with habits

![he does not notice the difference](images/a-waiter-with-habits.svg)

*he does not notice the difference*

A new waiter comes to a restaurant. He has picked up his way of talking here and there. Hello, what would you like, please? That is lovely. But then he says, you want what, now? He does not notice the difference. In his head, there is only a table: which word usually comes after which one? He draws the next word from it, again and again, until the sentence is finished. That is a tiny language model. Its average kindness is below zero, so it does more harm than good. And the boss has no time to teach him any manners.

```text
what would you want now                      kindness -3
what do you like please                      kindness 2
hello you like now                           kindness 0
hello what do you like now now               kindness 0
```

## Which was nicer?

![why take the long way round?](images/which-was-nicer.svg)

*why take the long way round?*

But the guests have an opinion. The waiter says two things, and the guest only says which one was nicer. After sixty guests, we have sixty pairs. In the last project, we would now have trained a judge, who gives marks. After that, the waiter would have practised in front of the judge. But think about it for a moment. Everything that the judge could know is in these sixty pairs. So why take the long way round? The waiter can learn from the pairs directly.

```text
liked: what do you like please                  not so much: what would you want what
liked: what                                     not so much: what do you want now
liked: hello what now                           not so much: hello what would you want now you want what would you want
```

## Learn directly from it

![the nice one is to get a lead](images/learn-directly-from-it.svg)

*the nice one is to get a lead*

This is how it works. For each pair, we ask: how much more likely has the nice sentence become, compared with his old habits? And how much has the other one? The nice one is to have a lead. If it does not have one yet, we change the table a little: the words of the nice sentence get more, and those of the rude one get less. If the lead is already large, we leave it alone. After sixty rounds, the friendly question has risen from one and a half to thirteen percent. And the rude one has practically disappeared.

```text
after 60 rounds, the loss has fallen from 0.69 to 0.17
hello what would you like please: chance 1.5% before, 13.3% after
what do you want now: chance 1.6% before, 0.0% after
```

## How does he talk now?

![he uses nice words in new sentences](images/how-does-he-talk-now.svg)

*he uses nice words in new sentences*

We listen to him again. Hello, what do you like? Hello, you like, please? The grammar still limps a little, because his table only ever looks one word back. But he says hello, he says please, and the rude words have almost gone. His kindness has risen from below zero to more than two. And here is the best thing. He has never heard most of these sentences from a guest. He has understood which words are nice, and uses them in new sentences. Without any rule, without any judge, only from sixty small comparisons.

```text
hello you like please
hello you like please
what would you like now
hello what do you like
average kindness: -0.4 before, 2.2 after
```

## The leash

![kind, and still varied](images/the-leash.svg)

*kind, and still varied*

There is one number that decides how far he may go. We call it the leash. If it is very loose, he moves far away from his old habits. He is very kind, but he has only sixty-one different sentences left. If it is very tight, he stays closer to what he was. Then he has a hundred and eleven different ones, but he is a little less kind. Somewhere in between, it is best. You know people like that. If you want to please everybody, you end up saying the same three nice things all the time.

```text
leash 0.1: kindness  2.7, 2.0 away from the old habits,  61 different sentences
leash 1.0: kindness  2.8, 1.7 away from the old habits,  86 different sentences
leash 5.0: kindness  2.0, 0.9 away from the old habits, 111 different sentences
```

## What to remember

![straight from the guests to the waiter](images/what-to-remember.svg)

*straight from the guests to the waiter*

To sum up. If you have comparisons, you do not need a separate judge. For each pair, the liked sentence gets a lead over the other one, always compared with the old habits. The clearer the lead already is, the less changes. A leash decides how far the model may move away from what it was. This is so simple that today, very many language models are trained in this way. Our waiter only had a small table, though. In the next project, the small transformer with the sums does the same, and we see whether it can beat the judge.

```text
after 60 rounds, the loss has fallen from 0.69 to 0.17
hello what would you like please: chance 1.5% before, 13.3% after
what do you want now: chance 1.6% before, 0.0% after
```

## Everything the demo prints

```text
A waiter with habits
  what would you want now                      kindness -3
  what do you like please                      kindness 2
  hello you like now                           kindness 0
  hello what do you like now now               kindness 0

Which was nicer
  liked: what do you like please                  not so much: what would you want what
  liked: what                                     not so much: what do you want now
  liked: hello what now                           not so much: hello what would you want now you want what would you want

Learn directly from it
  after 60 rounds, the loss has fallen from 0.69 to 0.17
  hello what would you like please: chance 1.5% before, 13.3% after
  what do you want now: chance 1.6% before, 0.0% after

How he talks now
  hello you like please
  hello you like please
  what would you like now
  hello what do you like
  average kindness: -0.4 before, 2.2 after

The leash
  leash 0.1: kindness  2.7, 2.0 away from the old habits,  61 different sentences
  leash 1.0: kindness  2.8, 1.7 away from the old habits,  86 different sentences
  leash 5.0: kindness  2.0, 0.9 away from the old habits, 111 different sentences
```

[Back to the project](../README.md)
