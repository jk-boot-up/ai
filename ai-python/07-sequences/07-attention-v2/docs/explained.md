# Attention with PyTorch: the story

**Two interpreters translate the same sentences. One has to remember everything, and the other may look back.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Two interpreters

![the last word becomes the first](images/two-interpreters.svg)

*the last word becomes the first*

Two interpreters are to translate from English into a very simple German. In this language, the time comes first, and then the verb. So: the old tree buys the big hat today, becomes: today buys the old tree the big hat, in German words. It is nonsense, but good for practising. The order changes, and the last word even becomes the first. The first interpreter hears the sentence once, and then has to say it from memory. The other one has made notes, one for each word, and may look at them.

```text
the new big old hat buys the new green old man today
  -> heute kauft der neu gross alt hut der neu gruen alt mann
the old tree buys the big hat today
  -> heute kauft der alt baum der gross hut
```

## How he looks at his notes

![a new question for every word](images/how-he-looks-at-his-notes.svg)

*a new question for every word*

How does the second one do it? For every word that he wants to write, he asks himself: what do I need now? That is his question. He compares it with all his notes, and shares out his attention. From that, he gets a mix, and it tells him what he needs right now. Then he writes the word. For the next word, he asks a new question, and looks somewhere else. It is the librarian again. Only that the shelves are now his own notes, and that he learns by himself which questions are good ones.

```text
one thought    surprise 2.58 -> 0.248
may look back  surprise 2.56 -> 0.002
```

## The longer, the clearer

![the one who looks back does not get tired](images/the-longer-the-clearer.svg)

*the one who looks back does not get tired*

With six words, both are perfect. With eight, the one without notes is at ninety percent. With ten words, forty-three. And with twelve, only six percent of his sentences are right! He gets the words mixed up, forgets one, or invents another. The one who may look back stays at one hundred percent the whole time. No matter how long the sentence is, he never has to remember it. It is not that he is more clever. He just has the easier task, because he has the text in front of him.

```text
words             6     8    10    12
one thought    100%   90%   43%    6%
may look back  100%  100%  100%  100%
```

## Watch him look

![for every word he writes, he looks at one](images/watch-him-look.svg)

*for every word he writes, he looks at one*

And now the most beautiful part: we can watch him. When he writes heute, he looks at today, at the very end of the sentence. For kauft, he looks at buys, in the middle. Then he jumps to the front: der, alt, mann, for the, old, man. After that, to the back again, to red and hat. Nobody told him which word belongs to which. We only showed him pairs of sentences. He found out by himself that alt means old, and that you have to look there. You could make a dictionary out of this.

```text
writes heute   looks at today  100%
writes kauft   looks at buys   100%
writes der     looks at the    100%
writes alt     looks at old    100%
writes mann    looks at man    100%
writes der     looks at the    100%
writes rot     looks at red    100%
writes hut     looks at hat    100%
```

## What about the filling?

![a cover for what nobody should see](images/what-about-the-filling.svg)

*a cover for what nobody should see*

One small detail, on which many have come to grief. We translate many sentences at once, and the short ones are filled up. There is nothing in this filling, and nobody may look there. So we set the points for these places to minus infinity, and in the shares, that becomes exactly zero. Such a cover is called a mask. You will meet it again soon, in a more important role. When a language model learns to guess the next word, it must not look at the words that are still to come. That is done in the same way.

```text
writes heute   looks at today  100%
writes kauft   looks at buys   100%
writes der     looks at the    100%
writes alt     looks at old    100%
writes mann    looks at man    100%
writes der     looks at the    100%
writes rot     looks at red    100%
writes hut     looks at hat    100%
```

## What to remember

![what if we only looked?](images/what-to-remember.svg)

*what if we only looked?*

To sum up. Whoever has to remember a whole sentence in one thought fails if it gets long. Whoever may look back at each word does not. For every word that is written, a new question is asked, and it looks at the notes that fit. You can even see where it looks. Now somebody had a daring idea. If looking back is so good, do we need the memory at all? What if all words simply look at each other, all at the same time? This question opens the door to the next chapter.

```text
words             6     8    10    12
one thought    100%   90%   43%    6%
may look back  100%  100%  100%  100%
```

## Everything the demo prints

```text
Sentences for the translators
  the new big old hat buys the new green old man today
    -> heute kauft der neu gross alt hut der neu gruen alt mann
  the old tree buys the big hat today
    -> heute kauft der alt baum der gross hut

Remember, or look back
  one thought    surprise 2.58 -> 0.248
  may look back  surprise 2.56 -> 0.002

The longer the sentence
  words             6     8    10    12
  one thought    100%   90%   43%    6%
  may look back  100%  100%  100%  100%

Where does it look
  writes heute   looks at today  100%
  writes kauft   looks at buys   100%
  writes der     looks at the    100%
  writes alt     looks at old    100%
  writes mann    looks at man    100%
  writes der     looks at the    100%
  writes rot     looks at red    100%
  writes hut     looks at hat    100%
```

[Back to the project](../README.md)
