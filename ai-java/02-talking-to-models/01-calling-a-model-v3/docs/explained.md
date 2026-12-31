# Calling a Model with Spring AI: the story

**The same bookshop for a team that works with Spring: a question reads like a sentence, and the memory is plugged in.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## For teams with Spring

![another library, the same model](images/for-teams-with-spring.svg)

*another library, the same model*

Perhaps your bookshop is part of a larger company, and everything there is built with Spring. Then you do not want a stranger in the house. You want something that behaves like the rest. This is what Spring A I is for. We take the same model, and ask the same question about the sea. And we get the same answer, word for word. That is no surprise, because the same thing travels over the wire. A library never changes what the model knows. It only changes how the code around it feels.

```text
the sea: A book that would be perfect for a child who loves the sea is *"The Sea and the Sand"* by David Wiesner.
```

## A question like a sentence

![request, question, go, text](images/a-question-like-a-sentence.svg)

*request, question, go, text*

In Spring, much is written so that it reads like a sentence. Prompt, user, call, content. In plain words: I have a request, the user says this, go and ask, and give me the text. Each step is a small method, and your editor suggests the next one. What always holds, you set only once, when you build the client. For us, these are the rules of the bookshop. Every question gets them, and nobody can forget them. We ask for umbrellas. The rules are followed, and the storage room is, sadly, still invented.

```text
umbrellas: Yes, we have umbrellas in the storage room.
```

## The memory is plugged in

![a helper at the door, before and after](images/the-memory-is-plugged-in.svg)

*a helper at the door, before and after*

Now for the memory. In Spring, it is a helper that is plugged in. It is called an advisor, and it stands at the door. Before each call, it fetches what was said so far, and puts it in front of the question. After the call, it writes down the answer. Each conversation is a session with its own name. So Olga stays Olga, and Ben stays Ben. The rest of the code knows nothing about it. This is a good idea for other things, too. An advisor can count, keep a log, or stop dangerous questions.

```text
Olga: I love books about the sea too!
Ben:  Great! I love books about space too. What's your favorite book?
Olga asks for her name: Your name is Olga.
Ben asks for his name:  Your name is Ben.
```

## What if somebody forgets?

![a loud error is better than a silent guess](images/what-if-somebody-forgets.svg)

*a loud error is better than a silent guess*

What happens if a programmer forgets to say whose conversation it is? One could simply use a common one for everybody. That would be convenient, and terrible. Suddenly, strangers would read each other's words. So Spring A I does something wise. It refuses the call, with an error. We have a test for exactly that. Please remember this for your own programs. When something private is at stake, a loud error is better than a silent guess. You find the error on the first day. The silent guess is found by a customer.

```text
Olga: I love books about the sea too!
Ben:  Great! I love books about space too. What's your favorite book?
Olga asks for her name: Your name is Olga.
Ben asks for his name:  Your name is Ben.
```

## Once as a pirate

![fixed rules, and one exception](images/once-as-a-pirate.svg)

*fixed rules, and one exception*

What you have set as a default can be changed for a single question. We say: this time, you are a pirate who sells books. And it answers: yes, I have umbrellas, but they are not very popular among my customers. Well, a pirate with excellent manners! A small model does not always play its role with much passion. With a larger one, it would sound wilder. But the way is right. Fixed rules for everybody, and an exception where you need one, without a second client.

```text
a pirate: Yes, I have umbrellas, but they are not very popular among my customers.
```

## Which one should I take?

![take what fits your team](images/which-one-should-i-take.svg)

*take what fits your team*

So which library is better? Let us be honest: both can do almost the same. LangChain for Java works everywhere, and needs little around it. Spring A I feels at home where Spring already is, with its settings, its monitoring and its tests. Look at what your team knows, and take that. By the way, both are young, and change quickly. While we built this project, the old memory of Spring A I was already marked for removal. So read the current documentation, and do not trust an example only because it is easy to find.

```text
read 43 pieces, wrote 12, ended with stop
```

## What to remember

![three ways, one model](images/what-to-remember.svg)

*three ways, one model*

To sum up. Spring A I gives you a client, and a question to it reads like a sentence. Rules that always hold are set once. Helpers are plugged in and work before and after each call, and the memory is one of them. Each conversation has its own session, and without one, the call is refused. By hand, with LangChain, or with Spring: three ways, and every time the same model with the same answers. From here on, we mostly use LangChain, and take Spring where it is really at home: in a service.

```text
umbrellas: Yes, we have umbrellas in the storage room.
```

## Everything the demo prints

```text
One line
  the sea: A book that would be perfect for a child who loves the sea is *"The Sea and the Sand"* by David Wiesner.

A sentence of small steps
  umbrellas: Yes, we have umbrellas in the storage room.

The details, if you want them
  read 43 pieces, wrote 12, ended with stop

It remembers, customer by customer
  Olga: I love books about the sea too!
  Ben:  Great! I love books about space too. What's your favorite book?
  Olga asks for her name: Your name is Olga.
  Ben asks for his name:  Your name is Ben.

Other rules for one question
  a pirate: Yes, I have umbrellas, but they are not very popular among my customers.
```

[Back to the project](../README.md)
