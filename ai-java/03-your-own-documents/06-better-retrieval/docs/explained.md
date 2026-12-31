# Better Retrieval: the story

**One search knows every article number, and the other one understands what is meant. Joined together, they find 15 of 16 pages. And an expensive judge does not help at all.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A shop with two assistants

![each is good where the other one is weak](images/a-shop-with-two-assistants.svg)

*each is good where the other one is weak*

You have a shop for tools, with help pages for every machine. Customers ask on your website, and the search should find the right page. We have two searches. Imagine them as two shop assistants. One of them knows all the article numbers by heart, and otherwise understands very little. The other one listens, and knows what you mean, but is hopeless with numbers. You surely know both types. Until now, we have always relied on the second one, the search by meaning. Let us see what happens when a customer comes with a number.

```text
How long does the BX-200 have to charge?                 words: right  meaning: wrong
How long does the BX-210 have to charge?                 words: right  meaning: wrong
How long does the BX-220 have to charge?                 words: right  meaning: right
How long does the BX-230 have to charge?                 words: right  meaning: right
When does the KR-7 need a new blade?                     words: right  meaning: wrong
When does the KR-8 need a new blade?                     words: right  meaning: right
What does E17 mean?                                      words: right  meaning: right
What does E18 mean?                                      words: right  meaning: right
What does E71 mean?                                      words: right  meaning: right
What does E81 mean?                                      words: right  meaning: right
I do not like it, can I get my money back?               words: right  meaning: right
It is broken, who can fix it?                            words: wrong  meaning: right
I only need a big machine once                           words: wrong  meaning: right
When will my order be here?                              words: wrong  meaning: right
How do I protect my eyes?                                words: wrong  meaning: right
How much do I need for a wall of twenty square metres?   words: right  meaning: right
```

## The wrong drill

![the wrong page, and it sounds right](images/the-wrong-drill.svg)

*the wrong page, and it sounds right*

How long does this drill have to charge? There are four drills in the shop, and their names differ only in the number. For the search by meaning, they all lie at almost the same place on the map. So for two of the four, it brings the page of another drill. That is a nasty mistake! The answer sounds perfectly right, only the time is wrong. The search for words never makes this mistake. The number is either there, or it is not. But then somebody asks: it is broken, who can fix it? And the page is called repairs. Not a single common word, and nothing is found.

```text
How long does the BX-200 have to charge?                 words: right  meaning: wrong
How long does the BX-210 have to charge?                 words: right  meaning: wrong
How long does the BX-220 have to charge?                 words: right  meaning: right
How long does the BX-230 have to charge?                 words: right  meaning: right
When does the KR-7 need a new blade?                     words: right  meaning: wrong
When does the KR-8 need a new blade?                     words: right  meaning: right
What does E17 mean?                                      words: right  meaning: right
What does E18 mean?                                      words: right  meaning: right
What does E71 mean?                                      words: right  meaning: right
What does E81 mean?                                      words: right  meaning: right
I do not like it, can I get my money back?               words: right  meaning: right
It is broken, who can fix it?                            words: wrong  meaning: right
I only need a big machine once                           words: wrong  meaning: right
When will my order be here?                              words: wrong  meaning: right
How do I protect my eyes?                                words: wrong  meaning: right
How much do I need for a wall of twenty square metres?   words: right  meaning: right
```

## Only the rank counts

![forget the points, compare the ranks](images/only-the-rank-counts.svg)

*forget the points, compare the ranks*

So let both of them search, and join the results. But how? One of them gives points from zero to one, and the other one gives seven, or twelve. You cannot simply add that up. It would be like adding metres and kilograms. The trick is to forget the points, and only look at the rank. First place in a list brings the most, second place a little less, and so on. Then we add up what each page has received from both lists. A page that is quite high in both usually wins. In Java, that is a map and one short loop.

```text
words                12 of 16 in first place, 12 of 16 among the first three
meaning              13 of 16 in first place, 16 of 16 among the first three
both                 15 of 16 in first place, 15 of 16 among the first three
both, then a judge   15 of 16 in first place, 15 of 16 among the first three
```

## Fifteen of sixteen

![together better than each alone](images/fifteen-of-sixteen.svg)

*together better than each alone*

