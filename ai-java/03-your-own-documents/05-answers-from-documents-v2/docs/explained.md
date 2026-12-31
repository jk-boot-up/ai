# Answers from Documents with LangChain4j: the story

**One more line, and the assistant looks up the handbook by itself. But half of its answers are wrong, until we change the order of two paragraphs.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## One more line

![looking up happens by itself](images/one-more-line.svg)

*looking up happens by itself*

The staff handbook already answers questions. By hand, that took about a hundred lines. First we looked up the right pages, then we put them in front of the model. Now we hand this work to a library. We build an assistant as a Java interface, as before. And then comes one more line: here is a search, please use it. From now on, the library looks up the handbook before each answer. Nobody has to think of it any more. And along with the answer, it hands over the pages that were read. That is really convenient. So let us have a look at the results.

```text
right How many days of holiday do I get? [3, 8]
      Everybody has 27 days of holiday a year.
right Can I bring my dog? [20]
      Yes, you can bring your dog if all colleagues in the room agree.
right I feel terrible today. What do I have to do? [5]
      Call the office before nine o'clock. A note from the doctor is needed from the third day on.
wrong How much may a hotel cost? [11, 17]
      The handbook says nothing about that.
wrong My phone is gone! [14]
      The handbook says nothing about that.
wrong Does the company pay for my gym? [17, 11]
      The company pays half of the price of a bicycle, up to 600 euros, once in three years.
3 of 6 right
```

## Three of six

![the same model, the same pages](images/three-of-six.svg)

*the same model, the same pages*

We hold a small exam, with six questions. Holidays, right. The dog, right. Illness, right. But then: how much may a hotel cost? The handbook says nothing about that. That is not true! It is on page eleven, and page eleven was found. My phone is gone: nothing about that, either. And at the gym, it tells us about bicycles. Three of six are wrong. And with our own hundred lines, all six were right. The model is the same, and the pages are the same. So what is different? We did not write it ourselves, so we have to look inside.

```text
right How many days of holiday do I get? [3, 8]
      Everybody has 27 days of holiday a year.
right Can I bring my dog? [20]
      Yes, you can bring your dog if all colleagues in the room agree.
right I feel terrible today. What do I have to do? [5]
      Call the office before nine o'clock. A note from the doctor is needed from the third day on.
wrong How much may a hotel cost? [11, 17]
      The handbook says nothing about that.
wrong My phone is gone! [14]
      The handbook says nothing about that.
wrong Does the company pay for my gym? [17, 11]
      The company pays half of the price of a bicycle, up to 600 euros, once in three years.
3 of 6 right
```

## The order makes the difference

![two lines, and two more right answers](images/the-order-makes-the-difference.svg)

*two lines, and two more right answers*

What does the model really get to read? The library puts the question first, and then the pages behind it. By hand, we had it the other way round. First the pages, and the question at the very end. That sounds like a trifle. But a small model pays the most attention to what it has read last. So we write our own template: the pages of the handbook, then the question. Two lines. And now five of six are right! The phone gets its number, and the gym an honest no. No new model, no new pages. Only a different order.

```text
right How many days of holiday do I get? [3, 8]
      Everybody has 27 days of holiday a year.
right Can I bring my dog? [20]
      Yes, you can bring your dog on the ground floor if all colleagues in the room agree.
right I feel terrible today. What do I have to do? [5]
      Call the office before nine o'clock.
wrong How much may a hotel cost? [11, 17]
      The handbook says nothing about that.
right My phone is gone! [14]
      Tell the help desk at once, on number 4455.
right Does the company pay for my gym? [17, 11]
      The handbook says nothing about that.
5 of 6 right
```

## Defaults are decisions, too

![somebody has decided, and you may disagree](images/defaults-are-decisions-too.svg)

*somebody has decided, and you may disagree*

Is the library bad, then? No. With large models, the order hardly matters, and the people who chose it surely had their reasons. But they did not know your model, and they did not know your handbook. Every convenient function contains decisions that somebody has made for you. How many pages, how near they must be, and in which order. Most of them are good. But you should know them, and be able to change them. So always print once what is really sent. It takes one minute. And hold your exam before and after, or you would never have noticed.

```text
right How many days of holiday do I get? [3, 8]
      Everybody has 27 days of holiday a year.
right Can I bring my dog? [20]
      Yes, you can bring your dog on the ground floor if all colleagues in the room agree.
right I feel terrible today. What do I have to do? [5]
      Call the office before nine o'clock.
wrong How much may a hotel cost? [11, 17]
      The handbook says nothing about that.
right My phone is gone! [14]
      Tell the help desk at once, on number 4455.
right Does the company pay for my gym? [17, 11]
      The handbook says nothing about that.
5 of 6 right
```

