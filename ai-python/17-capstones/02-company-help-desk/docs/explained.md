# A Help Desk for the Company: the story

**How many days of holiday do I get? The answer is in one of the papers. But in which one, and is it still true when the machine says it?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A pile of papers

![pieces that overlap, like tiles on a roof](images/a-pile-of-papers.svg)

*pieces that overlap, like tiles on a roof*

In a small company that builds bicycles, there are six papers with rules. Holidays, illness, travel, and so on. Nobody reads them, and everybody asks Ms Falk in the office. Twenty times a day! She would like to have some help. So first, we cut the papers into small pieces, two sentences each. The pieces overlap, like tiles on a roof. Why is that? Because one sentence often only makes sense together with the one before it. Ask him first, it says there. Ask whom? In this way, sixteen pieces are made, and each of them remembers which paper it comes from.

```text
6 papers, cut into 16 pieces of two sentences each, which overlap
```

## Two ways of searching

![one knows the words, and the other one the meaning](images/two-ways-of-searching.svg)

*one knows the words, and the other one the meaning*

Somebody asks what error E forty-seven means. That is easy. We look for the piece in which exactly this sign occurs, and there it is, in the paper about bicycles. Then somebody asks: my notebook has been stolen, what now? In the paper, it says laptop, and lost. Not a single word is the same! The search for words brings something about holidays. The search by meaning, on the other hand, knows that a notebook is a laptop, and finds the right piece at once. So each of them can do something that the other one cannot. We let both of them search, and combine their lists.

```text
What does E47 mean?
  by words: [Company bicycle] Whoever leaves the company may buy the bicycle for a third of its pric
  by meaning: [Company bicycle] Whoever leaves the company may buy the bicycle for a third of its pric
  by words and meaning: [Company bicycle] Whoever leaves the company may buy the bicycle for a third of its pric
Somebody has stolen my notebook. What now?
  by words: [Holidays] Every employee has 28 days of holiday a year. New employees may take t
  by meaning: [Computers] New programs may only be installed after asking him. If a laptop is lo
  by words and meaning: [Computers] New programs may only be installed after asking him. If a laptop is lo
```

## An answer with proof

![nobody has to believe the machine](images/an-answer-with-proof.svg)

*nobody has to believe the machine*

Now the model gets the best three pieces, and the question. When do I need a note from the doctor? It has to do two things. Copy the sentence in which that stands, and then answer. From the third day on, it says. And below it, you see the sentence from the paper. A simple program has looked it up, letter by letter. If the sentence were not there, the answer would never be shown to anybody. So nobody has to believe the machine. If you want to know for certain, you read the sentence yourself. Ms Falk liked that part best.

```text
Can I take old holidays into the new year?
  Yes, up to 5 days may be carried over into the next year, but only until the end of March.
  proof, from Holidays: Holidays have to be requested in the calendar, at least 2 weeks before they begin. Up to 5 days may be carried over into the next year, but only until the end of March.
When do I need a doctor's note?
  From the 3rd day on, a note from the doctor is needed.
  proof, from Illness: From the 3rd day on, a note from the doctor is needed.
```

## Knowing when to stop

![I do not know, but I know who does](images/knowing-when-to-stop.svg)

*I do not know, but I know who does*

What will my salary be next year? Nobody has written that down, for good reasons. Many assistants would now make up something friendly. Ours searches, finds three pieces that do not fit, and the model cannot copy any sentence that would help. So it says: I could not find that in our papers, please ask Ms Falk in the office. That is not a failure. It is one of the most valuable answers that there are. A new colleague who says, I do not know, but I know who does, is somebody you like to work with.

```text
What is my salary next year?
  I could not find that in our papers. Please ask Ms Falk in the office.
Is there a car park for guests?
  I could not find that in our papers. Please ask Ms Falk in the office.
```

## The exam

![both together: hardly a mistake, and nothing made up](images/the-exam.svg)

*both together: hardly a mistake, and nothing made up*

