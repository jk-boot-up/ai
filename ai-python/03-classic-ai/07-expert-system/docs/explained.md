# Expert System: the story

**A car will not start. A program asks a few questions, finds the cause, and says why.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A mechanic in a box

![his knowledge, written down as rules](images/a-mechanic-in-a-box.svg)

*his knowledge, written down as rules*

It is seven in the morning, you are late, and the car does not start. You call a mechanic. He asks two or three questions, and says: it is the battery. How did he know? He has seen it a hundred times. In his head there are rules, like: if the lamps are dark, the battery is flat. In the nineteen eighties, people had an idea. Sit down with the mechanic, ask him for all his rules, and write them into a computer. Then everybody has a mechanic at home. Such a program is called an expert system.

```text
if the lamps are dark, then the battery is flat (80%)
if it only clicks, then the battery is flat (50%)
if it is very cold and it only clicks, then the battery is flat (60%)
if the engine turns and the tank is empty, then there is no fuel (95%)
if the engine turns and it smells of fuel, then the spark plugs are wet (70%)
if the lamps are bright and it only clicks, then the starter is broken (75%)
```

## A few good questions

![three answers, one cause, and the reasons](images/a-few-good-questions.svg)

*three answers, one cause, and the reasons*

Let us try it. The program asks: are the lamps dark? Yes. Do you hear only a click when you turn the key? Yes. Is it very cold outside? Yes. And now it answers: the battery is flat. It is ninety-six percent sure. Charge it, or start with the help of another car. Then comes the best part. It says why. Because the lamps are dark, because it only clicks, and because it is cold. You can check each reason yourself. A doctor or a judge would insist on that.

```text
Are the lamps dark? yes
Do you hear only a click when you turn the key? yes
Is it very cold outside? yes
Does the engine turn, but not start? no
=> the battery is flat, 96% sure: charge it, or start with the help of another car
   because the lamps are dark
   because it only clicks
   because it is very cold and it only clicks
```

## How sure is it?

![each reason takes away a part of the doubt](images/how-sure-is-it.svg)

*each reason takes away a part of the doubt*

The mechanic says: when the lamps are dark, it is the battery in eight of ten cases. When it only clicks, in five of ten. What if both are true? You cannot add them up, because that would be more than certain. Think of it like this. After the dark lamps, a doubt of twenty percent is left. The click takes away half of that doubt. Ten percent are left. The cold takes away a bit more, and four percent are left. So each new reason makes us surer, but we never reach more than one hundred.

```text
80% and 50% together: 90%, and with 60% more: 96%
```

## Another car, other questions

![the same program, another way through the rules](images/another-car-other-questions.svg)

*the same program, another way through the rules*

The next driver has another problem. The lamps are fine, there is no click, and the engine turns, but does not start. Does the gauge show an empty tank? No. Does it smell of fuel? Yes! Then the spark plugs are wet. Wait ten minutes, and try again. The program did not change at all. It is the same small machine, which goes through the rules. The knowledge lies beside it, in a list. That was the great idea: keep what you know apart from how you think.

```text
Are the lamps dark? no
Do you hear only a click when you turn the key? no
Is it very cold outside? no
Does the engine turn, but not start? yes
Does the fuel gauge show empty? no
Does it smell of fuel? yes
=> the spark plugs are wet, 70% sure: wait ten minutes, and try again
   because the engine turns and it smells of fuel
```

## What nobody wrote down

![no rule fits](images/what-nobody-wrote-down.svg)

*no rule fits*

Now a third car. The engine turns, the tank is full, and there is no smell. What does the program say? I do not know. That is honest, but it is also the end of its wisdom. In truth, a marten has bitten through a cable. A real mechanic would open the bonnet and see it. The program knows only what somebody wrote down. We can add a rule about martens, and next time it will know. But for every surprise in the world, somebody has to write a rule.

```text
Are the lamps dark? no
Do you hear only a click when you turn the key? no
Is it very cold outside? no
Does the engine turn, but not start? yes
Does the fuel gauge show empty? no
Does it smell of fuel? no
=> I do not know
```

## Why they went out of fashion

![knowledge that is written by hand does not grow well](images/why-they-went-out-of-fashion.svg)

*knowledge that is written by hand does not grow well*

Expert systems were a great success, and then a great disappointment. With fifty rules, they worked well. With five thousand, nobody understood them any more. A new rule fixed one case, and broke another. And the worst thing was: experts cannot put everything into words. How do you recognise your grandmother? You just do. Nobody could write a rule for that. So people turned the question round. What if we do not write the rules, but let the computer find them in examples? That is machine learning, and it is where this course goes next.

```text
Are the lamps dark? no
Do you hear only a click when you turn the key? no
Is it very cold outside? no
Does the engine turn, but not start? yes
Does the fuel gauge show empty? no
Does it smell of fuel? no
Has a marten been seen near the car? yes
=> a cable was bitten through, 60% sure: ask a mechanic
   because the engine turns and there is a marten in the garage
```

## What to remember

![rules in, reasons out](images/what-to-remember.svg)

*rules in, reasons out*

To sum up. An expert system holds the knowledge of a person as rules. It asks questions, finds the cause, says how sure it is, and gives its reasons. The knowledge is kept apart from the program, so it can grow without new code. Several reasons make an answer surer, but never more than certain. And its limit is simple: it knows only what somebody has written down. Where good rules exist and reasons matter, it is still a good choice today.

```text
Are the lamps dark? yes
Do you hear only a click when you turn the key? yes
Is it very cold outside? yes
Does the engine turn, but not start? no
=> the battery is flat, 96% sure: charge it, or start with the help of another car
   because the lamps are dark
   because it only clicks
   because it is very cold and it only clicks
```

## Everything the demo prints

```text
What the mechanic knows
  if the lamps are dark, then the battery is flat (80%)
  if it only clicks, then the battery is flat (50%)
  if it is very cold and it only clicks, then the battery is flat (60%)
  if the engine turns and the tank is empty, then there is no fuel (95%)
  if the engine turns and it smells of fuel, then the spark plugs are wet (70%)
  if the lamps are bright and it only clicks, then the starter is broken (75%)

A cold morning
  Are the lamps dark? yes
  Do you hear only a click when you turn the key? yes
  Is it very cold outside? yes
  Does the engine turn, but not start? no
  => the battery is flat, 96% sure: charge it, or start with the help of another car
     because the lamps are dark
     because it only clicks
     because it is very cold and it only clicks

Several reasons make it surer
  80% and 50% together: 90%, and with 60% more: 96%

Another car
  Are the lamps dark? no
  Do you hear only a click when you turn the key? no
  Is it very cold outside? no
  Does the engine turn, but not start? yes
  Does the fuel gauge show empty? no
  Does it smell of fuel? yes
  => the spark plugs are wet, 70% sure: wait ten minutes, and try again
     because the engine turns and it smells of fuel

Something that nobody wrote down
  Are the lamps dark? no
  Do you hear only a click when you turn the key? no
  Is it very cold outside? no
  Does the engine turn, but not start? yes
  Does the fuel gauge show empty? no
  Does it smell of fuel? no
  => I do not know

One more rule
  Are the lamps dark? no
  Do you hear only a click when you turn the key? no
  Is it very cold outside? no
  Does the engine turn, but not start? yes
  Does the fuel gauge show empty? no
  Does it smell of fuel? no
  Has a marten been seen near the car? yes
  => a cable was bitten through, 60% sure: ask a mechanic
     because the engine turns and there is a marten in the garage
```

[Back to the project](../README.md)
