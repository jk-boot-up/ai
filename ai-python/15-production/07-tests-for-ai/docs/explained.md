# A Change That May Not Make Things Worse: the story

**Somebody shortens the instructions for a model. It looks harmless. Who notices that something is broken now?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A prompt is a program

![a few sentences decide what the shop does](images/a-prompt-is-a-program.svg)

*a few sentences decide what the shop does*

A shop gets many letters. A model reads them, and says two things about each: which order is it about, and what does the customer want? Its instructions are only three sentences long. The lamp from my order does not suit me, I would like to send it back. The model says: return, and gives the right number. Good. These three sentences do not look like a program, but they are one. If somebody changes them, the shop behaves differently the next morning. With a normal program, nobody would dare to do that without a test. With a few sentences, people do it all the time.

```text
Read the letter of a customer. order: the number of the order, or none. wish: what the customer wants.
The lamp from order 5120 does not suit me, I would like to send it back. -> 5120, return
```

## Twelve letters with an answer

![seven of twelve, and now we know it](images/twelve-letters-with-an-answer.svg)

*seven of twelve, and now we know it*

So we need an exam. Twelve letters, and for each of them, the right answer, written down by a person. There are easy ones, and nasty ones. Do not cancel my order, I still want it. In there, you find the word cancel, and it means the opposite. Or: I am forty-five years old, and looking for a job. That is not an order number. Four of the letters are special. They must never go wrong, because a mistake would be really expensive there. The old version takes the exam, and gets seven of twelve. That is not brilliant. But now we know where we stand.

```text
12 letters, and 4 of them must never go wrong
the old version: 7 of 12, 744 pieces read
```

## A harmless change

![it worked with one letter, but not with twelve](images/a-harmless-change.svg)

*it worked with one letter, but not with twelve*

Somebody in the team wants to save money. The instructions are read with every letter, so why not make them shorter? Order and wish, question mark. The model will understand what we mean. And indeed, much less has to be read. He tries it with one letter, and it works. But at the gate, all twelve are asked. Now only six are right. And among the wrong ones, there is the man who is looking for a job. The gate says: stop. It also says why, and that is important. Without it, the shop would have sent him who knows what.

```text
the new version: 6 of 12, 492 pieces read
better in 0, worse in 1
the gate: stop
  must never go wrong: Hello, I am 45 years old and looking for a job with you.
  only 6 right, and it was 7 before
```

## A careful change

![better on average, and still not good enough](images/a-careful-change.svg)

*better on average, and still not good enough*

Next, somebody takes more trouble. For every wish, the instructions now explain exactly what is meant. The exam says eight of twelve. That is one more than before! So let it in? The gate says: stop. Look more closely. Two letters are better, and one has become worse. And it is one of the four: do not cancel my order. The model now thinks that the customer wants to send it back. On average, this version is better. But for this one customer, it is a disaster. An average hides such things. A surgeon who is good on average is not enough for you, either.

```text
the new version: 8 of 12, 1,380 pieces read
better in 2, worse in 1
the gate: stop
  must never go wrong: Do NOT cancel order 8080, I still want it! I only want to know when it comes.
```

## With examples

![the gate opens](images/with-examples.svg)

*the gate opens*

The third attempt. This time, the instructions contain a few examples. Not the letters from the exam, but similar ones, each with its answer. Do not cancel, I am only asking when it will be here. That means: where is it. And look at that. Twelve of twelve are right. Five have become better, and none is worse. The gate opens. This version has to read more than three times as much as the old one, so it costs a little more. But now you can decide that with your eyes open, because you know what you get for it.

```text
the new version: 12 of 12, 2,664 pieces read
better in 5, worse in 0
the gate: come in
```

## Letters nobody has seen

![not learned by heart, but understood](images/letters-nobody-has-seen.svg)

*not learned by heart, but understood*

Twelve of twelve sounds almost too good. Perhaps the examples just happen to fit this exam? There is only one way to find out. We take six new letters that nobody had looked at while improving. Please do not send my order any more, we are moving abroad. That is a cancellation, although the word does not occur. The old version gets three of the six. The new one gets all of them. So it has really understood something, and not just learned the exam by heart. From now on, these six belong to the exam, and it grows a little with every surprise.

```text
old: 3 of 6
examples: 6 of 6
from now on, they belong to the exam: 18 letters
```

## What to remember

![better in all, and never worse where it hurts](images/what-to-remember.svg)

*better in all, and never worse where it hurts*

To sum up. A few sentences to a model are a program, and they need tests. Collect letters with the right answers, and mark those that must never go wrong. Let every new version pass through the same gate, and look at what has become better and what has become worse, and not only at the sum. Check with letters that nobody has seen before. And every mistake that is found goes into the exam. All of this runs on one small computer. But where do the large models come from, and what if one computer is not enough for their training?

```text
the new version: 8 of 12, 1,380 pieces read
better in 2, worse in 1
the gate: stop
  must never go wrong: Do NOT cancel order 8080, I still want it! I only want to know when it comes.
```

## Everything the demo prints

```text
A prompt is a program
  Read the letter of a customer. order: the number of the order, or none. wish: what the customer wants.
  The lamp from order 5120 does not suit me, I would like to send it back. -> 5120, return

Twelve letters with the right answer
  12 letters, and 4 of them must never go wrong
  the old version: 7 of 12, 744 pieces read

A harmless change
  the new version: 6 of 12, 492 pieces read
  better in 0, worse in 1
  the gate: stop
    must never go wrong: Hello, I am 45 years old and looking for a job with you.
    only 6 right, and it was 7 before

A careful change
  the new version: 8 of 12, 1,380 pieces read
  better in 2, worse in 1
  the gate: stop
    must never go wrong: Do NOT cancel order 8080, I still want it! I only want to know when it comes.

With examples
  the new version: 12 of 12, 2,664 pieces read
  better in 5, worse in 0
  the gate: come in

Letters that nobody has seen
  old: 3 of 6
  examples: 6 of 6
  from now on, they belong to the exam: 18 letters
```

[Back to the project](../README.md)
