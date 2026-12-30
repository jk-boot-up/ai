# Speech Recognition: the story

**A voice message is only air that trembles. How does it become a written sentence?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Only air that trembles

![a long row of numbers, and no words in it](images/only-air-that-trembles.svg)

*a long row of numbers, and no words in it*

If you say something, the air begins to tremble. A microphone measures how strongly, eight thousand times in every second. That gives a long row of numbers. A short message of less than two seconds already has almost fourteen thousand of them. If you look at these numbers one by one, you cannot find any words in them. There is no gap between the letters, either. And everybody sounds different. One person speaks high and quickly, another one deep and slowly. Still, you understand both of them without any effort. How does your ear do that?

```text
'anna is at mum later': 1.7 seconds, 13,850 numbers, for example -0.17, 0.05, 0.01, 0.04, 0.42
```

## A picture of the sound

![each sound has its own pattern](images/a-picture-of-the-sound.svg)

*each sound has its own pattern*

The ear does something clever. It splits the sound up into high and low pitches. We do that, too. For each hundredth of a second, we measure how loud the low pitches are, the middle ones, and the high ones. This gives a picture. Time runs from left to right, and the pitch from the bottom to the top. In such a picture, an a looks quite different from an i. The a is loud in the middle. The i has one loud place very low down, and one very high up. And an s only hisses at the very top. So a message becomes a picture.

```text
170 moments with 40 pitches each, 2.0 times fewer numbers
```

## A guess for every moment

![one guess for every moment](images/a-guess-for-every-moment.svg)

*one guess for every moment*

Now a network looks at this picture, from left to right, and also from right to left. For every moment, it says which letter it hears. An a, still an a, then nothing new, then an n, and again an n. It does not know exactly where a letter begins and ends. Nobody has told it, either. In the training, it only got the sound and the finished sentence. All the possible ways of spreading the letters over the time were counted together. That is a great help, because nobody would want to mark by hand when each letter was spoken.

```text
--aaa--nnnnnn-aaa--  -iii-sss---  -aaa--t--   mmmmuuuummmmm-   -llll-aa--tt-eeeeerrr-
```

## Squeeze it together

![first squeeze, and then remove](images/squeeze-it-together.svg)

*first squeeze, and then remove*

There are far too many letters now. So we squeeze them, in two steps. First, equal neighbours become one. Then, all the signs for nothing new disappear. From a, a, nothing, n, n, nothing, n, nothing, a, we get Anna. Why do we need these signs at all? Because of the double n! Without a sign between them, both would melt into one. That happened with our message: Ana is at mum later. One n is missing, because the network heard no gap there. Everything else is right, although this voice was completely new to it.

```text
ana is at mum later
```

## How many mistakes?

![whoever knows the words hears better](images/how-many-mistakes.svg)

*whoever knows the words hears better*

We test it with one hundred and twenty new messages by strangers. Not even three of a hundred words are wrong. Once, it heard non in place of noon. You would not make such a mistake, because you know that there is no such word. So we give it a small dictionary. Whenever it writes a word that does not exist, we take the most similar real one. Now it is less than one in a hundred. Real programs go further. They ask a language model which word would make sense here. After all, you also understand people better if you know what they are talking about.

```text
120 new messages by strangers: 2.8% of the words are wrong
said:  mario meet tea noon
heard: mario meet tea non
```

## Out in the street

![practise where you will be needed](images/out-in-the-street.svg)

*practise where you will be needed*

So far, it was quiet. Now we go out into the street. With only a little more noise than in the training, ninety-nine percent of the words are suddenly wrong! It is not a little worse. It understands nothing at all any more. You would hardly have noticed the noise. The network has never heard any, and takes it for sounds. The remedy is simple. We let a new one practise in the street as well. With noise that is even louder, only ten percent of the words are wrong now. So always practise where you will be needed later.

```text
noise 0.05: 1% of the words are wrong
noise 0.1 : 99% of the words are wrong
noise 0.2 : 100% of the words are wrong
after practising in the street, too: 10% with noise 0.2
```

## What to remember

![from the air to the letter](images/what-to-remember.svg)

*from the air to the letter*

To sum up. Sound is a long row of numbers. We turn it into a picture that shows which pitches are loud, and when. A network guesses a letter for every moment, and the guesses are squeezed together into a text. It learns from sound and sentence alone, without anybody marking the letters. A dictionary helps, and noise has to be practised. Large models do the same, with real voices in a hundred languages. Now the machine can listen. In the next project, we turn everything around, and it reads us a story.

```text
170 moments with 40 pitches each, 2.0 times fewer numbers
```

## Everything the demo prints

```text
Only air that trembles
  'anna is at mum later': 1.7 seconds, 13,850 numbers, for example -0.17, 0.05, 0.01, 0.04, 0.42

A picture of the sound
  170 moments with 40 pitches each, 2.0 times fewer numbers

Letter by letter
  --aaa--nnnnnn-aaa--  -iii-sss---  -aaa--t--   mmmmuuuummmmm-   -llll-aa--tt-eeeeerrr-

Squeeze it
  ana is at mum later

How many mistakes
  120 new messages by strangers: 2.8% of the words are wrong
  said:  mario meet tea noon
  heard: mario meet tea non

A dictionary helps
  with the most similar real word: 0.8% wrong

Out in the street
  noise 0.05: 1% of the words are wrong
  noise 0.1 : 99% of the words are wrong
  noise 0.2 : 100% of the words are wrong
  after practising in the street, too: 10% with noise 0.2
```

[Back to the project](../README.md)
