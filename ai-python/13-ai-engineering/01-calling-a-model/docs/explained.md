# Calling a Model: the story

**Your program asks a language model something, and gets an answer. Whether the model lives on your own computer or far away makes hardly any difference.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A question and an answer

![a letter goes out, and one comes back](images/a-question-and-an-answer.svg)

*a letter goes out, and one comes back*

Until now, you have built models. Now you begin to build with them. And for that, your program first has to be able to ask one. It is like writing a letter. You write your question on it, put it into an envelope, and send it to an address. After a second, an answer comes back. We ask a real model on a laptop why the sky is blue. It says that the light of the sun is scattered in the air, and blue light the most. The letter also comes with a small receipt: twenty-eight pieces of words were read, and twenty-nine were written. With a paid service, this is what you pay for.

```text
Why is the sky blue? Answer in one short sentence.
The sky appears blue because of the way sunlight interacts with the atmosphere, scattering shorter wavelengths of light (blue and violet) across the sky.
28 pieces read, 29 pieces written
```

## Only three things to exchange

![the same letter, but a different envelope](images/only-three-things-to-exchange.svg)

*the same letter, but a different envelope*

There are models on your own computer, and there are paid services far away. Do you need a different program for each of them? No, because most of them have agreed on the same kind of letter. Only three things are different: the address, the name of the model, and a key. At home, you need no key. A paid service wants one, so that it knows who has to pay. The key is as secret as the key to your front door. So never write it into the program, but keep it separately. If you find a better model tomorrow, you exchange these three things, and everything else stays.

```text
address  http://127.0.0.1:11434
name     qwen3:1.7b
key      none is needed at home
```

## It remembers nothing

![the program remembers, and not the model](images/it-remembers-nothing.svg)

*the program remembers, and not the model*

Now a surprise. We tell the model: my name is Ben. It says, hello, Ben. A moment later, we ask: what is my name? And it answers that it has no access to personal information. It has forgotten everything! After each answer, a model is like a person who has just woken up. Then how can you have a conversation with it? The program remembers for it. Each time, it sends along everything that has been said so far. Now it knows Ben, and his cat Minka as well. But the letter gets longer and longer: first thirty-eight pieces, then sixty-five, then a hundred and one.

```text
told it the name: Hello, Ben! How are you?
asked anew:       I don't have access to your personal information.
everything sent along: You are Ben, and your cat is Minka.
pieces read each time: 38, 65, 101
```

## The rules come first

![the same question, but a pirate answers](images/the-rules-come-first.svg)

*the same question, but a pirate answers*

You can put something in front of the conversation, namely the rules. The person who uses your program does not see them, but the model does. We ask the same question twice: what is the weather like at sea? The first time, the rule says, answer in one short sentence. It talks about currents, wind and temperature. The second time, we add, you are a pirate. And suddenly, it wants to keep an eye on the mast! It is the same model and the same question. With the rules, you decide who is speaking, how long, and about what. But they are only a request. A clever visitor can sometimes talk the model out of them.

```text
The weather at sea is generally influenced by ocean currents, wind, and temperature, but it can vary widely depending on the location and time of year.
The weather at sea be a lass of trouble, but I'll tell ye, it's a lass of wind and rain, but I'll keep me eye on the mast and keep me eye on the wind.
```

## How adventurous may it be?

![zero for invoices, and more for ideas](images/how-adventurous-may-it-be.svg)

*zero for invoices, and more for ideas*

There is one more knob. For every word, the model has several ideas. If the knob is at zero, it always takes the most likely one. We ask four times for the name of a bakery, and get exactly the same name four times. If we turn it up, there are four different names. For invoices, you want zero, because nobody needs surprises there. For ideas, you turn it up. And there is a second limit, the length. After fifteen pieces, our story about the lighthouse breaks off in the middle of a sentence. The answer says so honestly. It ended because of the length. So always check that.

```text
  0: BriocheBake, BriocheBake, BriocheBake, BriocheBake
1.5: Glennie Bakes, BelleCrafter, BellaBake, Scone Hollow
stopped after 15 pieces: In the quiet coastal town of Seabrook, where the sea whispered ... (length)
```

## What to remember

![a letter there, and a letter back](images/what-to-remember.svg)

*a letter there, and a letter back*

To sum up. Asking a model means sending a letter, and getting one back. Address, name and key can be exchanged, and everything else stays the same. The key never belongs in the program. The model remembers nothing, so send the conversation along, and keep in mind that it gets longer. Put the rules in front. Turn the knob to zero if you want the same answer every time. And check whether the answer is complete. That is the whole technique. But what you write in the letter makes a big difference. How to ask well is what comes next.

```text
told it the name: Hello, Ben! How are you?
asked anew:       I don't have access to your personal information.
everything sent along: You are Ben, and your cat is Minka.
pieces read each time: 38, 65, 101
```

## Everything the demo prints

```text
A question and an answer
  Why is the sky blue? Answer in one short sentence.
  The sky appears blue because of the way sunlight interacts with the atmosphere, scattering shorter wavelengths of light (blue and violet) across the sky.
  28 pieces read, 29 pieces written

Three things to exchange
  address  http://127.0.0.1:11434
  name     qwen3:1.7b
  key      none is needed at home

It remembers nothing
  told it the name: Hello, Ben! How are you?
  asked anew:       I don't have access to your personal information.
  everything sent along: You are Ben, and your cat is Minka.
  pieces read each time: 38, 65, 101

The rules come first
  The weather at sea is generally influenced by ocean currents, wind, and temperature, but it can vary widely depending on the location and time of year.
  The weather at sea be a lass of trouble, but I'll tell ye, it's a lass of wind and rain, but I'll keep me eye on the mast and keep me eye on the wind.

How adventurous may it be
    0: BriocheBake, BriocheBake, BriocheBake, BriocheBake
  1.5: Glennie Bakes, BelleCrafter, BellaBake, Scone Hollow
  stopped after 15 pieces: In the quiet coastal town of Seabrook, where the sea whispered ... (length)
```

[Back to the project](../README.md)
