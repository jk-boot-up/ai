# Answers from Documents: the story

**Which day is the garbage collected? On Mondays, says the model, in a friendly voice. It has made that up. With the folder in front of it, it says Tuesday.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Without any papers

![friendly, sure, and made up](images/without-any-papers.svg)

*friendly, sure, and made up*

You are staying in a holiday home, and you ask the help desk: which day is the garbage collected? The language model says: the garbage is collected on Mondays. It sounds friendly and sure. But how does it know that? It has never seen this house. It has simply made up something that sounds likely. In truth, it is Tuesday, and on Monday, you would stand there with your bag for nothing. We ask twelve such questions. Only one answer is right, and that was luck. A model that knows nothing about your house does not say so by itself. It just goes on talking.

```text
Which day is the garbage collected?
The garbage is collected on Mondays.
right: 1 of 12
```

## Look it up first

![different words, but the same meaning](images/look-it-up-first.svg)

*different words, but the same meaning*

There is a folder in the house, with seven pages. So before the model says anything, we look it up. The question says garbage, and the page says rubbish. A search for the same letters would find nothing. But our search looks for meaning, and it brings the page about rubbish straight away. We try all twelve questions, in the words of the guests. It is freezing in here. The wifi has stopped working. Each time, the right page comes first. So this part works perfectly. We take the two nearest pages, and put them on the desk.

```text
the nearest pages: Rubbish, Departure
the page with the answer comes first: 12 of 12
```

## And only then answer

![the right page, at the right moment](images/and-only-then-answer.svg)

*the right page, at the right moment*

Now the model gets the question again, but this time with the two pages in front of it. And it gets clear rules. Use only these papers. First copy the sentence that you rely on, and only then answer. That is like in school, where you had to show your working. Now it says: Tuesday. And it quotes: the bins are emptied every Tuesday. From one right answer out of twelve, we have come to nine. We have not trained the model, and it has not become any cleverer. It simply got the right page to read at the right moment.

```text
Tuesday
[Departure] The bins are emptied every Tuesday.
right: 9 of 12
```

## What is not in the folder

![whoever can say no can be trusted](images/what-is-not-in-the-folder.svg)

*whoever can say no can be trusted*

Is there a swimming pool? How much is the deposit? There is nothing about that in the folder. Without papers, the model had an answer to every one of our six questions, and all of them were made up. Now we have told it: if it is not in the papers, say that you do not know. And it does that, six times out of six. This is perhaps even more important than the nine right answers. You can only trust somebody who also says no now and then. The guests then ask the owner, and everybody is happy.

```text
Is there a swimming pool? I do not know.
How much is the deposit? I do not know.
Which bus goes to the beach? I do not know.
honestly said no: without papers 0, with papers 6 of 6
```

## Only what can be proven

![a genuine quotation, but a wrong conclusion](images/only-what-can-be-proven.svg)

*a genuine quotation, but a wrong conclusion*

Now we check. The model said that the sentence about Tuesday stands on the page about departure. That is wrong! The sentence is genuine, but it stands on the page about rubbish. So the program looks for the quotation itself, and names the right page. And what about the three wrong answers? Somebody asks where empty bottles go. The model quotes a genuine sentence, and then it says: into the blue bin. But glass belongs into the green bin. So a genuine quotation does not prove that the answer follows from it. That is why we always show the sentence as well. Then the guests can see for themselves.

```text
the model said the page is Departure, and the program found it on: Rubbish
honestly said no: 6 of 6
right: 9 of 12, wrong: 3
  How do I get online? Pull out the plug and wait for a minute.
  Where do I throw away empty bottles? Empty bottles are thrown into the blue bin.
  What do I do with the sheets when I go home? Put the sheets in the blue bin
```

## What to remember

![look it up, quote it, and only then talk](images/what-to-remember.svg)

*look it up, quote it, and only then talk*

To sum up. A model without papers makes things up. So look up the right pages first, and put them in front of it. Have it quote first, and answer after that. Let it say honestly if there is nothing in the papers. Let the program check whether the quotation is genuine, and where it stands. And show the quotation together with the answer, because a genuine sentence can still be misunderstood. Our folder has only seven pages. With thousands of them, the right page is no longer always in the first place. Then we need a better search, and that is what comes next.

```text
Tuesday
[Departure] The bins are emptied every Tuesday.
right: 9 of 12
```

## Everything the demo prints

```text
Without any papers
  Which day is the garbage collected?
  The garbage is collected on Mondays.
  right: 1 of 12

Look it up first
  the nearest pages: Rubbish, Departure
  the page with the answer comes first: 12 of 12

And then answer
  Tuesday
  [Departure] The bins are emptied every Tuesday.
  right: 9 of 12

What is not in the folder
  Is there a swimming pool? I do not know.
  How much is the deposit? I do not know.
  Which bus goes to the beach? I do not know.
  honestly said no: without papers 0, with papers 6 of 6

Only what can be proven
  the model said the page is Departure, and the program found it on: Rubbish
  honestly said no: 6 of 6
  right: 9 of 12, wrong: 3
    How do I get online? Pull out the plug and wait for a minute.
    Where do I throw away empty bottles? Empty bottles are thrown into the blue bin.
    What do I do with the sheets when I go home? Put the sheets in the blue bin
```

[Back to the project](../README.md)
