# Agent Loop with LangChain4j: the story

**The library runs the loop, and we only write the tools. The same task, and the agent takes another way, without ever looking at the order. Is that a problem?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The loop is already there

![the loop is already built in](images/the-loop-is-already-there.svg)

*the loop is already built in*

Ida's parcel is lost again, and we repair her order once more. By hand, we wrote a loop for it: think, act, look, and again. With the library, we do not write any loop at all. We give the assistant five tools, from looking at the order to sending a lamp. Then we call one method with the task. And the library goes on by itself, as long as the model asks for tools. That is all there is to it. So every assistant with tools is already a little agent. What is left for us is the interesting part. What may it do, and when is it really done?

```text
Ida writes: my order 812 has not arrived. Please repair this.
parcel (812)
  -> error: there is no parcel 812, the number is written on the order
askCustomer (red lamp)
  -> error: red lamp is not in stock, offer something that is
askCustomer (blue lamp)
  -> Ida says: yes, the blue lamp is fine, please send it
send (blue lamp)
  -> blue lamp is on its way to Ida, parcel P71
the end: The blue lamp is on its way to Ida via parcel P71.
really sent: blue lamp
```

## Another way to the goal

![another way, and the same goal](images/another-way-to-the-goal.svg)

*another way, and the same goal*

Let us see what it does. It looks for a parcel, but with the number of the order. Error, there is no such parcel. Then it offers Ida a red lamp. Error, sold out, offer something else. So it offers the blue lamp, Ida agrees, and it is sent. Four steps, and the work is done! By hand, it had been another way. There, it had read the order first. The same model, the same task, the same shop. Only the tools stood in another order in the list, and that was enough. So never expect an agent to walk the same way each time. It is not a program, it is more like a hiker.

```text
Ida writes: my order 812 has not arrived. Please repair this.
parcel (812)
  -> error: there is no parcel 812, the number is written on the order
askCustomer (red lamp)
  -> error: red lamp is not in stock, offer something that is
askCustomer (blue lamp)
  -> Ida says: yes, the blue lamp is fine, please send it
send (blue lamp)
  -> blue lamp is on its way to Ida, parcel P71
the end: The blue lamp is on its way to Ida via parcel P71.
really sent: blue lamp
```

## Lucky, or good?

![a good result can still be luck](images/lucky-or-good.svg)

*a good result can still be luck*

Did you notice something? This time, the agent never looked at the order at all. It offered lamps because the shop sells lamps. That went well. But what if Ida had ordered two of them? Then she would only have got one, and the agent would have been proud of itself. The result is right, and the way was luck. So look at the steps from time to time, and not only at the end. If a step must never be left out, do not ask for it in the prompt. Let the tool insist on it. Nothing is sent before the order has been read. One line of Java, and luck is no longer needed.

```text
Ida writes: my order 812 has not arrived. Please repair this.
parcel (812)
  -> error: there is no parcel 812, the number is written on the order
askCustomer (red lamp)
  -> error: red lamp is not in stock, offer something that is
askCustomer (blue lamp)
  -> Ida says: yes, the blue lamp is fine, please send it
send (blue lamp)
  -> blue lamp is on its way to Ida, parcel P71
the end: The blue lamp is on its way to Ida via parcel P71.
really sent: blue lamp
```

## The tool that says no

![rules in the tool are always kept](images/the-tool-that-says-no.svg)

*rules in the tool are always kept*

On another attempt, we saw something even more exciting. The agent found out that there were four blue lamps, and wanted to send one right away. Without asking Ida! That would have been a surprise in the mail. But the tool said no. Ida ordered a red lamp, and has not agreed to a blue one, so ask her first. And the agent asked. In the rules, we had not even mentioned it, we had simply forgotten. The shop protected itself all the same. That is why such things belong into the tools. There, they also work if the prompt is incomplete, and if the model has a bad day.

