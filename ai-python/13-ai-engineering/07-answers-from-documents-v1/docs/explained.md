# Answers from Documents: the story

**Where is the key? When are the bins emptied? A good help desk does not guess. It looks it up, reads it out, and tells you on which page it is written.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A folder in the hall

![it only says what is written there](images/a-folder-in-the-hall.svg)

*it only says what is written there*

You are renting a holiday home. It is late, you are tired, and you want to know the password for the internet. In the hall lies a folder with seven pages: arrival, heating, internet, and so on. You could leaf through it. It would be nicer if you could simply ask. A language model on its own is no help here. It has read half the internet, but not this folder. The worst thing is that it might invent a password, in a very friendly voice. So our help desk gets a strict rule. It may only say what is written in the folder.

```text
7 pages, 20 sentences, one of the pages is Heating
```

## Find it and quote it

![the sentence, and where it comes from](images/find-it-and-quote-it.svg)

*the sentence, and where it comes from*

How does it find the right sentence? It takes the words of your question, without the small ones, and looks at how much of them a sentence covers. Rare words count more. Where is the internet password? The best sentence says: the password is on the back of the white box in the hall. The desk reads out exactly this sentence, and adds where it comes from, the page about the internet. That is important. Whoever knows the source can check it. A good teacher does not say either, just believe me. They say, look it up, it is on this page.

```text
where is the internet password: The password is on the back of the white box in the hall. [Internet]
which bin is for glass: Paper goes into the blue bin, and glass into the green one. [Rubbish]
```

## That is not in my papers

![an honest no is a good answer](images/that-is-not-in-my-papers.svg)

*an honest no is a good answer*

Now somebody asks: is there a swimming pool? There is not a word about it in the folder. What should the desk do? There is always some sentence that fits a little better than the others. A bad help desk would read it out, no matter how silly it is. Ours looks at how much of the question is covered. If it is too little, it says: that is not in my papers. That may sound disappointing. But think about it. If somebody admits that they do not know something, you believe them all the more when they do give you an answer.

```text
where is the nearest doctor: that is not in my papers
is there a swimming pool: that is not in my papers
```

## How sure is sure enough?

![stricter means less invented, and less answered](images/how-sure-is-sure-enough.svg)

*stricter means less invented, and less answered*

How much has to be covered? That is a knob again. We ask twelve questions to which there is an answer, and eight to which there is none. Without any limit, all twelve are right, but it also answers the eight others, and every one of those is invented. If half of the question has to be covered, all twelve are still right, and only one is invented. If we are very strict, nothing is invented at all. But then one good question remains unanswered. What is better? For a holiday home, the middle is fine. For medicines, you would be very strict.

```text
at least   right   wrong   invented
      0%   12 of 12     0   8 of 8
     30%   12 of 12     0   2 of 8
     50%   12 of 12     0   1 of 8
     90%   11 of 12     0   0 of 8
```

## Check the quotation

![compare it word for word](images/check-the-quotation.svg)

*compare it word for word*

The bins are emptied every Tuesday, says the desk, and gives the page about rubbish as its source. Can we rely on that? As long as it only reads out, yes. But soon, a language model will do the talking, and it might turn Tuesday into Thursday. The source would still look quite serious. So we check it. Is this sentence really on this page, word for word? With Tuesday, yes. With Thursday, no. This check is just one line of program, and it is one of the most useful ones there are. A source that nobody checks is only decoration.

```text
The bins are emptied every Tuesday. [Rubbish] stands there: yes
The bins are emptied every Thursday. [Rubbish] stands there: no
```

## A new sheet of paper

![the knowledge is in the folder](images/a-new-sheet-of-paper.svg)

*the knowledge is in the folder*

In spring, the owner builds a swimming pool. What do they have to do, so that the help desk knows about it? Train it anew? No! They put a new sheet of paper into the folder. The swimming pool is open from May to September. That is all. Before, the answer was: that is not in my papers. Now, it reads out the new sentence, and names the page. This is the great strength of this way. The knowledge is not in the program, but in the papers. You can change it, delete it, and see at any time where an answer comes from.

```text
before: that is not in my papers
after:  The swimming pool is open from May to September. [Pool]
```

## What to remember

![look it up, and do not guess](images/what-to-remember.svg)

*look it up, and do not guess*

To sum up. Do not let anybody guess who can look it up. Find the best passage, read it out, and name the source. If too little fits, say honestly that it is not in the papers. Check every quotation, word for word. And if something changes, change the papers, and not the program. Our desk has one weakness, however. It only reads out whole sentences, and it only understands you if you use the words of the folder. So first, we make the search better, and later, we let a model do the talking.

```text
where is the internet password: The password is on the back of the white box in the hall. [Internet]
which bin is for glass: Paper goes into the blue bin, and glass into the green one. [Rubbish]
```

## Everything the demo prints

```text
A folder in the hall
  7 pages, 20 sentences, one of the pages is Heating

Find it and quote it
  where is the internet password: The password is on the back of the white box in the hall. [Internet]
  which bin is for glass: Paper goes into the blue bin, and glass into the green one. [Rubbish]

That is not in my papers
  where is the nearest doctor: that is not in my papers
  is there a swimming pool: that is not in my papers

How sure is sure enough
  at least   right   wrong   invented
        0%   12 of 12     0   8 of 8
       30%   12 of 12     0   2 of 8
       50%   12 of 12     0   1 of 8
       90%   11 of 12     0   0 of 8

Check the quotation
  The bins are emptied every Tuesday. [Rubbish] stands there: yes
  The bins are emptied every Thursday. [Rubbish] stands there: no

A new sheet of paper
  before: that is not in my papers
  after:  The swimming pool is open from May to September. [Pool]
```

[Back to the project](../README.md)
