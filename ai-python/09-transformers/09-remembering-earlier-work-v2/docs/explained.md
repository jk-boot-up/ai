# Remembering Earlier Work with PyTorch: the story

**Fifty readers at once, and each with a long text. Then the notes need more room than the model itself.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Four texts at once

![many readers at the same time](images/four-texts-at-once.svg)

*many readers at the same time*

A chat program does not talk to one person alone. It talks to many at the same time. So we now let the library write four texts at once, two hundred words for each. Once without notes, and once with them. In the end, all the texts are exactly the same. But with notes, it was more than twice as fast, and with longer texts, the difference keeps growing. So nobody does it without them any more. The question is no longer whether to take notes. The question is where to put them all.

```text
20 words are given and 200 written; the same texts: True
more than twice as fast with notes: True
```

## A notebook with room

![just turn to the next page](images/a-notebook-with-room.svg)

*just turn to the next page*

How do you keep such notes? If you glued a new page on for each word, everything would have to be copied into a new and slightly larger book every time. That takes long. It is better to buy a thick notebook right at the start. Ours has five hundred and twelve pages for each text. After reading the question, twenty are full. One more word, and it is twenty-one. Nothing had to be copied. We only turned to the next page. The disadvantage: you pay for the empty pages as well. And when the book is full, that is the end.

```text
after reading: 20 of 512 pages are full; size (4, 8, 512, 16)
one word more: 21 pages, and nothing had to be copied
```

## Larger than the model

![the notes outgrow the model](images/larger-than-the-model.svg)

*the notes outgrow the model*

Now let us calculate what that means for a large model. For a text with a thousand words, the notes need about five hundred megabytes. For eight thousand words, four thousand megabytes. That is half of the memory of a small computer, for one single conversation! And with fifty people at once, it is more than two hundred thousand. The model itself only needs about fourteen thousand. So the notes are many times larger than the whole model. This is what really limits how many people can use it at the same time.

```text
32 bricks, 32 heads with 128 numbers each, two bytes for each number
  1,000 words:      524 MB for one reader,    26,214 MB for fifty
  8,000 words:    4,194 MB for one reader,   209,715 MB for fifty
128,000 words:   67,109 MB for one reader, 3,355,443 MB for fifty
```

## Share the notes

![different questions, the same notes](images/share-the-notes.svg)

*different questions, the same notes*

How can we save? In every brick, there are many heads that look at different things, here thirty-two. So far, each has kept its own notes. But do they really have to? Several of them can use the same ones, and only ask different questions. If four heads share one set, the notes shrink to a quarter: from four thousand two hundred megabytes to one thousand. If all of them share a single set, it is only one hundred and thirty. That is like students who copy from one good set of notes. Most new models do it in groups, because then hardly any quality is lost.

```text
32 of 32 heads take notes: 4,194 MB for 8,000 words
 8 of 32 heads take notes: 1,049 MB for 8,000 words
 1 of 32 heads take notes:   131 MB for 8,000 words
our model with 2 in place of 8: 686,308 -> 612,004 weights, notes 65,536 -> 16,384
and it still writes the same with and without notes: True
```

## The same beginning for everybody

![read the beginning only once](images/the-same-beginning-for-everybody.svg)

*read the beginning only once*

There is another clever idea. In many programs, every conversation begins in the same way, with long instructions: be friendly, answer briefly, and so on. Let us say these are two thousand words. If a hundred people ask something, they would be read a hundred times. That makes two hundred and ten thousand words. But the notes about the same beginning are always the same! So you make them once, and everybody continues from there. Then only twelve thousand words are left to read. This is why some providers charge less if the beginning stays the same.

```text
a hundred users, each with the same 2,000 words of instructions and 100 words of their own
everything anew: 210,000 words to read; with shared notes for the beginning: 12,000
```

## What to remember

![three ways to save room](images/what-to-remember.svg)

*three ways to save room*

To sum up. Notes make writing fast, but they need room, and with many people and long texts, it is more than the model itself needs. Take a notebook with a fixed size, so that nothing has to be copied. Let several heads share their notes. And if many conversations begin in the same way, make the notes for that only once. So put what is always the same at the beginning, and what changes at the end. That completes our language models. But who says that only words can look at each other? What about pictures?

```text
32 bricks, 32 heads with 128 numbers each, two bytes for each number
  1,000 words:      524 MB for one reader,    26,214 MB for fifty
  8,000 words:    4,194 MB for one reader,   209,715 MB for fifty
128,000 words:   67,109 MB for one reader, 3,355,443 MB for fifty
```

## Everything the demo prints

```text
Four texts at once
  20 words are given and 200 written; the same texts: True
  more than twice as fast with notes: True

A notebook with room
  after reading: 20 of 512 pages are full; size (4, 8, 512, 16)
  one word more: 21 pages, and nothing had to be copied

The notes of a large model
  32 bricks, 32 heads with 128 numbers each, two bytes for each number
    1,000 words:      524 MB for one reader,    26,214 MB for fifty
    8,000 words:    4,194 MB for one reader,   209,715 MB for fifty
  128,000 words:   67,109 MB for one reader, 3,355,443 MB for fifty

Share the notes
  32 of 32 heads take notes: 4,194 MB for 8,000 words
   8 of 32 heads take notes: 1,049 MB for 8,000 words
   1 of 32 heads take notes:   131 MB for 8,000 words
  our model with 2 in place of 8: 686,308 -> 612,004 weights, notes 65,536 -> 16,384
  and it still writes the same with and without notes: True

The same beginning
  a hundred users, each with the same 2,000 words of instructions and 100 words of their own
  everything anew: 210,000 words to read; with shared notes for the beginning: 12,000
```

[Back to the project](../README.md)