## The capital of France

![a check in Java cannot be talked round](images/the-capital-of-france.svg)

*a check in Java cannot be talked round*

And what if no page fits at all? What is the capital of France? The search finds nothing, quite rightly. And then the library simply passes the question on, without any page. The model happily answers: Paris. That is even true. But our assistant was only supposed to answer from the handbook! Today it is Paris, and tomorrow it is an invented rule about overtime. So we ask first: has the search found anything? If not, we give the answer ourselves, and the model is not asked at all. That is one line of ordinary Java, and it cannot be talked round.

```text
What is the capital of France?
  the library passes it on: The capital of France is Paris.
  we check first: The handbook says nothing about that.
```

## The one that is still wrong

![this time, it was the model](images/the-one-that-is-still-wrong.svg)

*this time, it was the model*

The hotel is still missing. Page eleven was found, and the price is written on it. So the search is innocent, and this time it really is the model. Along with it came the page about bicycles, with another amount in euros. Perhaps that confused it. What could you do? Put the pages in another place, or take a larger model. But be careful, and do not turn all the knobs at once. Change one thing, repeat the exam, and look at all six questions. Otherwise you repair the hotel, and break the dog. How to do this properly is shown at the end of this chapter.

```text
right How many days of holiday do I get? [3, 8]
      Everybody has 27 days of holiday a year.
right Can I bring my dog? [20]
      Yes, you can bring your dog on the ground floor if all colleagues in the room agree.
right I feel terrible today. What do I have to do? [5]
      Call the office before nine o'clock.
wrong How much may a hotel cost? [11, 17]
      The handbook says nothing about that.
right My phone is gone! [14]
      Tell the help desk at once, on number 4455.
right Does the company pay for my gym? [17, 11]
      The handbook says nothing about that.
5 of 6 right
```

## What to remember

![convenient, but look inside once](images/what-to-remember.svg)

*convenient, but look inside once*

To sum up. With a library, looking up before answering is one more line, and the sources come along for free. But look at what the model really gets to read. For small models, put the pages first, and the question at the end. Check yourself whether a page was found, and answer with a plain no if not. And keep a short exam at hand, with questions whose answers you know. It has shown us what no manual would have told us. Convenience is wonderful, as long as you check from time to time what is happening inside.

```text
right How many days of holiday do I get? [3, 8]
      Everybody has 27 days of holiday a year.
right Can I bring my dog? [20]
      Yes, you can bring your dog if all colleagues in the room agree.
right I feel terrible today. What do I have to do? [5]
      Call the office before nine o'clock. A note from the doctor is needed from the third day on.
wrong How much may a hotel cost? [11, 17]
      The handbook says nothing about that.
wrong My phone is gone! [14]
      The handbook says nothing about that.
wrong Does the company pay for my gym? [17, 11]
      The company pays half of the price of a bicycle, up to 600 euros, once in three years.
3 of 6 right
```

## Everything the demo prints

```text
One more line
  right How many days of holiday do I get? [3, 8]
        Everybody has 27 days of holiday a year.
  right Can I bring my dog? [20]
        Yes, you can bring your dog if all colleagues in the room agree.
  right I feel terrible today. What do I have to do? [5]
        Call the office before nine o'clock. A note from the doctor is needed from the third day on.
  wrong How much may a hotel cost? [11, 17]
        The handbook says nothing about that.
  wrong My phone is gone! [14]
        The handbook says nothing about that.
  wrong Does the company pay for my gym? [17, 11]
        The company pays half of the price of a bicycle, up to 600 euros, once in three years.
  3 of 6 right

The pages first, then the question
  right How many days of holiday do I get? [3, 8]
        Everybody has 27 days of holiday a year.
  right Can I bring my dog? [20]
        Yes, you can bring your dog on the ground floor if all colleagues in the room agree.
  right I feel terrible today. What do I have to do? [5]
        Call the office before nine o'clock.
  wrong How much may a hotel cost? [11, 17]
        The handbook says nothing about that.
  right My phone is gone! [14]
        Tell the help desk at once, on number 4455.
  right Does the company pay for my gym? [17, 11]
        The handbook says nothing about that.
  5 of 6 right

When no page is found
  What is the capital of France?
    the library passes it on: The capital of France is Paris.
    we check first: The handbook says nothing about that.

What it costs
  read 98 pieces, wrote 20
```

[Back to the project](../README.md)
