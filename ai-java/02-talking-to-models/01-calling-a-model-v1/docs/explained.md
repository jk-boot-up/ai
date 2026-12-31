# Calling a Model from Java: the story

**A language model is only a program at an address. A small bookshop asks it a question with nothing but the HTTP client of Java.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A new helper for the bookshop

![it is only a program at an address](images/a-new-helper-for-the-bookshop.svg)

*it is only a program at an address*

You have a small bookshop, and its website is written in Java. In the evening, customers ask questions, and nobody is there. So you want a language model to help. That sounds like a big step into an unknown world. It isn't! A language model is a program that waits at an address. You send it text, and it sends text back. We ask: which book would you give to a child who loves the sea? And it answers at once: The Sea and the Sand, by David Wiesner. How nice! But we will come back to this book.

```text
Which book would you give to a child who loves the sea? Answer in one short sentence.
A book that would be perfect for a child who loves the sea is *"The Sea and the Sand"* by David Wiesner.
```

## What travels over the wire

![three things, and nothing more](images/what-travels-over-the-wire.svg)

*three things, and nothing more*

What did we actually send? Three things, packed as JSON. First, the name of the model. Then the messages, each with a role and a text. And some settings. We set the temperature to zero, which means: always take the most likely word. So the same question gets the same answer, and that is good for tests. Java has everything for this on board. The HTTP client sends it, and only the JSON needs a library. The model read thirty-five word pieces, and wrote twenty-eight. Remember these pieces. Paid models send their bills by them.

```text
model     the name of the small model on this computer
messages  user: Which book would you give ...
options   temperature 0, seed 1
read 35 pieces, wrote 28
```

## Rules first

![the right tone, and an invented fact](images/rules-first.svg)

*the right tone, and an invented fact*

Next question: do you have umbrellas? The model answers like a chatty stranger. No umbrella here, but many people carry one when it rains. It does not even know that it works in a shop! So before the question, we send the rules. You are the helper of a small bookshop. Answer in one short sentence. This is the system message. And now it says: yes, we have umbrellas in the storage room. Short, friendly, and in the right role. There is only one problem. You have no umbrellas. And no storage room, either.

```text
without: I don't have an umbrella, but I can tell you that many people carry umbrellas for rain protection. If you're in a place where it might rain, you might want to bring one! 🌧️
with:    Yes, we have umbrellas in the storage room.
```

## It would rather invent than stay silent

![friendly is not the same as right](images/it-would-rather-invent-than-stay-silent.svg)

*friendly is not the same as right*

Let us stop here, because this is the most important point. The model does not know your shop. Nobody told it anything about umbrellas. But its only job is to go on with the text in a likely way, and yes, we have some, is a likely answer. The book from the beginning is the same story. David Wiesner is real, and he did make a picture book about the sea. Only, it has another title. A model like this is a gifted talker, and not a lexicon. If it is to be right, you have to give it the facts. How to do that comes later in this course.

```text
without: I don't have an umbrella, but I can tell you that many people carry umbrellas for rain protection. If you're in a place where it might rain, you might want to bring one! 🌧️
with:    Yes, we have umbrellas in the storage room.
```

## It remembers nothing

![the memory lives in your program](images/it-remembers-nothing.svg)

*the memory lives in your program*

Olga writes: my name is Olga, and I love books about the sea. The model is delighted. Then she asks: what is my name? And it says: your name is unknown to us. How rude! But it is not rude. It has no memory at all. Each call is the first one in its life. So how do chat assistants manage it? With a simple trick. Your program keeps the conversation, and sends everything along each time. Then the answer is: your name is Olga. The price for that: more has to be read, seventy-four pieces instead of fifty-one.

```text
told it the name: I love books about the sea too!
asked anew:       Your name is unknown to us.
all sent along:   Your name is Olga.
read 51 pieces at first, and 74 with everything sent along
```

## When it goes wrong

![errors like those of any other service](images/when-it-goes-wrong.svg)

*errors like those of any other service*

And if something goes wrong? We ask for a model that does not exist. The answer comes back with the number four hundred and four, just as with any web page. Our class turns it into an ordinary Java exception, with a readable text. Also very important is the timeout. A model may need some seconds for an answer. But if it hangs, your website must not hang with it. Here, we wait for two minutes at most. You see: these are all things that you know from every other service. Nothing about this is magic.

```text
the model says 404: model 'no-such-model' not found
```

## What to remember

![one small class, and no magic](images/what-to-remember.svg)

*one small class, and no magic*

To sum up. A language model is a service at an address. You send its name, the messages and a few settings, and get text and a number of word pieces back. The rules come first. The model remembers nothing, so your program sends the conversation along. Set a timeout, and expect errors. And above all: it would rather invent something than stay silent. All this took one small class. In real projects, a library does this work for you. Now you know what it does.

```text
model     the name of the small model on this computer
messages  user: Which book would you give ...
options   temperature 0, seed 1
read 35 pieces, wrote 28
```

## Everything the demo prints

```text
A question and an answer
  Which book would you give to a child who loves the sea? Answer in one short sentence.
  A book that would be perfect for a child who loves the sea is *"The Sea and the Sand"* by David Wiesner.

What was sent
  model     the name of the small model on this computer
  messages  user: Which book would you give ...
  options   temperature 0, seed 1
  read 35 pieces, wrote 28

Rules first
  without: I don't have an umbrella, but I can tell you that many people carry umbrellas for rain protection. If you're in a place where it might rain, you might want to bring one! 🌧️
  with:    Yes, we have umbrellas in the storage room.

It remembers nothing
  told it the name: I love books about the sea too!
  asked anew:       Your name is unknown to us.
  all sent along:   Your name is Olga.
  read 51 pieces at first, and 74 with everything sent along

When it goes wrong
  the model says 404: model 'no-such-model' not found
```

[Back to the project](../README.md)
