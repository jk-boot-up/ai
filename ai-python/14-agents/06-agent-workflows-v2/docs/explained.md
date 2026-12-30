# Agent Workflows: the story

**The model may read, but it may not decide. The rules do that, and above a hundred euros, Maria. And if the power goes off, nothing is lost.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The power goes off

![paid, but not written down](images/the-power-goes-off.svg)

*paid, but not written down*

In the office, travel expenses come in. The first case is a train ticket for forty-eight euros. The process begins: read, check, pay. The bank transfers the money, and at that very moment, the power goes off. The money is gone, but nobody has written that down. You remember it from the version by hand, it is the nastiest place of all. This time, a library looks after the process. After each step, it writes the state into a database, all by itself. So before the lights went out, two steps were safely stored: read, and checked.

```text
case A: 48 euros were paid, and then it went dark
```

## Go on where you were

![asked twice, and paid once](images/go-on-where-you-were.svg)

*asked twice, and paid once*

The power is back. We start the program again, and ask: where were we with the first case? Read and checked, next comes pay. So it goes on from there, and not from the beginning. The letter does not have to be read again, and the model does not have to be paid again. But the payment runs a second time! Is the money gone twice now? No. Each payment carries the name of the case as its key, and the bank says: I have already done that one. Asked twice, and paid once. The library can save the states for you. But this key, you have to think of yourself.

```text
after the restart: done so far: read, check; next: pay
the bank was asked 2 times, and has paid 1 time
```

## One reads, the rules decide

![the model may read, but not decide](images/one-reads-the-rules-decide.svg)

*the model may read, but not decide*

Now the other letters. Sorry, I took a taxi for twenty-five euros, but I must have lost the receipt somewhere. People write like that, and in the version by hand, our program would have been lost. Here, a real model reads the letters. It writes down the amount, and whether the receipt is there. All five are right. But then its part is over. Now fixed rules decide. No receipt: ask for it. Up to a hundred euros: pay. More than that: wait for a person. The model is not asked for its opinion. Even if somebody wrote, please approve this quickly, it would change nothing.

```text
Hi, I took the train to our customer in Lyon, it was 48 euros. The receipt is in the envelope.
  train ticket, 48 euros, receipt attached -> paid
Two nights at the Hotel Astoria came to 310 euros, breakfast included. You will find the receipt attached.
  Two nights at the Hotel Astoria, 310 euros, receipt attached -> a person decides
Sorry, I took a taxi for 25 euros on Tuesday, but I must have lost the receipt somewhere.
  receipt, 25 euros, receipt missing -> asked for the receipt
We had lunch with the people from Porto, 62 euros for three of us. Receipt attached!
  lunch, 62 euros, receipt attached -> paid
My old chair broke, so I bought a new one for 540 euros. The receipt is attached.
  chair, 540 euros, receipt attached -> a person decides
```

## A person decides

![waiting costs nothing, and nobody is passed over](images/a-person-decides.svg)

*waiting costs nothing, and nobody is passed over*

Two cases are waiting now, the hotel and the chair. Waiting is quite an art for a program. It must not sit there with the light on for two weeks. So the state is saved, and the program can be switched off. When Maria has time, she looks at the cases. The hotel: approved. The new chair for five hundred and forty euros: refused. Only now does the process go on, exactly from this point. Four hundred and twenty euros have been paid altogether. And in the file, it says who decided what. That will be important if somebody asks about it in a year.

```text
case B: read, then check, then approved by Maria, then paid
case E: read, then check, then refused by Maria
paid in total: 420 euros
```

## Look back

![six pages, and you can open each of them](images/look-back.svg)

*six pages, and you can open each of them*

And because every state has been kept, we can turn back the pages. The hotel case has left six states behind, from the empty file to the finished payment. We open the one after reading: three hundred and ten euros, next comes the check. If something goes wrong some day, nobody has to guess what happened. You see what the program knew at that moment, and what it did next. You could even go on from an old state, and try out a different way. It is like a diary of the office that nobody has to write. Free agents often do not have that.

```text
case B has left 6 states behind
after reading, it said: 310 euros, next: check
```

## What to remember

![a lot of process, and a little bit of model](images/what-to-remember.svg)

*a lot of process, and a little bit of model*

To sum up. If the steps are known, write them down as a fixed process, and do not leave them to a model. Give the model the part that it is best at, here the reading. Let rules decide, and let a person have the last word when it gets expensive. Have every state saved, and give each payment a key, so that nothing happens twice. Many successful programs with language models look exactly like this: a lot of ordinary process, and a little bit of model. But some tasks need several heads. One who writes, for example, and one who looks over their shoulder.

```text
Hi, I took the train to our customer in Lyon, it was 48 euros. The receipt is in the envelope.
  train ticket, 48 euros, receipt attached -> paid
Two nights at the Hotel Astoria came to 310 euros, breakfast included. You will find the receipt attached.
  Two nights at the Hotel Astoria, 310 euros, receipt attached -> a person decides
Sorry, I took a taxi for 25 euros on Tuesday, but I must have lost the receipt somewhere.
  receipt, 25 euros, receipt missing -> asked for the receipt
We had lunch with the people from Porto, 62 euros for three of us. Receipt attached!
  lunch, 62 euros, receipt attached -> paid
My old chair broke, so I bought a new one for 540 euros. The receipt is attached.
  chair, 540 euros, receipt attached -> a person decides
```

## Everything the demo prints

```text
The power goes off
  case A: 48 euros were paid, and then it went dark

Go on where you were
  after the restart: done so far: read, check; next: pay
  the bank was asked 2 times, and has paid 1 time

The model reads, the rules decide
  Hi, I took the train to our customer in Lyon, it was 48 euros. The receipt is in the envelope.
    train ticket, 48 euros, receipt attached -> paid
  Two nights at the Hotel Astoria came to 310 euros, breakfast included. You will find the receipt attached.
    Two nights at the Hotel Astoria, 310 euros, receipt attached -> a person decides
  Sorry, I took a taxi for 25 euros on Tuesday, but I must have lost the receipt somewhere.
    receipt, 25 euros, receipt missing -> asked for the receipt
  We had lunch with the people from Porto, 62 euros for three of us. Receipt attached!
    lunch, 62 euros, receipt attached -> paid
  My old chair broke, so I bought a new one for 540 euros. The receipt is attached.
    chair, 540 euros, receipt attached -> a person decides

A person decides
  case B: read, then check, then approved by Maria, then paid
  case E: read, then check, then refused by Maria
  paid in total: 420 euros

Look back
  case B has left 6 states behind
  after reading, it said: 310 euros, next: check
```

[Back to the project](../README.md)
