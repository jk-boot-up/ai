# Structured Answers with LangChain4j: the story

**The return type of a Java method becomes the form that the model fills in. The form is easy now, and thinking about it is still your job.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The return type is the form

![the return type becomes the form](images/the-return-type-is-the-form.svg)

*the return type becomes the form*

Invoices arrive as friendly mails, and your bookkeeping needs fields. By hand, we wrote a long form for that, line by line, in JSON. Now watch how short it can be. You write a Java method. A mail goes in, and an invoice comes out. That is all. The library looks at your record, sees a seller, a list and a total, and makes the form for the model out of it. When the answer arrives, it fills the record. The rest of your program calls a method, and gets an object. It could not be more like Java.

```text
Oak Workshop, 2026-03-12, total 346.50
  3 x Wooden Chair at 45.50
  1 x Table at 210.00
```

## What we had to learn first

![a small note, and nothing is missing any more](images/what-we-had-to-learn-first.svg)

*a small note, and nothing is missing any more*

It was not quite that easy, and we do not want to hide it. On our first try, the model left out half of the fields. No seller, and no number of chairs. Why? In the form, every field was voluntary. A small model likes to take a short cut. So each important field gets a little note above it: required. And it helps to add a short description. The price of one piece, for example, and not of all three chairs. These notes are the real work. They are instructions to the model, only in another place.

```text
Oak Workshop, 2026-03-12, total 346.50
  3 x Wooden Chair at 45.50
  1 x Table at 210.00
```

## Copy, do not convert

![everybody does what they are good at](images/copy-do-not-convert.svg)

*everybody does what they are good at*

The second lesson was about the date. Our invoice wants a real Java date, with year, month and day. The model was supposed to build that, and it failed. Then we turned it around. The form now only asks for a text: the date, exactly as it is written in the mail. The model copies, the twelfth of March. It is good at that. And turning this into a date is something that Java can do, without any mistake. So we have two records. A simple one for the model, and a strict one for the program. In between is one small method.

```text
Oak Workshop, 2026-03-12, total 346.50
  3 x Wooden Chair at 45.50
  1 x Table at 210.00
```

## Checking stays your job

![two of three go to a person, for good reasons](images/checking-stays-your-job.svg)

*two of three go to a person, for good reasons*

Now for the three mails. The workshop is fine, and goes into the books. The bakery has made a mistake in its own sum, and Java notices it. In the mail from the garden shop, there is no date. This time, the model does not invent one. It writes: not specified. This is no date, says Java, and a person has a look. That is how it should be! The clear description helped. But the checks stay in the program all the same. Tomorrow, another mail will come, and the model may have a worse day. No library takes this off your hands.

```text
Oak Workshop  goes into the books
Bakery        to a person: the items make 24.80, but the total says 28.40
Green Thumb   to a person: the date is missing
```

## One of a few answers

![always one of three, not always the right one](images/one-of-a-few-answers.svg)

*always one of three, not always the right one*

Often you do not need a whole form, but only a decision. Is this mail friendly, neutral, or angry? In Java, that is an enum, a short list of values. The method returns the mood, and the model can only choose one of the three. Thank you for the lovely chairs: friendly. This is the third time I am asking: angry. Right! But please send the invoice again is a simple request, and the model calls it angry as well. The answer always fits into your program. That does not mean that it is always right.

```text
FRIENDLY Thank you so much for the lovely chairs!
ANGRY    Please send the invoice again.
ANGRY    This is the third time I am asking. I have had enough!
```

## What to remember

![it always fits, so ask whether it is true](images/what-to-remember.svg)

*it always fits, so ask whether it is true*

To sum up. The return type of a method is the form for the model. Mark what must not be missing, and describe in a few words what is meant. Give the model a simple form, and make the strict object yourself. Let it copy, and let Java convert and calculate. For decisions, use a short list of values, and explain each one. And then check, as before. The library makes sure that every answer fits. Whether it is true is still your question, and a good program asks it every time.

```text
Oak Workshop  goes into the books
Bakery        to a person: the items make 24.80, but the total says 28.40
Green Thumb   to a person: the date is missing
```

## Everything the demo prints

```text
A mail goes in, a record comes out
  Oak Workshop, 2026-03-12, total 346.50
    3 x Wooden Chair at 45.50
    1 x Table at 210.00

Checking stays your job
  Oak Workshop  goes into the books
  Bakery        to a person: the items make 24.80, but the total says 28.40
  Green Thumb   to a person: the date is missing

One of a few answers
  FRIENDLY Thank you so much for the lovely chairs!
  ANGRY    Please send the invoice again.
  ANGRY    This is the third time I am asking. I have had enough!
```

[Back to the project](../README.md)
