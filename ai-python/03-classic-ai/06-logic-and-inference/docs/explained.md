# Logic and Inference: the story

**Who ate the cake? A detective draws conclusions from facts and rules, forwards and backwards.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Who ate the cake?

![four facts, but no answer yet](images/who-ate-the-cake.svg)

*four facts, but no answer yet*

The cake is gone. A detective comes into the house, and looks around. She finds four things. The window is closed. The dog was in the garden all afternoon. There are crumbs on the sofa. And Tom has chocolate on his sleeve. These are facts. She has seen them, and nobody can deny them. But no fact says who ate the cake. She has to draw a conclusion. How does she do that, and can a computer do the same?

```text
Tom has chocolate on his sleeve
crumbs on the sofa
dog was in the garden
window closed
```

## One thing leads to another

![from the facts at the bottom to the answer at the top](images/one-thing-leads-to-another.svg)

*from the facts at the bottom to the answer at the top*

Besides facts, the detective knows rules. A rule says: if this is true, then that is true as well. If the window was closed, nobody came from outside. That is a new fact, and it can be used for the next rule. If nobody came from outside, and the dog was in the garden, then it was somebody in the family. If there are crumbs on the sofa, the cake was eaten there. If Tom has chocolate on his sleeve, he touched it. And all of that together means: Tom ate the cake. We apply rules until nothing new comes out. This is called reasoning forwards.

```text
window closed
  so: nobody came from outside
dog was in the garden and nobody came from outside
  so: somebody in the family did it
crumbs on the sofa
  so: the cake was eaten on the sofa
Tom has chocolate on his sleeve
  so: Tom touched the cake
Tom touched the cake and somebody in the family did it and the cake was eaten on the sofa
  so: Tom ate the cake
```

## Begin with the question

![from the question down to the facts](images/begin-with-the-question.svg)

*from the question down to the facts*

You can also go the other way. Begin with the question: did Tom eat the cake? Which rule would tell us that? One that needs three things: Tom touched it, it was the family, and it was eaten on the sofa. So now there are three smaller questions. For each one, we look for a rule again, until we arrive at facts that we have seen. It is like a child who keeps asking: and why? The good thing is that we only look at what matters for this question. And at the end, we have a complete proof that anybody can check.

```text
Tom has chocolate on his sleeve: a fact
Tom touched the cake: because Tom has chocolate on his sleeve
dog was in the garden: a fact
window closed: a fact
nobody came from outside: because window closed
somebody in the family did it: because dog was in the garden and nobody came from outside
crumbs on the sofa: a fact
the cake was eaten on the sofa: because crumbs on the sofa
Tom ate the cake: because Tom touched the cake and somebody in the family did it and the cake was eaten on the sofa
```

## Not proved does not mean false

![no proof is not the same as no](images/not-proved-does-not-mean-false.svg)

*no proof is not the same as no*

Now somebody asks: and what about Mia? Did she touch the cake? The program looks for a proof, and finds none. Does that mean that Mia did not touch it? Careful! It only means that nothing we know proves it. Perhaps nobody has looked at her sleeve. Many computer systems make this mistake quietly. They say no when they should say: I do not know. For a train timetable, that is fine. If a train is not in the list, it does not run. In front of a judge, it is not fine at all.

```text
Mia touched the cake: None
that does not mean that it is false, only that nothing here proves it
```

## The most famous mistake

![a wet street without rain breaks no rule](images/the-most-famous-mistake.svg)

*a wet street without rain breaks no rule*

Here is a mistake that people make every day. The rule says: if it rains, the street is wet. You look out of the window, and the street is wet. So it rains? No! Somebody may have washed a car. The rule only works in one direction. From rain, it follows that the street is wet. From a wet street, it does not follow that it rains. The computer checks this in a simple way. It imagines every possible world in which the rule holds, and finds one with a wet street and no rain.

```text
if it rains, the street is wet; the street is wet
does it follow that it rains? False
and if it rains, does it follow that the street is wet? True
```

## As strong as its weakest fact

![one fact is missing, and the proof falls](images/as-strong-as-its-weakest-fact.svg)

*one fact is missing, and the proof falls*

What if the detective had forgotten to ask about the dog? We take away that one fact, and run the rules again. Now it is no longer certain that it was the family. It might have been the dog. And so there is no proof against Tom any more. The whole chain breaks because one link is missing. That is the strength and the weakness of logic. If the facts and rules are right, the answer is certain. But the real world is full of gaps, and of things that are only probable. For that, we will need other tools.

```text
without knowing where the dog was: Tom ate the cake: False
known at the end: 9 things with the dog, 6 without
```

## What to remember

![facts, rules, conclusions](images/what-to-remember.svg)

*facts, rules, conclusions*

To sum up. Facts are what you know, and rules say what follows from them. Forwards, you apply rules until nothing new comes out. Backwards, you begin with a question, and look for the facts that prove it. Every answer comes with a reason, and that is a great strength. But a rule works in one direction only. What cannot be proved is not false. And if one fact is missing, the whole proof may fall.

```text
window closed
  so: nobody came from outside
dog was in the garden and nobody came from outside
  so: somebody in the family did it
crumbs on the sofa
  so: the cake was eaten on the sofa
Tom has chocolate on his sleeve
  so: Tom touched the cake
Tom touched the cake and somebody in the family did it and the cake was eaten on the sofa
  so: Tom ate the cake
```

## Everything the demo prints

```text
What the detective sees
  Tom has chocolate on his sleeve
  crumbs on the sofa
  dog was in the garden
  window closed

From the facts to new facts
  window closed
    so: nobody came from outside
  dog was in the garden and nobody came from outside
    so: somebody in the family did it
  crumbs on the sofa
    so: the cake was eaten on the sofa
  Tom has chocolate on his sleeve
    so: Tom touched the cake
  Tom touched the cake and somebody in the family did it and the cake was eaten on the sofa
    so: Tom ate the cake

From the question back to the facts
  Tom has chocolate on his sleeve: a fact
  Tom touched the cake: because Tom has chocolate on his sleeve
  dog was in the garden: a fact
  window closed: a fact
  nobody came from outside: because window closed
  somebody in the family did it: because dog was in the garden and nobody came from outside
  crumbs on the sofa: a fact
  the cake was eaten on the sofa: because crumbs on the sofa
  Tom ate the cake: because Tom touched the cake and somebody in the family did it and the cake was eaten on the sofa

What cannot be proved
  Mia touched the cake: None
  that does not mean that it is false, only that nothing here proves it

A wrong conclusion
  if it rains, the street is wet; the street is wet
  does it follow that it rains? False
  and if it rains, does it follow that the street is wet? True

Take one fact away
  without knowing where the dog was: Tom ate the cake: False
  known at the end: 9 things with the dog, 6 without
```

[Back to the project](../README.md)
