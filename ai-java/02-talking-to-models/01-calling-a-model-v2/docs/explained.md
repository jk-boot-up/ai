# Calling a Model with LangChain4j: the story

**You write a Java interface with one method. The library writes the rest: messages, memory, errors, and the change to another model.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The same question, one line

![the library does the work in between](images/the-same-question-one-line.svg)

*the library does the work in between*

Your bookshop already talks to a language model. You wrote a class for it, with addresses, JSON and error numbers. It works. But new wishes are coming in. It should remember customers, not only one of them, but hundreds. Next year you may want another model. And somebody has to test all of that! Before your class grows and grows, let us look at a library that brings it along. It is called LangChain for Java. The question about the sea is now one single line. And the answer is the same as before, because the same model is behind it.

```text
the sea: A book that would be perfect for a child who loves the sea is *"The Sea and the Sand"* by David Wiesner.
```

## An interface without a class

![the shop only knows the interface](images/an-interface-without-a-class.svg)

*the shop only knows the interface*

Now comes the best part. You write a Java interface. It is called Clerk, and has one method: answer. It takes a question, and returns a text. Above it, as an annotation, stand the rules: you are the helper of a small bookshop. And who writes the class for it? Nobody! The library makes it while the program is running. It adds the rules, sends everything, waits, and gives you the text. The rest of your shop only sees an ordinary Java interface. It does not even know that there is a model behind it.

```text
umbrellas: Yes, we have umbrellas in the storage room.
```

## Olga and Ben

![a memory for each customer](images/olga-and-ben.svg)

*a memory for each customer*

Do you remember? The model forgets everything after each call. By hand, we had to send the conversation along ourselves. Now the library does it. But whose conversation? Olga and Ben are writing at the same time. So the method gets one more thing: a mark for the customer. Olga asks for her name, and hears Olga. Ben asks, and hears Ben. Each has a memory of their own. If you forget this mark, something bad happens. Then Ben reads what Olga has written. With names, that is embarrassing. With invoices, it is a scandal.

```text
Olga: I love books about the sea too!
Ben:  Great! I love books about space too. What's your favorite book?
Olga asks for her name: Your name is Olga.
Ben asks for his name:  Your name is Ben.
```

## How much is too much?

![a memory with a limit](images/how-much-is-too-much.svg)

*a memory with a limit*

How long should such a memory be? Everything in it is sent along and read again, with every single question. We allow ten messages. If an eleventh one arrives, the oldest one has to go. Only the rules always stay. Then a conversation never becomes slower than a certain limit. And if you want to know what a question has cost, you can ask for the details. Thirty-five pieces read, twenty-eight written, and it ended by itself. That is exactly what we counted by hand. The library does not hide it, it only keeps it out of your way.

```text
read 35 pieces, wrote 28, ended with STOP
```

## Testing without a model

![one line replaces the model](images/testing-without-a-model.svg)

*one line replaces the model*

And how do you test a page with an AI in it? A real model is slow, and tomorrow it may say something else. Here, the interface shows its strength once more. For the test, you write a stand-in. In Java, that is a single line: it always answers, of course, and the name. The page does not notice the difference. The test takes no time, costs nothing, and always gives the same result. So you test your own code without the model. Whether the model answers well is another question, and it gets tests of its own.

```text
the page shows: Our helper says: Of course, olga!
no model was asked, and it took no time
```

## Only one place knows the model

![each problem has a name of its own](images/only-one-place-knows-the-model.svg)

*each problem has a name of its own*

Which model is it, where does it live, how long do we wait? All this is in one small method, and nowhere else. If you change to another model, you change this method. And if something goes wrong, you get a clear answer. Here, we asked for a model that does not exist. By hand, that was a number and a text. Now it is an exception of its own, called model not found. Others say that you have asked too often, or that the time is up. So your program can react in the right way to each of them.

```text
ModelNotFoundException: the program can react to it
```

## What to remember

![comfortable, but not more honest](images/what-to-remember.svg)

*comfortable, but not more honest*

To sum up. You describe what you want as a Java interface, and the library writes the class. The rules stand above the method. A mark says whose conversation it is, and each one has its own memory, with a limit. Only one small method knows which model is used. And for your tests, a single line replaces it. What has not changed is the model itself. It still claims that there are umbrellas in the storage room. A library makes it more comfortable. It does not make it more honest.

```text
umbrellas: Yes, we have umbrellas in the storage room.
```

## Everything the demo prints

```text
One line
  the sea: A book that would be perfect for a child who loves the sea is *"The Sea and the Sand"* by David Wiesner.

The details, if you want them
  read 35 pieces, wrote 28, ended with STOP

The model behind a Java interface
  umbrellas: Yes, we have umbrellas in the storage room.

It remembers, customer by customer
  Olga: I love books about the sea too!
  Ben:  Great! I love books about space too. What's your favorite book?
  Olga asks for her name: Your name is Olga.
  Ben asks for his name:  Your name is Ben.

Testing without a model
  the page shows: Our helper says: Of course, olga!
  no model was asked, and it took no time

When it goes wrong
  ModelNotFoundException: the program can react to it
```

[Back to the project](../README.md)
