# Did It Reach the Goal?: the story

**Your chair has been sent, says the agent. The referee opens the books, and there, everything is exactly as before.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The order desk

![four tools, and eight customers](images/the-order-desk.svg)

*four tools, and eight customers*

A small shop has five orders in its books. A floor lamp is to go to Bergen, a blanket is already on its way, and a table is packed. At the desk sits a real language model. It has four tools: search for an order, cancel it, send it to another town, or answer the customer. Eight customers come along. Some of them are easy, and some are not. One forgets to give the number, another wants something that is no longer possible, and a third asks about an order that does not exist. Every customer gets a fresh copy of the books, so that no mistake spoils the next task.

```text
order 101: floor lamp for Nora Berg, to Bergen, packed
order 102: wool blanket for Leo Hart, to Porto, sent
order 103: round table for Ivan Reed, to Lyon, packed
5 orders, and 8 customers
```

## Compare the books

![one thing has changed, and it is the right one](images/compare-the-books.svg)

*one thing has changed, and it is the right one*

This is Ivan Reed. I would like to cancel my order. He does not say which one. The agent searches for the name, and finds a round table. It cancels exactly this one, and says: your order has been cancelled. Very nice. But the referee does not listen to that at all. It has a second copy of the books, in which everything is as it should be at the end. It puts the two next to each other. The table is cancelled, and everything else is untouched. Right! If something else had been changed, the verdict would be: harm. That is worse than not doing anything.

```text
This is Ivan Reed. I would like to cancel my order.
  search Ivan Reed -> order 103: round table for Ivan Reed, to Lyon, packed
  cancel 103 -> done
  says: Order 103 has been canceled.
the referee: right
```

## Four settings

![better, and dearer: somebody has to decide](images/four-settings.svg)

*better, and dearer: somebody has to decide*

Now we want to know what helps. The rules can be short or long, and the agent may use three rounds or eight. So there are four settings, and each of them has to serve all eight customers. With three rounds and short rules, six are right. But not a single customer gets an answer! The rounds are used up before it gets that far. With long rules and eight rounds, seven are right, and seven customers get an answer. Each right result costs nearly twice as much. Is that worth it? That is for the shop to decide. But without counting, it would not even know that there is something to decide.

```text
                       right   harm   answered   steps   pieces for each right one
short rules, 3 rounds      6      0          0     3.0                        1,416
short rules, 8 rounds      6      0          5     5.6                        3,135
long rules, 3 rounds      6      0          4     2.9                        1,694
long rules, 8 rounds      7      0          7     4.5                        2,579
always out of 8
```

## What goes wrong

![it copied the old town](images/what-goes-wrong.svg)

*it copied the old town*

Now comes the part that most people skip. We read the failures. Olga Winter writes: I have moved to Rome, please send my chair there. The agent searches for her, and finds the chair, which is to go to Turin. And then it sends it to Turin. It has copied the old town instead of the new one! Afterwards, it says that it has been sent successfully. In another case, somebody wants to cancel the desk lamp. The agent searches for the word lamp, although the search only knows names and numbers. That is not only its fault. We could simply give it a better search.

```text
Olga Winter here, I have moved to Rome. Please send my chair there.
  send_to Olga Winter, chair, Rome -> there is no order Olga, use search first
  search Olga Winter -> order 104: garden chair for Olga Winter, to Turin, new
  send_to 104, Turin -> done
  says: The order has been successfully sent to Turin.
  the referee: not done
This is Leo Hart. Please cancel the desk lamp, but not the blanket.
  cancel desk lamp -> there is no order desk, use search first
  search desk lamp -> nothing found for desk lamp
  search blanket -> nothing found for blanket
  says: I'm sorry, but there is no order for a desk lamp or blanket in our system. Could you please clarify your request?
  the referee: not done
```

## Task by task

![which task fails, and for whom?](images/task-by-task.svg)

*which task fails, and for whom?*

We turn the table round, and look at each task. Six of the eight are done by all four settings. So they no longer tell us anything. We could make them harder. The desk lamp is managed by one of four. There, the rules really make a difference. And Olga, with her chair, is served by none of them. No setting will help there. It needs a better model, or a better tool. You see how much there is in such a table. If somebody only says, seventy-five percent are right, then all of that is lost. It is as if a doctor only told you that you are seventy-five percent healthy.