Before the desk may start, it has to take an exam. Eight questions have an answer in the papers, and three do not. We compare the three ways of searching. With words only, all eight are right, but it kept quiet only once, and made something up for the other two. With meaning only, it always keeps quiet when it should, but it gets only five right. With both together, seven are right, and it never makes anything up. That is not perfect. When somebody had forgotten a password, it copied the sentence next to the right one. But now we know that, and can work on it.

```text
                       found   right   kept quiet
by words               8 of 8  8 of 8       1 of 3
by meaning             8 of 8  5 of 8       3 of 3
by words and meaning   8 of 8  7 of 8       3 of 3
```

## At your service

![no paper ever leaves the building](images/at-your-service.svg)

*no paper ever leaves the building*

Now it goes into service. Any program in the company can send it a question, a telephone just as well as the page on the intranet. How expensive may my hotel be? A hundred and twenty euros a night. A minute later, a colleague asks the same thing, only without a capital letter and without a question mark. The desk remembers, and the model does not have to work again. And somebody just sends a question mark. That is turned away at the door. Everything runs on one small computer, and no paper ever leaves the building. For many companies, that is the most important point of all.

```text
'How expensive may my hotel be?': 200, A hotel may cost up to 120 euros a night.
'how expensive may my hotel be': 200, A hotel may cost up to 120 euros a night. (remembered)
'?': 422, too short, so nobody is bothered with it
the model was asked 1 time for that
```

## What to remember

![find it, prove it, examine it, and serve it](images/what-to-remember.svg)

*find it, prove it, examine it, and serve it*

To sum up. A help desk consists of small parts that you all know. Cut up the papers, and search in two ways. Let the model answer only with proof, and let a program check it. Let it say that it does not know. Write an exam, also with questions that have no answer, and only then open the door. And remember what has been asked before. The desk knows one place where everything stands. But what if the papers contradict each other, and somebody has to go through all of them, and compare? For that, we need an agent that does research.

```text
                       found   right   kept quiet
by words               8 of 8  8 of 8       1 of 3
by meaning             8 of 8  5 of 8       3 of 3
by words and meaning   8 of 8  7 of 8       3 of 3
```

## Everything the demo prints

```text
A pile of papers
  6 papers, cut into 16 pieces of two sentences each, which overlap

Two ways of searching
  What does E47 mean?
    by words: [Company bicycle] Whoever leaves the company may buy the bicycle for a third of its pric
    by meaning: [Company bicycle] Whoever leaves the company may buy the bicycle for a third of its pric
    by words and meaning: [Company bicycle] Whoever leaves the company may buy the bicycle for a third of its pric
  Somebody has stolen my notebook. What now?
    by words: [Holidays] Every employee has 28 days of holiday a year. New employees may take t
    by meaning: [Computers] New programs may only be installed after asking him. If a laptop is lo
    by words and meaning: [Computers] New programs may only be installed after asking him. If a laptop is lo

An answer with proof
  Can I take old holidays into the new year?
    Yes, up to 5 days may be carried over into the next year, but only until the end of March.
    proof, from Holidays: Holidays have to be requested in the calendar, at least 2 weeks before they begin. Up to 5 days may be carried over into the next year, but only until the end of March.
  When do I need a doctor's note?
    From the 3rd day on, a note from the doctor is needed.
    proof, from Illness: From the 3rd day on, a note from the doctor is needed.

Knowing when to stop
  What is my salary next year?
    I could not find that in our papers. Please ask Ms Falk in the office.
  Is there a car park for guests?
    I could not find that in our papers. Please ask Ms Falk in the office.

The exam
                         found   right   kept quiet
  by words               8 of 8  8 of 8       1 of 3
  by meaning             8 of 8  5 of 8       3 of 3
  by words and meaning   8 of 8  7 of 8       3 of 3

At your service
  'How expensive may my hotel be?': 200, A hotel may cost up to 120 euros a night.
  'how expensive may my hotel be': 200, A hotel may cost up to 120 euros a night. (remembered)
  '?': 422, too short, so nobody is bothered with it
  the model was asked 1 time for that
```

[Back to the project](../README.md)
