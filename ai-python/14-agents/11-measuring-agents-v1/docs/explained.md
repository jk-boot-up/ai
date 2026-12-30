# Measuring Agents: the story

**I have found the key, says the guesser, every single time. The referee looks, and in four of ten cases, it is still lying there.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Three seekers

![three applicants for one job](images/three-seekers.svg)

*three applicants for one job*

A key is lying in one of twelve places. Now and then, a drawer is stuck, and you have to try again. There are three applicants for the job of finding it. The guesser looks here and there, remembers nothing, and is always in a good mood. The orderly one goes through all the places in turn, and tries again if something is stuck. That takes more thinking, so each step costs twice as much. The hurried one also goes in turn, but never looks twice. If a drawer is stuck, bad luck. Which of them would you hire? Do not decide yet. We have a referee.

```text
guesser: Looks here and there, does not remember anything, and always says that everything went well. 1 cent a step
orderly: Goes through all the places in turn. If something is stuck, it tries again. 2 cents a step
hurried: In turn, but never twice in the same place, even if something is stuck. 1 cent a step
12 places, and the key is somewhere else each time
```

## Look, do not listen

![look at the world, and not at the words](images/look-do-not-listen.svg)

*look at the world, and not at the words*

The guesser comes back, and says: I have found the key! Wonderful, you might think, and pay. But the referee does not say anything. The referee goes into the hall, opens the box, and there lies the key. It has not been found at all. The guesser did not want to cheat. It says that every time, because that is how such sentences usually end. Language models have the same habit. They say, I have cancelled your order, and in the books, nothing has changed. So there is only one rule for a good referee: look at the world, and not at the words.

```text
the guesser says: I have found the key!
the referee looks: the key is still in the hall, box
```

## A thousand times

![what it claims, and what it achieves](images/a-thousand-times.svg)

*what it claims, and what it achieves*

Once is no use, because luck is involved. So each of them has to search a thousand times, in a different flat each time. The guesser says a thousand times that it has the key. In fact, it was only in sixty-two of a hundred cases. The hurried one found it in ninety, and otherwise admitted that it did not. The orderly one always found it. So there are two different numbers here: what an agent claims, and what it achieves. If they are far apart, be careful. An agent that says honestly, I did not manage it, is worth more than one that always shines.

```text
          says it did   really did
guesser          100%          62%
orderly          100%         100%
hurried           90%          90%
```

## What did it cost?

![failures have to be paid for as well](images/what-did-it-cost.svg)

*failures have to be paid for as well*

And the money? The guesser costs eight cents a search, and the orderly one fourteen. So the guesser is cheaper, isn't it? No, because its failures have to be paid for as well. So we divide all the costs by the number of keys that were really found. Then a key from the guesser costs almost thirteen cents, and one from the orderly one fourteen. That is hardly any difference! And the hurried one is the cheapest by far, with not even eight cents. This is the honest price. Whoever only shows you the price of a single step is hiding half of the bill.

```text
          steps   cents   cents for each key
guesser     8.0     8.0                 12.9
orderly     7.0    14.1                 14.1
hurried     6.9     6.9                  7.6
```

## Ten tries are not enough

![with ten tries, you measure luck](images/ten-tries-are-not-enough.svg)

*with ten tries, you measure luck*

How often do you have to measure? We try it with the hurried one. With ten runs, it finds the key in half the cases. You would send it home! With a hundred runs, it is eighty-five per cent. With a thousand, ninety. It has not become any better. The first number was simply bad luck. With ten runs, you may be off by thirty points in either direction. With a hundred, by seven. With a thousand, by two. So if somebody shows you that their new agent is better, after ten tries, smile kindly, and ask for a few hundred more.

```text
   10 runs: the hurried one finds 50%, give or take 31%
  100 runs: the hurried one finds 85%, give or take 7%
 1000 runs: the hurried one finds 90%, give or take 2%
```

## Every single time

![ninety per cent is less than it sounds](images/every-single-time.svg)

*ninety per cent is less than it sounds*

Ninety per cent sounds excellent. At school, that would be the best mark. But an assistant does not work only once. Suppose that it has to do five things for you today, and each works out in ninety per cent of cases. How likely is it that everything goes well? Not even sixty-one per cent. For the guesser, it is nine. Only the orderly one keeps its hundred. So for long tasks with many steps, you need agents that hardly ever fail in a single one. That is why a small improvement, from ninety to ninety-nine, is worth so much in practice.

```text
guesser: once 62%, five times in a row 9%
hurried: once 90%, five times in a row 61%
orderly: once 100%, five times in a row 100%
```

## What to remember

![do not listen, look and count](images/what-to-remember.svg)

*do not listen, look and count*

To sum up. Measure an agent by what has changed in the world, and not by what it says. Let it work many times, because luck is involved, and say how exact your number is. Divide all the costs by the successes, because that is the honest price. And ask how often it works several times in a row. Which one you hire then depends on the task. If a failure is harmless, take the cheap one. If it is expensive, take the orderly one. Our three seekers were simple programs. In the next version, a real language model sits at an order desk, and the referee opens the books.

```text
          says it did   really did
guesser          100%          62%
orderly          100%         100%
hurried           90%          90%
```

## Everything the demo prints

```text
Three seekers
  guesser: Looks here and there, does not remember anything, and always says that everything went well. 1 cent a step
  orderly: Goes through all the places in turn. If something is stuck, it tries again. 2 cents a step
  hurried: In turn, but never twice in the same place, even if something is stuck. 1 cent a step
  12 places, and the key is somewhere else each time

Look, do not listen
  the guesser says: I have found the key!
  the referee looks: the key is still in the hall, box

A thousand times
            says it did   really did
  guesser          100%          62%
  orderly          100%         100%
  hurried           90%          90%

What did it cost
            steps   cents   cents for each key
  guesser     8.0     8.0                 12.9
  orderly     7.0    14.1                 14.1
  hurried     6.9     6.9                  7.6

Ten tries are not enough
     10 runs: the hurried one finds 50%, give or take 31%
    100 runs: the hurried one finds 85%, give or take 7%
   1000 runs: the hurried one finds 90%, give or take 2%

Every single time
  guesser: once 62%, five times in a row 9%
  hurried: once 90%, five times in a row 61%
  orderly: once 100%, five times in a row 100%
```

[Back to the project](../README.md)
