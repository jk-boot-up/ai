# A Voice Assistant at Home: the story

**Your hands are full of dough, and the tea has to be ready in ten minutes. You say it aloud, and it is done. And nobody outside hears a word.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## One sentence, all the way

![five parts, one after the other](images/one-sentence-all-the-way.svg)

*five parts, one after the other*

You are kneading dough, and say: Nora, timer, ten minutes. What happens now? Your voice is only air that trembles. The computer turns it into fifteen thousand numbers. The ear makes a picture of them, and reads off the letters. A dictionary puts little mistakes right. Then a rule recognises what you want: a timer, and ten. The kitchen starts it, and says what it has done. Timer for ten minutes. All of that takes less time than it takes me to tell you about it. Every single part, you have already built yourself in this course. Now they are standing in one line.

```text
the ear gets 14,930 numbers, that is 1.9 seconds of sound
it understands: nora timer ten minutes
the rule says: timer, ten
the kitchen: timer for 10 minutes
```

## An evening in the kitchen

![a handful of sentences, and a handful of rules](images/an-evening-in-the-kitchen.svg)

*a handful of sentences, and a handful of rules*

The evening goes on, and each sentence comes from a different voice. Nora, note milk, please. Milk is on the list. Nora, note some rolls. Rolls is on the list, she says, and her grammar could be better. Nora, list all notes. Milk, rolls. Nora, lamp on. Nora, is it late? It is nine forty. For all of this, she did not have to think at all. There are only a handful of things that people keep on saying in a kitchen, and for those, simple rules are enough. They are quick, they always do the same thing, and they never have a strange idea.

```text
you:  nora note milk please
nora: milk is on the list
you:  nora note some rolls
nora: rolls is on the list
you:  nora list all notes
nora: on the list: milk, rolls
you:  nora lamp on
nora: the lamp is on
you:  nora is it late
nora: it is 9 40
```

## When she has to think

![quick rules first, and thinking only if needed](images/when-she-has-to-think.svg)

*quick rules first, and thinking only if needed*

But then somebody says: Nora, make some tea for nine minutes. There is no rule for that. Now the language model is woken up. It gets the sentence and the list of tools, and chooses: a timer, nine minutes. Well done! Name a tree. Oak. Name a star. Sun. And then something lovely happens. Somebody complains: all milk is off. Nobody has asked her to do anything. The model writes milk on the shopping list. That is almost clever, isn't it? But it could also have been wrong. For a shopping list, that does not matter. With the oven, she had better ask first.

```text
you:  nora name a tree
nora: oak
you:  nora make some tea for nine minutes
nora: timer for 9 minutes
you:  nora all milk is off
nora: milk is on the list
you:  nora name a star
nora: sun
the language model was needed 4 times, and not at all in the evening before
```

## Only when she is called

![everything else is none of her business](images/only-when-she-is-called.svg)

*everything else is none of her business*

People talk about all kinds of things in a kitchen. Lamp off, says somebody, and means the lamp in the hall. Nora says nothing. Note salt, please, somebody calls to somebody else. Nothing, again. Only when a sentence begins with her name does she do something. Nora, lamp off. The lamp is off. Everything else, she forgets at once. It is not written down, and it is not sent anywhere. That may sound like a small thing. But would you want to have somebody in your kitchen who listens to everything, and tells it to a company on the other side of the world?

```text
lamp off: she says nothing
note salt please: she says nothing
nora lamp off: the lamp is off
on the list: milk, rolls; that is the same as before
```

## Thirty strangers

![practise where you will have to perform](images/thirty-strangers.svg)

*practise where you will have to perform*

Does she only understand us, or everybody? Thirty strangers come into the kitchen, with high and low voices, quick and slow ones. In a quiet room, she does the right thing for twenty-nine of them. Then we turn on the tap. Still twenty-nine. And with a great deal of noise, it is twenty-seven. It was not like that from the beginning. The first ear had only practised in a quiet room. As soon as something sizzled, it understood practically nothing. So we let it practise next to a running tap as well. Practise where you will have to perform: every musician knows that.

```text
noise 0.05: every word right 29 of 30, the right thing done 29 of 30
noise 0.15: every word right 29 of 30, the right thing done 29 of 30
noise 0.3: every word right 27 of 30, the right thing done 27 of 30
```

## Her own voice

![nobody needs a hall for tea and light](images/her-own-voice.svg)

*nobody needs a hall for tea and light*

In the end, she speaks herself. It is nine forty. For each letter, she puts together the right tones, just as we did in the chapter about sound. It is a tinny voice, and she does not know every letter. But you can understand her. Look at the whole line once more. The sound came in, was understood, something was done, and a sound went out again. Pull the plug to the internet, and it still works. Large assistants send your voice to a hall full of computers. They can do more. But for tea, milk and light, nobody needs a hall.

```text
she says: it is 9 40
a sound file with 24,706 bytes, and nothing was sent anywhere
```

## What to remember

![small parts in one line, and all of it at home](images/what-to-remember.svg)

*small parts in one line, and all of it at home*

To sum up. A voice assistant is a line of small parts: an ear, a dictionary, rules, a language model for the rest, tools, and a voice. Try the quick way first, and think only if you have to. Let the tools say what has really happened. Listen only when you are called, and forget the rest. Practise with noise. And if all of it stays at home, it is nobody else's business. We have built something useful now, several times over. So let us have some fun for the last one. We are going to build a game that plays, tells stories and paints.

```text
the ear gets 14,930 numbers, that is 1.9 seconds of sound
it understands: nora timer ten minutes
the rule says: timer, ten
the kitchen: timer for 10 minutes
```

## Everything the demo prints

```text
One sentence, all the way
  the ear gets 14,930 numbers, that is 1.9 seconds of sound
  it understands: nora timer ten minutes
  the rule says: timer, ten
  the kitchen: timer for 10 minutes

An evening in the kitchen
  you:  nora note milk please
  nora: milk is on the list
  you:  nora note some rolls
  nora: rolls is on the list
  you:  nora list all notes
  nora: on the list: milk, rolls
  you:  nora lamp on
  nora: the lamp is on
  you:  nora is it late
  nora: it is 9 40

When she has to think
  you:  nora name a tree
  nora: oak
  you:  nora make some tea for nine minutes
  nora: timer for 9 minutes
  you:  nora all milk is off
  nora: milk is on the list
  you:  nora name a star
  nora: sun
  the language model was needed 4 times, and not at all in the evening before

Only when she is called
  lamp off: she says nothing
  note salt please: she says nothing
  nora lamp off: the lamp is off
  on the list: milk, rolls; that is the same as before

Thirty strangers
  noise 0.05: every word right 29 of 30, the right thing done 29 of 30
  noise 0.15: every word right 29 of 30, the right thing done 29 of 30
  noise 0.3: every word right 27 of 30, the right thing done 27 of 30

Her own voice
  she says: it is 9 40
  a sound file with 24,706 bytes, and nothing was sent anywhere
```

[Back to the project](../README.md)
