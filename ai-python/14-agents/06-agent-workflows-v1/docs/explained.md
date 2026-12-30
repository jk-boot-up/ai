# Agent Workflows: the story

**Not every task needs an assistant that decides everything by itself. Often, fixed steps are better, with a person who has the last word.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Five letters

![a fixed track, like a tram](images/five-letters.svg)

*a fixed track, like a tram*

In a small office, five letters lie on the table. A train ticket for forty-eight euros. A hotel for three hundred and ten. A taxi, but the receipt is lost. A lunch, and a new office chair for more than five hundred euros. Everybody wants their money back. Should we give that to an assistant, and say: you will manage? With money, that is a risky idea. We know exactly what has to be done: read, check, pay. So we lay down a fixed track. The model may help with the reading, because it is good at that. But it is not allowed to decide which way to go.

```text
case A: Train to the customer, 48 euros, receipt attached.
case B: Hotel for two nights, 310 euros, receipt attached.
case C: Taxi, 25 euros, I have lost the receipt.
case D: Lunch with a customer, 62 euros, receipt attached.
case E: A new office chair, 540 euros, receipt attached.
```

## The power goes off

![paid, but nobody has written it down](images/the-power-goes-off.svg)

*paid, but nobody has written it down*

The process begins with the first letter. It reads: train, forty-eight euros, with a receipt. It checks: that is a small sum, so it may be paid. It pays. And exactly at this moment, the power goes off. The money has gone, but the process had no time to write that down. What now? If we begin again from the start, the train is paid twice. If we leave it out, we may be wrong as well, because nobody knows whether the payment went through. This is not a rare accident. With thousands of letters, something like that happens every week.

```text
just after the payment of 48 euros, and before it was noted down
```

## Go on where you were

![press as often as you like, it comes once](images/go-on-where-you-were.svg)

*press as often as you like, it comes once*

Two simple ideas save us. First, after every step, the process writes into a file where each case is. After the restart, it opens the file, and reads: the train is about to be paid. So it pays. A second time? Yes, and here comes the other idea. Every payment has a key, here the name of the case. The bank sees the key, and says: I have already done that one. And it does nothing. In the end, the bank was asked three times, and has paid two cases. It is like the button in a lift. You can press it ten times, and it still comes only once.

```text
after the restart, case A is at: pay
the bank was asked 3 times, and has paid 2 cases
```

## Who has to wait?

![the rules decide, and not the model](images/who-has-to-wait.svg)

*the rules decide, and not the model*

Now the process works through all the letters, and then stops. The train and the lunch are done. For the taxi, there is no receipt, so somebody has to ask back. And the hotel and the chair are waiting for a person, because they cost more than a hundred euros. This limit stands in the program, as a simple comparison. Why not just tell the model to be careful with large sums? Because a model can be mistaken, or it can be talked into something by a clever letter. A comparison cannot be talked into anything. So whatever must never go wrong belongs in the rules.

```text
case A: done
case B: wait for a person
case C: ask back
case D: done
case E: wait for a person
```

## Maria decides

![only a person leads out of the waiting room](images/maria-decides.svg)

*only a person leads out of the waiting room*

Maria comes back from her break, and finds two cases in the waiting room. The hotel? Yes, that was the trip to the customer. She approves it, and the process goes on and pays. The office chair? No, we have already ordered some. Refused, and nothing is paid. The process has all the time in the world. It can wait for a minute, or for three weeks, because everything is in the file. And for each case, there is a list: read, checked, approved by Maria, paid. If somebody asks in a year why the hotel was paid, the answer is there. That is good for the office, and good for Maria.

```text
case B: read, then check, then approved by Maria, then pay
case E: read, then check, then refused by Maria
paid in total: 420 euros
```

## How much is left for Maria?

![whoever has to approve everything reads nothing](images/how-much-is-left-for-maria.svg)

*whoever has to approve everything reads nothing*

How high should the limit be? If it is zero, Maria has to look at everything, except for the taxi without a receipt. That is four of five cases. It sounds safe, but it is not. Whoever has to approve a hundred cases a day no longer reads them after a while. They only click. With a limit of a hundred euros, it is two, and with four hundred, only one. So choose the limit in such a way that Maria sees what really matters, and has enough time for it. And have a small sample of the others checked as well. Trust is good, but now and then, you should have a look.

```text
up to   0 euros without asking: a person looks at 4 of 5 cases
up to 100 euros without asking: a person looks at 2 of 5 cases
up to 400 euros without asking: a person looks at 1 of 5 cases
```

## What to remember

![boring is good, when money is involved](images/what-to-remember.svg)

*boring is good, when money is involved*

To sum up. If the steps are known, lay down a fixed track. The model helps where language is needed, and the rules decide where to go. Save the state after each step, so that a power cut does no harm. Give everything that cannot be taken back a key, so that it never happens twice. And let a person decide where it matters, but only there. It is not very exciting, and that is exactly what is good about it. In the next version, a library takes over the saving and the waiting, and we only draw the track.

```text
case A: done
case B: wait for a person
case C: ask back
case D: done
case E: wait for a person
```

## Everything the demo prints

```text
Five letters
  case A: Train to the customer, 48 euros, receipt attached.
  case B: Hotel for two nights, 310 euros, receipt attached.
  case C: Taxi, 25 euros, I have lost the receipt.
  case D: Lunch with a customer, 62 euros, receipt attached.
  case E: A new office chair, 540 euros, receipt attached.

The power goes off
  just after the payment of 48 euros, and before it was noted down

Go on where you were
  after the restart, case A is at: pay
  the bank was asked 3 times, and has paid 2 cases

Who has to wait
  case A: done
  case B: wait for a person
  case C: ask back
  case D: done
  case E: wait for a person

A person decides
  case B: read, then check, then approved by Maria, then pay
  case E: read, then check, then refused by Maria
  paid in total: 420 euros

How much is left for the person
  up to   0 euros without asking: a person looks at 4 of 5 cases
  up to 100 euros without asking: a person looks at 2 of 5 cases
  up to 400 euros without asking: a person looks at 1 of 5 cases
```

[Back to the project](../README.md)
