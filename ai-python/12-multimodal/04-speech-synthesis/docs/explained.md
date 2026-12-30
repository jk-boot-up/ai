# Speech Synthesis: the story

**On the paper, there are only letters. How long is the a? Where does the voice rise? A network has to decide all that, before it can read aloud.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## What is missing on the paper

![the paper does not say how it sounds](images/what-is-missing-on-the-paper.svg)

*the paper does not say how it sounds*

Read me a story! A child says that, and you begin. But have you ever noticed how much you add? On the paper, it only says: Mia sat at the lake. Nothing tells you how long the a is, where you breathe, or that your voice falls at the end. A computer has to decide all of this. So we send a speaker into the studio, and let them read one hundred and fifty short sentences. The network listens, and learns. After that, it has to read a story that was never in the recordings. The speaker is artificial, by the way. We do not copy anybody's voice.

```text
150 recorded sentences, such as: not for small fish tom tom.
the story is not among them: mia sat at the lake. a small fish came near. ...
```

## Three questions

![how long, how high, and what sound](images/three-questions.svg)

*how long, how high, and what sound*

For each letter, the network asks three questions. How long? How high? And what does it sound like? The vowels get more time than the other letters, here eleven hundredths of a second. At the full stop, there is a long pause. The voice begins a little higher, and slowly falls until the end of the sentence. Nobody has written down these rules. The network has heard them in the recordings. And because it also looks at the neighbours of each letter, it knows whether a sentence is just beginning, or is nearly over.

```text
the mistake falls from 2.64 to 0.52
letter        m    i    a         s    a    t    .
how long      8   11   11    6    8   11    7   22   hundredths of a second
how high   1.08 1.06 1.04 1.01 0.99 0.96 0.94 0.91
```

## From the picture to the sound

![guess, listen, and correct](images/from-the-picture-to-the-sound.svg)

*guess, listen, and correct*

The network paints a picture of the sound: which pitches are loud, and when. When listening, we made such a picture from the sound. Now we have to go back, and that is difficult. The picture says how loud each pitch is, but not where its wave begins. It is like sheet music without a beat. So the computer guesses. It makes a sound, looks at what picture that would give, compares, and corrects itself. After forty corrections, the difference has become five times smaller. Then the picture and the sound almost match.

```text
after  0 corrections: the picture of the new sound is 0.60 away from the right one
after  5 corrections: the picture of the new sound is 0.28 away from the right one
after 40 corrections: the picture of the new sound is 0.12 away from the right one
```

## It reads the story

![each sound is made anew](images/it-reads-the-story.svg)

*each sound is made anew*

And now it reads. Mia sat at the lake. A small fish came near. Twenty-four words in nine and a half seconds, and they are saved in a sound file that you can play. It does sound like a little robot, but you can understand it. We also check it with a machine. For each vowel, it listens to which one it was. Thirty-two out of thirty-two are recognised. The story was not in the recordings, not a single sentence of it. The network has not stuck together finished pieces, as people used to do at railway stations. It has produced each sound anew.

```text
24 words, 9.5 seconds, saved as story.wav with 0.15 MB
a machine recognises 32 of 32 vowels in it
```

## Tom ran home?

![one small sign changes the melody](images/tom-ran-home.svg)

*one small sign changes the melody*

Tom ran home. Tom ran home? They are the same words, but you know at once what is meant. In the first sentence, the voice falls at the end, down to one hundred and twenty-one waves a second. In the second one, it rises to one hundred and fifty-one. The network has learned that from one small sign at the end of the line. And it has to know this in good time, a few letters before the question mark comes. That is why it reads the whole sentence before it begins to speak. You do that as well. Your eyes are always a little ahead of your mouth.

```text
tom ran home.  the o is at 121, and the a before at 133 waves a second
tom ran home?  the o is at 151, and the a before at 133 waves a second
```

## Quicker, or higher

![two separate knobs](images/quicker-or-higher.svg)

*two separate knobs*

Because length and pitch are separate, we can turn them as we like. One and a half times as quickly: the sentence now takes less than a second in place of one point four, and the voice stays just as high. With an old record player, that would not have worked. There, everybody sounded like a mouse when it turned faster. Or higher: the voice rises from one hundred and thirty-one to one hundred and fifty-seven waves, and the length stays the same. Real programs can imitate a voice from a few seconds of sound. That is impressive, and dangerous as well. So always ask before you copy somebody's voice.

```text
as learned  1.4 seconds, the voice is at 131 waves a second
quicker     0.9 seconds, the voice is at 131 waves a second
higher      1.4 seconds, the voice is at 157 waves a second
```

## What to remember

![from the letter to the air](images/what-to-remember.svg)

*from the letter to the air*

To sum up. Whoever reads aloud has to add something to the text: how long, how high, and what it sounds like. A network learns this from recordings. It paints a picture of the sound, and from this, the sound itself is found step by step. Punctuation is not decoration, because it carries the melody. And a voice belongs to the person who has it. Now our machine can see, listen and speak. But the world does not stand still. In the last project of this chapter, it watches films, and tries to guess what will happen next.

```text
the mistake falls from 2.64 to 0.52
letter        m    i    a         s    a    t    .
how long      8   11   11    6    8   11    7   22   hundredths of a second
how high   1.08 1.06 1.04 1.01 0.99 0.96 0.94 0.91
```

## Everything the demo prints

```text
A speaker in the studio
  150 recorded sentences, such as: not for small fish tom tom.
  the story is not among them: mia sat at the lake. a small fish came near. ...

Three questions for each letter
  the mistake falls from 2.64 to 0.52
  letter        m    i    a         s    a    t    .
  how long      8   11   11    6    8   11    7   22   hundredths of a second
  how high   1.08 1.06 1.04 1.01 0.99 0.96 0.94 0.91

From the picture to the sound
  after  0 corrections: the picture of the new sound is 0.60 away from the right one
  after  5 corrections: the picture of the new sound is 0.28 away from the right one
  after 40 corrections: the picture of the new sound is 0.12 away from the right one

Read the story
  24 words, 9.5 seconds, saved as story.wav with 0.15 MB
  a machine recognises 32 of 32 vowels in it

A question sounds different
  tom ran home.  the o is at 121, and the a before at 133 waves a second
  tom ran home?  the o is at 151, and the a before at 133 waves a second

Another voice
  as learned  1.4 seconds, the voice is at 131 waves a second
  quicker     0.9 seconds, the voice is at 131 waves a second
  higher      1.4 seconds, the voice is at 157 waves a second
```

[Back to the project](../README.md)
