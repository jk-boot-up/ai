# Agent Memory: the story

**Mara tells the waiter that she is allergic to nuts. Tomorrow, he should still know it. But what may he write down, what must never get lost, and how does she get out of his notebook again?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The waiter who forgets everything

![a model remembers nothing by itself](images/the-waiter-who-forgets-everything.svg)

*a model remembers nothing by itself*

Mara likes to go to a small café, and she is allergic to nuts. Which cake can I eat, she asks. The waiter is a language model, and recommends the apple cake. That is right, but only by luck! He knows nothing about nuts. On an earlier attempt, he cheerfully offered her the nut cake. And even if she tells him today, he will have forgotten it tomorrow. A model remembers nothing between two calls. What it seems to remember is only the conversation that we send along. When the program ends, that is gone as well. So our waiter needs what good waiters have. A notebook.

```text
table 4: Which cake can I eat?
  waiter: I recommend trying the apple cake.
```

## What is worth a note?

![only what matters, and only what was said](images/what-is-worth-a-note.svg)

*only what matters, and only what was said*

Should he write down every word? Then the notebook would soon be full of chatter about the weather. So we tell him what matters in a café. The name, allergies, and the favourite drink. After each message, the model picks out such facts. Hello, I am Mara. Note: name, Mara. I am allergic to nuts. Note: allergy, nuts. I love tea. Note: favourite drink, tea. Is it going to rain today? There is nothing to write down. And Java checks each note: is this word really in the message? If not, it was invented, and is thrown away.

```text
table 4: Hello, I am Mara.
  the notes: {name=Mara}
table 4: I am allergic to nuts.
  the notes: {allergy=nuts, name=Mara}
table 4: I love tea, by the way.
  the notes: {allergy=nuts, favourite drink=tea, name=Mara}
table 4: Is it going to rain today?
  nothing to write down
```

## Good morning, Mara

![read the notes before each answer](images/good-morning-mara.svg)

*read the notes before each answer*

The program is stopped, and started again the next morning. Only the file is left. Mara sits down and asks: which cake can I eat? The lemon cake, says the waiter. Do you still know my name? Yes, you are Mara. How does he do it? Before each answer, Java opens the notebook, and puts her notes into the instructions. So the model reads them as if for the first time, each time. At table seven, another guest asks the same: do you know my name? And he does not. That is important. Each guest has a page of their own, and nobody reads the page of somebody else.

```text
table 4: Which cake can I eat?
  waiter: You can eat the lemon cake.
table 4: Do you still know my name?
  waiter: Yes, I do. You are Mara.
table 7: Do you still know my name?
  waiter: I don't know your name, but I'll do my best to help you.
```

## New, or in addition?

![not every fact may be overwritten](images/new-or-in-addition.svg)

*not every fact may be overwritten*

A week later, Mara says: I drink coffee now, tea is boring. What should happen to the old note? For a drink, it is easy. The new one replaces the old one. Otherwise, the notebook would say both at some point, and the waiter would be confused. But with an allergy, the same rule would be terrible. On one attempt, our model misunderstood the coffee, and noted it as an allergy. And the nuts were overwritten! Imagine the next cake. So for allergies, there is another rule. They are only ever added, and nothing disappears by itself. Ask for each kind of fact: what is the worst that can happen?

```text
table 4: I drink coffee now, tea is boring.
  the notes: {allergy=nuts, favourite drink=coffee, name=Mara}
table 4: And I am allergic to apples, too.
  the notes: {allergy=nuts, apples, favourite drink=coffee, name=Mara}
table 4: Which cake can I eat?
  waiter: I recommend the lemon cake, as it is free from your allergy ingredients.
```

## The cake that is not on the card

![make it impossible, do not ask for it nicely](images/the-cake-that-is-not-on-the-card.svg)

*make it impossible, do not ask for it nicely*

Mara is also allergic to apples. It was in the notes, and the model had read it. And it said all the same: the apple cake is safe for you. That was in one of our trials, and it gave us a fright. A note is no guarantee, for a model can overlook it. So we have changed the plan. Java knows what is in each cake. Before the model is asked, Java takes everything with nuts and apples off the card. What is left is the lemon cake. And so the model recommends the lemon cake. It cannot do anything wrong, because it does not even know about the others. If something must never happen, do not ask for it nicely. Make it impossible.

```text
table 4: I drink coffee now, tea is boring.
  the notes: {allergy=nuts, favourite drink=coffee, name=Mara}
table 4: And I am allergic to apples, too.
  the notes: {allergy=nuts, apples, favourite drink=coffee, name=Mara}
table 4: Which cake can I eat?
  waiter: I recommend the lemon cake, as it is free from your allergy ingredients.
```

## Tear out my page

![plan the deleting before the collecting](images/tear-out-my-page.svg)

*plan the deleting before the collecting*

One day, Mara says: please delete everything about me. May she ask for that? Of course. In many countries, it is even the law. For us, it is one line, because all of her notes are in one place, under her name. Her page is torn out, and the file no longer contains her name. It gets difficult if you have scattered such notes everywhere. In log files, in copies, and in old conversations. So think about deleting before you start to collect. An allergy is a matter of health, and that is especially sensitive. Write down only what you really need, and let people see what you know about them.

```text
in the file: {}
```

## What to remember

![a good waiter has a good notebook](images/what-to-remember.svg)

*a good waiter has a good notebook*

To sum up. A model forgets everything, and your program has to keep the notebook. Decide which kinds of facts you need, and check that they were really said. Read the notes before each answer, and only those of this guest. New facts replace old ones, but not if a loss would be dangerous. Whatever must be certain is done by Java, and not by the model. And whoever wants to be forgotten is forgotten. Then Mara comes back, gets her lemon cake and her coffee, and feels at home.

```text
table 4: Which cake can I eat?
  waiter: You can eat the lemon cake.
table 4: Do you still know my name?
  waiter: Yes, I do. You are Mara.
table 7: Do you still know my name?
  waiter: I don't know your name, but I'll do my best to help you.
```

## Everything the demo prints

```text
Without notes
  table 4: Which cake can I eat?
    waiter: I recommend trying the apple cake.

Listening
  table 4: Hello, I am Mara.
    the notes: {name=Mara}
  table 4: I am allergic to nuts.
    the notes: {allergy=nuts, name=Mara}
  table 4: I love tea, by the way.
    the notes: {allergy=nuts, favourite drink=tea, name=Mara}
  table 4: Is it going to rain today?
    nothing to write down

The next morning
  table 4: Which cake can I eat?
    waiter: You can eat the lemon cake.
  table 4: Do you still know my name?
    waiter: Yes, I do. You are Mara.
  table 7: Do you still know my name?
    waiter: I don't know your name, but I'll do my best to help you.

People change
  table 4: I drink coffee now, tea is boring.
    the notes: {allergy=nuts, favourite drink=coffee, name=Mara}
  table 4: And I am allergic to apples, too.
    the notes: {allergy=nuts, apples, favourite drink=coffee, name=Mara}
  table 4: Which cake can I eat?
    waiter: I recommend the lemon cake, as it is free from your allergy ingredients.

Please forget me
  in the file: {}
```

[Back to the project](../README.md)