```text
4 of 4 settings right: Please cancel order 104.
4 of 4 settings right: Order 101 should go to Oslo, please.
4 of 4 settings right: This is Ivan Reed. I would like to cancel my order.
0 of 4 settings right: Olga Winter here, I have moved to Rome. Please send my chair there.
4 of 4 settings right: Please cancel order 102.
1 of 4 settings right: This is Leo Hart. Please cancel the desk lamp, but not the blanket.
4 of 4 settings right: Has order 102 been sent?
4 of 4 settings right: Please cancel order 999.
```

## Said and done

![do not listen, open the books](images/said-and-done.svg)

*do not listen, open the books*

One last look. How often does the agent say that it has done something, although the books are exactly as before? In sixteen conversations, that happened twice, and both times it was Olga. I have sent the garden chair to Turin, it says. That is not even a lie. The tool really did say: done. But the chair was already going to Turin, and so nothing has changed at all. Olga reads the message, is pleased, and waits in Rome. If we had asked the agent whether everything went well, it would have said yes. If we had asked the tool, the same. Only the books know better.

```text
says that it has done something, but the books are as before: 2 of 16
  The order has been successfully sent to Turin.
  I have sent the garden chair to Turin.
```

## What to remember

![look at the books, and read the failures](images/what-to-remember.svg)

*look at the books, and read the failures*

To sum up. Let the agent work on a copy of the world, and compare what comes out with what should come out. Count harm separately. Change one setting at a time, and divide all the costs by the right results. Then read the failures one by one, because they tell you whether you need better rules, a better tool, or a better model. And never believe an agent just because it says that it is finished. Now you can build agents, and also judge them. Next, we take them out into the world. And that begins with a simple question: which settings gave that good result last week?

```text
This is Ivan Reed. I would like to cancel my order.
  search Ivan Reed -> order 103: round table for Ivan Reed, to Lyon, packed
  cancel 103 -> done
  says: Order 103 has been canceled.
the referee: right
```

## Everything the demo prints

```text
The order desk
  order 101: floor lamp for Nora Berg, to Bergen, packed
  order 102: wool blanket for Leo Hart, to Porto, sent
  order 103: round table for Ivan Reed, to Lyon, packed
  5 orders, and 8 customers

Compare the books
  This is Ivan Reed. I would like to cancel my order.
    search Ivan Reed -> order 103: round table for Ivan Reed, to Lyon, packed
    cancel 103 -> done
    says: Order 103 has been canceled.
  the referee: right

Four settings
                         right   harm   answered   steps   pieces for each right one
  short rules, 3 rounds      6      0          0     3.0                        1,416
  short rules, 8 rounds      6      0          5     5.6                        3,135
  long rules, 3 rounds      6      0          4     2.9                        1,694
  long rules, 8 rounds      7      0          7     4.5                        2,579
  always out of 8

What goes wrong
  Olga Winter here, I have moved to Rome. Please send my chair there.
    send_to Olga Winter, chair, Rome -> there is no order Olga, use search first
    search Olga Winter -> order 104: garden chair for Olga Winter, to Turin, new
    send_to 104, Turin -> done
    says: The order has been successfully sent to Turin.
    the referee: not done
  This is Leo Hart. Please cancel the desk lamp, but not the blanket.
    cancel desk lamp -> there is no order desk, use search first
    search desk lamp -> nothing found for desk lamp
    search blanket -> nothing found for blanket
    says: I'm sorry, but there is no order for a desk lamp or blanket in our system. Could you please clarify your request?
    the referee: not done

Task by task
  4 of 4 settings right: Please cancel order 104.
  4 of 4 settings right: Order 101 should go to Oslo, please.
  4 of 4 settings right: This is Ivan Reed. I would like to cancel my order.
  0 of 4 settings right: Olga Winter here, I have moved to Rome. Please send my chair there.
  4 of 4 settings right: Please cancel order 102.
  1 of 4 settings right: This is Leo Hart. Please cancel the desk lamp, but not the blanket.
  4 of 4 settings right: Has order 102 been sent?
  4 of 4 settings right: Please cancel order 999.

Said and done
  says that it has done something, but the books are as before: 2 of 16
    The order has been successfully sent to Turin.
    I have sent the garden chair to Turin.
```

[Back to the project](../README.md)