And does it help? We ask the same question for every drill, every saw, and every error. Then six questions in other words. That makes sixteen. It is important to do this for all of them, and not only for the ones that suit us. The words alone get twelve right. The meaning alone gets thirteen. And both together get fifteen! The numbers now come from one of them, and the understanding from the other. That is why nearly every serious search today works like this. It costs very little, because the search for words is incredibly fast.

```text
words                12 of 16 in first place, 12 of 16 among the first three
meaning              13 of 16 in first place, 16 of 16 among the first three
both                 15 of 16 in first place, 15 of 16 among the first three
both, then a judge   15 of 16 in first place, 15 of 16 among the first three
```

## The expensive judge

![more effort, and nothing gained](images/the-expensive-judge.svg)

*more effort, and nothing gained*

There is one more idea that is often recommended. Let a language model take a second look at the first three pages, and choose the best one. That sounds sensible. A judge, who really reads. So we try it, and count. Fifteen of sixteen, exactly as before. Not one more! For the one difficult question, it even chose something quite absurd. And every question now costs a call to the large model. So it goes out again. With a larger judge, or one that was trained for this, it may be different. But you should only keep what the exam has confirmed.

```text
words                12 of 16 in first place, 12 of 16 among the first three
meaning              13 of 16 in first place, 16 of 16 among the first three
both                 15 of 16 in first place, 15 of 16 among the first three
both, then a judge   15 of 16 in first place, 15 of 16 among the first three
```

## A small loss

![better on average, not always](images/a-small-loss.svg)

*better on average, not always*

If you look closely, joining has also cost something. I only need a big machine once. The search by meaning knew at once: rental. After joining, the page about repairs is in front, because the word machine is in it. So the assistant with the numbers has talked the other one into a mistake. That happens. Joining helps on average, and not in each single case. By the way, by meaning alone, the right page was always among the first three. So if you give your model three pages to read anyway, you may not need any of this. Look at your own exam, and then decide.

```text
both                 I only need a big machine once -> Repairs
both, then a judge   I only need a big machine once -> Error E17
```

## What to remember

![keep what the exam confirms](images/what-to-remember.svg)

*keep what the exam confirms*

To sum up. A search for words is unbeatable for numbers and names. A search by meaning understands people who use other words. Let both of them search, and join the lists by their ranks, never by their points. In our shop, that brought fifteen of sixteen, more than each of them alone. A judge on top brought nothing, so we left it out. Build your exam in such a way that it does not flatter you: the same question for everything on the shelf. And then keep only what makes the number better, and not what sounds clever.

```text
words                12 of 16 in first place, 12 of 16 among the first three
meaning              13 of 16 in first place, 16 of 16 among the first three
both                 15 of 16 in first place, 15 of 16 among the first three
both, then a judge   15 of 16 in first place, 15 of 16 among the first three
```

## Everything the demo prints

```text
Each has a weakness
  How long does the BX-200 have to charge?                 words: right  meaning: wrong
  How long does the BX-210 have to charge?                 words: right  meaning: wrong
  How long does the BX-220 have to charge?                 words: right  meaning: right
  How long does the BX-230 have to charge?                 words: right  meaning: right
  When does the KR-7 need a new blade?                     words: right  meaning: wrong
  When does the KR-8 need a new blade?                     words: right  meaning: right
  What does E17 mean?                                      words: right  meaning: right
  What does E18 mean?                                      words: right  meaning: right
  What does E71 mean?                                      words: right  meaning: right
  What does E81 mean?                                      words: right  meaning: right
  I do not like it, can I get my money back?               words: right  meaning: right
  It is broken, who can fix it?                            words: wrong  meaning: right
  I only need a big machine once                           words: wrong  meaning: right
  When will my order be here?                              words: wrong  meaning: right
  How do I protect my eyes?                                words: wrong  meaning: right
  How much do I need for a wall of twenty square metres?   words: right  meaning: right

Together
  words                12 of 16 in first place, 12 of 16 among the first three
  meaning              13 of 16 in first place, 16 of 16 among the first three
  both                 15 of 16 in first place, 15 of 16 among the first three
  both, then a judge   15 of 16 in first place, 15 of 16 among the first three

What is still wrong
  both                 I only need a big machine once -> Repairs
  both, then a judge   I only need a big machine once -> Error E17
```

[Back to the project](../README.md)
