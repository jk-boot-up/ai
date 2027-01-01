# Agent Loop: the story

**A parcel is lost, and the lamp is sold out. Nobody has written down what to do in this case. The agent finds its way, makes two mistakes, and learns from both.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## My order has not arrived

![the next step depends on the last one](images/my-order-has-not-arrived.svg)

*the next step depends on the last one*

Ida writes to your lamp shop. My order has not arrived, please repair this. What has to be done now? That depends! Perhaps the parcel is only late. Perhaps it is lost. Perhaps there is another lamp in stock, and perhaps not. You only know the next step when you have seen the result of the last one. An ordinary program would need a branch for every case. In the last project, the model could ask for a tool once. Now it may go on until the task is done. This is called an agent. It sounds big, and it is a loop.

```text
Ida writes: my order 812 has not arrived. Please repair this.
order (812)
  -> order 812: one red lamp for Ida, parcel P55
send (red lamp)
  -> error: red lamp is not in stock
ask_customer (red lamp)
  -> error: red lamp is not in stock, offer something that is
ask_customer (blue lamp)
  -> Ida says: yes, the blue lamp is fine, please send it
send (blue lamp)
  -> blue lamp is on its way to Ida, parcel P71
parcel (The blue lamp has been sent to Ida via parcel P55. Thank you for your patience!)
  -> parcel P55: lost by the carrier, it will not arrive
the end: The blue lamp is on its way to Ida via parcel P71. Please wait, and let us know if you need further assistance.
really sent: blue lamp
```

## Think, act, look

![twenty lines of Java](images/think-act-look.svg)

*twenty lines of Java*

The loop goes like this. The model reads the task, thinks, and writes down a wish for a tool. Java carries it out, and adds the result to the conversation. Then the model reads everything again, and decides about the next step. And so on, until no more tool is needed. That is the whole agent, about twenty lines of Java. The model itself remembers nothing. Its memory is the conversation, and that gets longer with each step. We give it five tools: look at the order, look for the parcel, look at the stock, ask the customer, and send something.

```text
Ida writes: my order 812 has not arrived. Please repair this.
order (812)
  -> order 812: one red lamp for Ida, parcel P55
send (red lamp)
  -> error: red lamp is not in stock
ask_customer (red lamp)
  -> error: red lamp is not in stock, offer something that is
ask_customer (blue lamp)
  -> Ida says: yes, the blue lamp is fine, please send it
send (blue lamp)
  -> blue lamp is on its way to Ida, parcel P71
parcel (The blue lamp has been sent to Ida via parcel P55. Thank you for your patience!)
  -> parcel P55: lost by the carrier, it will not arrive
the end: The blue lamp is on its way to Ida via parcel P71. Please wait, and let us know if you need further assistance.
really sent: blue lamp
```

## Two mistakes, and it learns

![not straight, but it arrives](images/two-mistakes-and-it-learns.svg)

*not straight, but it arrives*

Let us watch. It looks at the order: one red lamp. At once, it wants to send a new one. Error, the red lamp is not in stock. Then it wants to ask Ida about the red lamp. Error, offer something that is in stock. Now it understands, and offers the blue lamp. Ida says: yes, please send it. And it sends the lamp. Done! It was not the straight way. A person would have looked at the stock first. But it found its way out of two mistakes, by itself. That is what makes an agent an agent. It does not do everything right. It notices when something was wrong.

```text
Ida writes: my order 812 has not arrived. Please repair this.
order (812)
  -> order 812: one red lamp for Ida, parcel P55
send (red lamp)
  -> error: red lamp is not in stock
ask_customer (red lamp)
  -> error: red lamp is not in stock, offer something that is
ask_customer (blue lamp)
  -> Ida says: yes, the blue lamp is fine, please send it
send (blue lamp)
  -> blue lamp is on its way to Ida, parcel P71
parcel (The blue lamp has been sent to Ida via parcel P55. Thank you for your patience!)
  -> parcel P55: lost by the carrier, it will not arrive
the end: The blue lamp is on its way to Ida via parcel P71. Please wait, and let us know if you need further assistance.
really sent: blue lamp
```

## Error messages that help

![write errors as if for a new colleague](images/error-messages-that-help.svg)

*write errors as if for a new colleague*

Why did it get any further after the mistakes? Because of the messages. If our shop had only said error, the agent would have been lost. But it says: not in stock, offer something that is. That is what you would say to a new colleague. We learned this the hard way. On an early attempt, the agent asked Ida the same question ten times. It had no idea what else to do. So for an agent, an error message is not the end of something. It is a signpost. Write down what was wrong, and where to go from here.

