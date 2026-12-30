# Serving a Model: the story

**Your model works, but only on your own computer. Now it gets an address, a doorman, and a deputy, so that anybody can ask it at any time.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A model behind an address

![send a letter, and get an answer](images/a-model-behind-an-address.svg)

*send a letter, and get an answer*

You have trained a model that knows what a flat should cost. It works perfectly, but only for you. Your friend would like to use it on the phone, and a web page as well. So the model moves behind a counter. It gets an address, and whoever wants to know something sends a small letter there: sixty square metres, second floor, quiet street. The answer comes back at once: six hundred and seventy euros, and the name of the model that worked it out. The phone does not need to know anything about models. It only needs to know the address, and what the letter has to look like.

```text
is anybody there: {'ready': True, 'model': 'simple'}
the question: {"size": 60, "floor": 2, "street": "quiet"}
the answer: {"euros": 670.0, "model": "simple"}
```

## A doorman checks the letters

![back to the sender, with a kind note](images/a-doorman-checks-the-letters.svg)

*back to the sender, with a kind note*

But people write all sorts of letters. One says that the flat is large, in place of a number. One forgets the street. And one says sixty thousand square metres. That was probably a slip of the finger. Our model would calculate with that, too, without batting an eyelid, and say that the rent is half a million. So there is a doorman. We have written down what a letter has to look like, and a library checks each one. If something is wrong, the visitor gets it back, with a note that says which field, and why. The model never even gets to see it.

```text
{"size": "large", "floor": 2, "street": "quiet"}
  refused with 422: size: Input should be a valid number, unable to parse string as a number
{"size": 60, "floor": 2}
  refused with 422: street: Field required
{"size": 60000, "floor": 2, "street": "quiet"}
  refused with 422: size: Input should be less than 300
```

## Fifty at once

![light the oven before the first customer comes](images/fifty-at-once.svg)

*light the oven before the first customer comes*

What happens if fifty people come at the same moment? We try it. All fifty get their answer. And now look at the number next to it: the model was loaded one single time, in the morning, when the shop opened. That is the most common mistake of beginners. They load the model anew for each question. With our little one, nobody would notice. With a big one, every visitor would wait for minutes. It is like in a bakery. You do not light the oven when somebody wants a roll. You light it before the first customer comes, and then it stays hot.

```text
answered: 50 of 50
answers so far: 51, and the model was loaded 1 time
```

## A new model takes over

![in one go, and the shop stays open](images/a-new-model-takes-over.svg)

*in one go, and the shop stays open*

After a while, you have a better model. It also takes the floor and the street into account. How does it get behind the counter? You could close the shop, exchange it, and open up again. But then people are standing outside a locked door. So we put the new file next to it. The old model quietly goes on answering. Only when we give the sign, the new one is loaded, and then they change places in one go. The same flat is now seven hundred and twelve euros, because it is in a quiet street. Nobody had to wait, and nobody got half an answer.

```text
the file is there, and still the old one answers: simple
after the exchange: {"euros": 712.0, "model": "with floor and street"}
```

## A broken model stays outside

![no entrance without an exam](images/a-broken-model-stays-outside.svg)

*no entrance without an exam*

And if the new model is broken? That happens faster than you think: a wrong file, or a mistake in the training. We try it with one that says that people get money for living in a flat. Before it is allowed behind the counter, it has to work out one flat as a test. The result is negative, and that cannot be. So it is turned away, and the old one stays where it is. The visitors notice nothing at all. So always build an entrance exam for new models, and always keep the old one until the new one has passed.

```text
refused with 409: the old model stays: this model says that people get money for living there
still answering: with floor and street
```

## What to remember

![a counter, a doorman, and a deputy](images/what-to-remember.svg)

*a counter, a doorman, and a deputy*

To sum up. A model becomes useful for others when it has an address. Load it once, before the first visitor comes. Check every question before you calculate, and say clearly what was wrong. Put the name of the model into each answer. Exchange it in one go, and only after a small exam. All of that is not specific to rents, it is exactly the same with a big language model. Only one thing is different there. An answer about the rent is ready in no time. A long text takes many seconds. What do we do if a hundred people want one at the same time?

```text
is anybody there: {'ready': True, 'model': 'simple'}
the question: {"size": 60, "floor": 2, "street": "quiet"}
the answer: {"euros": 670.0, "model": "simple"}
```

## Everything the demo prints

```text
A model behind an address
  is anybody there: {'ready': True, 'model': 'simple'}
  the question: {"size": 60, "floor": 2, "street": "quiet"}
  the answer: {"euros": 670.0, "model": "simple"}

Check what comes in
  {"size": "large", "floor": 2, "street": "quiet"}
    refused with 422: size: Input should be a valid number, unable to parse string as a number
  {"size": 60, "floor": 2}
    refused with 422: street: Field required
  {"size": 60000, "floor": 2, "street": "quiet"}
    refused with 422: size: Input should be less than 300

Fifty at once
  answered: 50 of 50
  answers so far: 51, and the model was loaded 1 time

A new model, and nobody notices
  the file is there, and still the old one answers: simple
  after the exchange: {"euros": 712.0, "model": "with floor and street"}

A broken model stays outside
  refused with 409: the old model stays: this model says that people get money for living there
  still answering: with floor and street
```

[Back to the project](../README.md)