```text
Ida writes: my order 812 has not arrived. Please repair this.
parcel (812)
  -> error: there is no parcel 812, the number is written on the order
askCustomer (red lamp)
  -> error: red lamp is not in stock, offer something that is
askCustomer (blue lamp)
  -> Ida says: yes, the blue lamp is fine, please send it
send (blue lamp)
  -> blue lamp is on its way to Ida, parcel P71
the end: The blue lamp is on its way to Ida via parcel P71.
really sent: blue lamp
```

## The library believes everything

![only you know what done means](images/the-library-believes-everything.svg)

*only you know what done means*

What does the library do with an agent that only claims to be done? It believes it. As soon as no more tool is asked for, its work is over. Everything is done, dear Ida, and the method returns this beautiful sentence. So we put our own check around it. Was a lamp really sent? If not, the agent is sent back to work, three times at most. Then a person takes over. These are a few lines, and they make the difference between a nice demonstration and a system that you can rely on. No library can do this for you, because only you know what your goal is.

```text
says: Everything is done, dear Ida!
  -> not finished yet
says: Everything is done, dear Ida!
  -> not finished yet
says: Everything is done, dear Ida!
  -> not finished yet
the end: stopped after 3 attempts: a person has to take over
really sent: nothing
```

## An error that was hiding

![only catch what you expect](images/an-error-that-was-hiding.svg)

*only catch what you expect*

A small confession at the end. When there are too many steps, the library throws an exception. We caught it, and wrote: stopped, too many steps. That looked good. Only by chance did we notice that a completely different error was hiding behind it. Something in our recording was broken, and our program cheerfully said: too many steps. It would have taken a long time to find. So now we look closely at what we catch, and everything else is passed on. With agents, this is especially important. They always have an excuse ready, and your program should not help them with it.

```text
parcel (812)
  -> error: there is no parcel 812, the number is written on the order
askCustomer (red lamp)
  -> error: red lamp is not in stock, offer something that is
the end: stopped, too many steps: a person has to take over
really sent: nothing
```

## What to remember

![the loop is free, the fence is yours](images/what-to-remember.svg)

*the loop is free, the fence is yours*

To sum up. Whoever gives tools to an assistant in this library already has an agent, and the loop comes for free. It does not always take the same way, so test the result, and look at the steps. A good result can be luck. Whatever must always be kept belongs into the tools, where nobody can forget it. The library stops when the model stops, so check yourself whether the goal was reached. Set a limit, and only catch the errors that you expect. Then your agent may wander about as it likes. It will arrive, or you will hear about it.

```text
Ida writes: my order 812 has not arrived. Please repair this.
parcel (812)
  -> error: there is no parcel 812, the number is written on the order
askCustomer (red lamp)
  -> error: red lamp is not in stock, offer something that is
askCustomer (blue lamp)
  -> Ida says: yes, the blue lamp is fine, please send it
send (blue lamp)
  -> blue lamp is on its way to Ida, parcel P71
the end: The blue lamp is on its way to Ida via parcel P71.
really sent: blue lamp
```

## Everything the demo prints

```text
The library runs the loop
  Ida writes: my order 812 has not arrived. Please repair this.
  parcel (812)
    -> error: there is no parcel 812, the number is written on the order
  askCustomer (red lamp)
    -> error: red lamp is not in stock, offer something that is
  askCustomer (blue lamp)
    -> Ida says: yes, the blue lamp is fine, please send it
  send (blue lamp)
    -> blue lamp is on its way to Ida, parcel P71
  the end: The blue lamp is on its way to Ida via parcel P71.
  really sent: blue lamp

Not enough steps
  parcel (812)
    -> error: there is no parcel 812, the number is written on the order
  askCustomer (red lamp)
    -> error: red lamp is not in stock, offer something that is
  the end: stopped, too many steps: a person has to take over
  really sent: nothing

An agent that only claims it
  says: Everything is done, dear Ida!
    -> not finished yet
  says: Everything is done, dear Ida!
    -> not finished yet
  says: Everything is done, dear Ida!
    -> not finished yet
  the end: stopped after 3 attempts: a person has to take over
  really sent: nothing
```

[Back to the project](../README.md)