```text
Ida writes: my order 812 has not arrived. Please repair this.
order (812)
  -> order 812: one red lamp for Ida, parcel P55
send (red lamp)
  -> error: red lamp is not in stock
ask_customer (red lamp)
  -> error: red lamp is not in stock, offer something that is
ask_customer (blue lamp)
  -> Ida says: yes, the blue lamp is fine, please send it
send (blue lamp)
  -> blue lamp is on its way to Ida, parcel P71
parcel (The blue lamp has been sent to Ida via parcel P55. Thank you for your patience!)
  -> parcel P55: lost by the carrier, it will not arrive
the end: The blue lamp is on its way to Ida via parcel P71. Please wait, and let us know if you need further assistance.
really sent: blue lamp
```

## Everything is done, dear Ida!

![look at what was done, not at what is said](images/everything-is-done-dear-ida.svg)

*look at what was done, not at what is said*

Now for the most dangerous mistake. An agent says: everything is done, dear Ida! And nothing was done at all. This really happened in our first attempts. The model is not lying on purpose. This sentence simply fits well at the end of such a conversation. So our program does not ask the agent whether it is done. It looks for itself. Was a lamp sent? If not, the agent is sent back to work. Here, we have built a little liar that always claims the same. It is caught twice, and then it is over. Trust is good, but one line of Java is better.

```text
says: Everything is done, dear Ida!
  -> not finished yet
says: Everything is done, dear Ida!
  -> not finished yet
the end: stopped after 2 steps, a person has to take over
really sent: nothing
```

## When it has to stop

![confused is allowed, damage is not](images/when-it-has-to-stop.svg)

*confused is allowed, damage is not*

How long may it take? If an agent is stuck, it will not notice, and every step costs time or money. So there is a limit. After twelve steps, it is over, and a person takes over. In our example with only two steps, nothing has been sent, and nothing is broken. That is the second part of the safety. The shop protects itself. Nothing is sent without Ida's consent, and never twice. These rules are not only in the prompt, they are in the method itself. An agent may be as confused as it likes. It cannot do more than your tools allow.

```text
order (812)
  -> order 812: one red lamp for Ida, parcel P55
send (red lamp)
  -> error: red lamp is not in stock
ask_customer (red lamp)
  -> error: red lamp is not in stock, offer something that is
the end: stopped after 2 steps, a person has to take over
really sent: nothing
```

## What to remember

![a loop, and a fence around it](images/what-to-remember.svg)

*a loop, and a fence around it*

To sum up. An agent is a model in a loop: think, act, look, and again. It is good for tasks whose steps nobody knows beforehand. It makes detours and mistakes, and with good error messages, it finds its way back. Set a limit, and hand over to a person in the end. Check yourself whether the goal was reached, and never simply believe it. And put the important rules into the tools, and not only into the prompt. If the steps are always the same, leave the agent out, and write an ordinary program. Then everybody is happier, and so is Ida.

```text
Ida writes: my order 812 has not arrived. Please repair this.
order (812)
  -> order 812: one red lamp for Ida, parcel P55
send (red lamp)
  -> error: red lamp is not in stock
ask_customer (red lamp)
  -> error: red lamp is not in stock, offer something that is
ask_customer (blue lamp)
  -> Ida says: yes, the blue lamp is fine, please send it
send (blue lamp)
  -> blue lamp is on its way to Ida, parcel P71
parcel (The blue lamp has been sent to Ida via parcel P55. Thank you for your patience!)
  -> parcel P55: lost by the carrier, it will not arrive
the end: The blue lamp is on its way to Ida via parcel P71. Please wait, and let us know if you need further assistance.
really sent: blue lamp
```

## Everything the demo prints

```text
Step by step
  Ida writes: my order 812 has not arrived. Please repair this.
  order (812)
    -> order 812: one red lamp for Ida, parcel P55
  send (red lamp)
    -> error: red lamp is not in stock
  ask_customer (red lamp)
    -> error: red lamp is not in stock, offer something that is
  ask_customer (blue lamp)
    -> Ida says: yes, the blue lamp is fine, please send it
  send (blue lamp)
    -> blue lamp is on its way to Ida, parcel P71
  parcel (The blue lamp has been sent to Ida via parcel P55. Thank you for your patience!)
    -> parcel P55: lost by the carrier, it will not arrive
  the end: The blue lamp is on its way to Ida via parcel P71. Please wait, and let us know if you need further assistance.
  really sent: blue lamp

Not enough steps
  order (812)
    -> order 812: one red lamp for Ida, parcel P55
  send (red lamp)
    -> error: red lamp is not in stock
  ask_customer (red lamp)
    -> error: red lamp is not in stock, offer something that is
  the end: stopped after 2 steps, a person has to take over
  really sent: nothing

An agent that only claims it
  says: Everything is done, dear Ida!
    -> not finished yet
  says: Everything is done, dear Ida!
    -> not finished yet
  the end: stopped after 2 steps, a person has to take over
  really sent: nothing
```

[Back to the project](../README.md)
