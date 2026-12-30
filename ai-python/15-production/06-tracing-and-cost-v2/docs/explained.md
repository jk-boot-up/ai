# What Did This Answer Cost?: the story

**Six questions to a library, twenty-four steps, and a receipt for each of them. One question is far more expensive than the others.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## One question, four steps

![three steps inside one question](images/one-question-four-steps.svg)

*three steps inside one question*

Somebody asks the library: when are you open? The answer comes in one sentence. From Tuesday to Saturday, from ten to eighteen. But behind it, there is more than you would think. First, the desk searches for suitable pages. Then the model writes an answer. And then it is asked once more: is that really what the papers say? Around all of it, there is one large step, the question itself. Each of them gets a receipt, with a beginning and an end. And all four carry the same number. So you can find them again later, even if they ran on three different computers.

```text
When are you open? The library is open from Tuesday to Saturday, from 10 to 18.
question
  search
  write
  check
```

## A common language

![agreed names, like a plug that fits everywhere](images/a-common-language.svg)

*agreed names, like a plug that fits everywhere*

What does such a receipt say? The name of the model, how many pieces it has read, and how many it has written. For the opening hours, eighty-four were read, and nineteen written. That makes less than a fiftieth of a cent. The names of these fields are not our own invention. People all over the world have agreed on them, like on the plug for a charger. If you keep to them, you can connect a finished tool tomorrow, with charts and alarms, and it understands everything. And if you do not like it, you simply plug in a different one.

```text
gen_ai.request.model = qwen3:1.7b
gen_ai.usage.input_tokens = 84
gen_ai.usage.output_tokens = 19
that makes 0.018 cents
```

## Who reads, and who writes

![most of it is reading](images/who-reads-and-who-writes.svg)

*most of it is reading*

Now we add up all six questions. For writing the answers, the model read eight hundred and forty-four pieces, and wrote a hundred and twenty-seven. For checking, it read even more, nine hundred and twenty-eight, and wrote only twenty, because it just says yes or no. So most of what we pay for is reading, and not writing. Many people are surprised by that. They try to make the answers shorter. But an answer is only the tip of the iceberg. Under the water, there are all the pages that were put in front of it. And they are read twice.

```text
         read   written   cents
write     844       127   0.148
check     928        20   0.103
```

## The most expensive question

![one long page makes it expensive](images/the-most-expensive-question.svg)

*one long page makes it expensive*

Which question costs the most? The receipts know. It is this one: who founded the library, and what happened after that? It costs more than three times as much as the one about the opening hours. Why? We follow its number, and find the search. It brought the long page about the history of the house. The same story is told there again and again. Without receipts, you would only have seen that the bill at the end of the month is too high. With them, you know which page somebody should shorten. That is the difference between grumbling and repairing.

```text
0.109 cents: Who founded the library, and what happened after that?
  pages: history, opening
0.039 cents: What does it cost if my book is late?
  pages: fines, loan
0.029 cents: When are you open?
  pages: opening, loan
```

## Only one page

![a little cheaper, but the long page is still there](images/only-one-page.svg)

*a little cheaper, but the long page is still there*

So we try to save. Instead of two pages, the desk now gets only the best one. The bill falls from zero point two five one to zero point two three zero. That is less than we had hoped for. Why? Because the long page about the history is still in there, and it is the best one for its question. That is typical. You turn a screw that seems obvious, and little happens, because the money is somewhere else. Measure first, then turn, and then measure again. The check, by the way, has confirmed all six answers, both times. That sounds good.

```text
two pages for each question: 0.251 cents, 6 of 6 answers confirmed
one page for each question:  0.230 cents, 6 of 6 answers confirmed
```

## A check that says yes

![well done, under every exercise](images/a-check-that-says-yes.svg)

*well done, under every exercise*

But is it? We look at one answer more closely. What does it cost if my book is late? With two pages, the model said that this depends on the policy of the library. That is no help at all. The page clearly says twenty cents a day. With only one page, it found the twenty cents. So less was even better here. And the check? It said yes both times. It is like a teacher who writes well done under every exercise. A receipt shows you what happened, and what it cost. Whether it was any good, you have to find out in a different way.

```text
What does it cost if my book is late?
with two pages: The cost of a late book depends on the library's policy, but if the book is late, the cost may increase based on the number of days it is overdue.
with one page:  The cost depends on the number of days the book is late. If it is late for one day, the cost is 20 cents.
the check said yes both times
```

## Nothing private

![first black it out, and only then write it down](images/nothing-private.svg)

*first black it out, and only then write it down*

One last thing. Somebody writes: my number is, and then a telephone number, can you call me when the book is there? If that ends up on the receipt, it is suddenly in a tool that half of the company can look into. So the desk blacks it out, before anything is written down. The receipt only says: my number is hidden. That has to happen at the very beginning. What has once been written down is copied, saved, and forgotten in some corner. You cannot get it back. A good receipt knows what a question has cost, and not who has asked it.

```text
asked:   My number is 0170 5551234. Can you call me when the book is there?
written: My number is [hidden]. Can you call me when the book is there?
```

## What to remember

![follow the number down to the cause](images/what-to-remember.svg)

*follow the number down to the cause*

To sum up. Every step leaves a receipt, and all the receipts of one question carry the same number. Use the agreed names, so that finished tools can read them. Most of the cost is reading. Look for the most expensive questions, and follow them down to the page that causes it. Black out what is private before you write it down. And do not trust a check that says yes to everything. But then, how do you know whether an assistant is really good? And how do you make sure that a small change does not secretly make it worse?

```text
0.109 cents: Who founded the library, and what happened after that?
  pages: history, opening
0.039 cents: What does it cost if my book is late?
  pages: fines, loan
0.029 cents: When are you open?
  pages: opening, loan
```

## Everything the demo prints

```text
One question, four steps
  When are you open? The library is open from Tuesday to Saturday, from 10 to 18.
  question
    search
    write
    check

A common language
  gen_ai.request.model = qwen3:1.7b
  gen_ai.usage.input_tokens = 84
  gen_ai.usage.output_tokens = 19
  that makes 0.018 cents

Who reads, and who writes
           read   written   cents
  write     844       127   0.148
  check     928        20   0.103

The most expensive question
  0.109 cents: Who founded the library, and what happened after that?
    pages: history, opening
  0.039 cents: What does it cost if my book is late?
    pages: fines, loan
  0.029 cents: When are you open?
    pages: opening, loan

Only one page
  two pages for each question: 0.251 cents, 6 of 6 answers confirmed
  one page for each question:  0.230 cents, 6 of 6 answers confirmed

A check that says yes to everything
  What does it cost if my book is late?
  with two pages: The cost of a late book depends on the library's policy, but if the book is late, the cost may increase based on the number of days it is overdue.
  with one page:  The cost depends on the number of days the book is late. If it is late for one day, the cost is 20 cents.
  the check said yes both times

Nothing private
  asked:   My number is 0170 5551234. Can you call me when the book is there?
  written: My number is [hidden]. Can you call me when the book is there?
```

[Back to the project](../README.md)
