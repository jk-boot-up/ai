# Saving Calls: the story

**A swimming pool gets the same questions every day. Remembering the answers saves money, until somebody is sent to a closed door on Sunday.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The same questions, every day

![ten questions, ten calls](images/the-same-questions-every-day.svg)

*ten questions, ten calls*

You run the website of a swimming pool. What does a ticket cost? When do you open on Saturday? Are dogs allowed? A language model answers, and it does so well, because we have given it all the facts. But in one day, the price is asked four times, each time a little differently. And each time, the model thinks about it from the beginning, and sends its little bill. Ten questions, ten calls. A person at the counter would know the answer by heart after the second time. Can our program do that too?

```text
What does a ticket cost?         A ticket costs 6 euros for adults and 3 euros for children.
When do you open on Saturday?    You open on Saturday from 9 to 20.
what does a ticket cost          A ticket costs 6 euros for adults and 3 euros for children.
Are dogs allowed?                Dogs are not allowed.
10 questions, 10 calls
```

## Learning by heart

![three saved, and none of them wrong](images/learning-by-heart.svg)

*three saved, and none of them wrong*

We put a memory in front of the model. If a question comes for the first time, it is passed on, and the answer is noted down. If it comes again, the note is enough. Capital letters and question marks make no difference. That is a small map in Java, and it takes about ten lines. So that it does not grow for ever, whatever was not needed for the longest time has to go. Of ten questions, three are saved now. That is not bad for so little work. And it is completely safe, because the same question really does have the same answer.

```text
10 questions, 7 calls, 3 saved
```

## Is it the same question?

![near on the map, near in meaning](images/is-it-the-same-question.svg)

*near on the map, near in meaning*

But, what does a ticket cost, and how much is a ticket, are the same for a person. For our memory, they are two strangers. Here, a small second model helps. It puts each sentence on a map of meanings. What means nearly the same lies close together. We measure how similar two questions are. One would mean: the same direction. The two about the price get zero point nine five. Wonderful! The price and the opening hours get zero point one three, so they are far apart. This looks as if we could simply draw a line. Doesn't it?

```text
0.95  What does a ticket cost?  /  How much is a ticket?
0.72  Are dogs allowed?  /  Can I bring my dog?
0.93  When do you open on Saturday?  /  When do you open on Sunday?
0.13  When do you open on Saturday?  /  What does a ticket cost?
```

## Saturday is not Sunday

![the wrong pair is nearer than the right one](images/saturday-is-not-sunday.svg)

*the wrong pair is nearer than the right one*

Now look at another pair. When do you open on Saturday, and when do you open on Sunday? They get zero point nine three. Almost the same sentence, only one word is different. But exactly this word decides everything! And then the dogs. Are dogs allowed, and, can I bring my dog? That is the same question, and it gets only zero point seven two. So the wrong pair is nearer together than the right one. Wherever you draw the line, something is on the wrong side. There is no good number here.

```text
0.95  What does a ticket cost?  /  How much is a ticket?
0.72  Are dogs allowed?  /  Can I bring my dog?
0.93  When do you open on Saturday?  /  When do you open on Sunday?
0.13  When do you open on Saturday?  /  What does a ticket cost?
```

## A wrong answer that sounds right

![count the savings, and the mistakes](images/a-wrong-answer-that-sounds-right.svg)

*count the savings, and the mistakes*

We try it all the same. If we are strict, almost nothing is saved, even less than with the simple memory. If we are more generous, only four calls are left. What a success! But one customer asks about Sunday, and gets to hear: open on Saturday from nine to twenty. If they do not read carefully, they are standing in front of a closed door on Sunday, with two children and a rubber duck. The program notices nothing. It proudly reports six saved calls. That is why the number of savings alone is never enough. Always count the wrong ones, too.

```text
near enough at 0.95: 8 calls, 2 saved, 0 wrong
near enough at 0.80: When do you open on Sunday? You open on Saturday from 9 to 20.
near enough at 0.80: 4 calls, 6 saved, 1 wrong
near enough at 0.60: When do you open on Sunday? You open on Saturday from 9 to 20.
near enough at 0.60: 3 calls, 7 saved, 1 wrong
```

## When to forget

![what is remembered also has to be forgotten](images/when-to-forget.svg)

*what is remembered also has to be forgotten*

There is another danger, and it concerns both memories. What if the ticket costs seven euros tomorrow? Then the memory goes on saying six, friendly and wrong. So every note needs an end. It may expire after an hour, or you clear everything when the facts change. And one more thing. Our pool gives everybody the same answers. But as soon as somebody asks about their own booking, the answer must never go into a common memory. Otherwise, the next person reads it. Common things are remembered in common. Personal things are not.

```text
10 questions, 7 calls, 3 saved
```

## What to remember

![remember what is common, forget what is old](images/what-to-remember.svg)

*remember what is common, forget what is old*

To sum up. Many questions come again, and an answer that is remembered costs nothing. Start with the same question. It is simple, fast, and never wrong as long as the facts stay the same. The similar question saves more, but near on the map does not always mean the same answer. Measure with your own questions, count the wrong ones, and leave it if there is no safe limit. Forget when the facts change. And keep personal answers out of it. The best call is one that you do not need, but only if the answer is right.

```text
near enough at 0.95: 8 calls, 2 saved, 0 wrong
near enough at 0.80: When do you open on Sunday? You open on Saturday from 9 to 20.
near enough at 0.80: 4 calls, 6 saved, 1 wrong
near enough at 0.60: When do you open on Sunday? You open on Saturday from 9 to 20.
near enough at 0.60: 3 calls, 7 saved, 1 wrong
```

## Everything the demo prints

```text
Always asking
  What does a ticket cost?         A ticket costs 6 euros for adults and 3 euros for children.
  When do you open on Saturday?    You open on Saturday from 9 to 20.
  what does a ticket cost          A ticket costs 6 euros for adults and 3 euros for children.
  Are dogs allowed?                Dogs are not allowed.
  10 questions, 10 calls

The same question
  10 questions, 7 calls, 3 saved

How similar are they?
  0.95  What does a ticket cost?  /  How much is a ticket?
  0.72  Are dogs allowed?  /  Can I bring my dog?
  0.93  When do you open on Saturday?  /  When do you open on Sunday?
  0.13  When do you open on Saturday?  /  What does a ticket cost?

A similar question
  near enough at 0.95: 8 calls, 2 saved, 0 wrong
  near enough at 0.80: When do you open on Sunday? You open on Saturday from 9 to 20.
  near enough at 0.80: 4 calls, 6 saved, 1 wrong
  near enough at 0.60: When do you open on Sunday? You open on Saturday from 9 to 20.
  near enough at 0.60: 3 calls, 7 saved, 1 wrong
```

[Back to the project](../README.md)
