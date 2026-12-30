# Remembering Earlier Work: the story

**Why does the first word take so long, and then the text flows? The model takes notes.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Read everything again?

![every word costs more than the one before](images/read-everything-again.svg)

*every word costs more than the one before*

You ask a chat program something. For a moment, nothing happens. Then the first word appears, and suddenly the text flows. Why this pause at the beginning? Let us look at how a model writes. For each new word, it reads the whole text from the beginning, all of it. The first word costs our little model about three hundred and ninety thousand multiplications. The fortieth costs two point three million, because the text has become longer. It is as if you read a whole letter from the start, just to add one more word.

```text
10 words are given, 40 are written; the first one costs 389,440 multiplications, the last one 2,268,928
```

## Take notes

![earlier words never change](images/take-notes.svg)

*earlier words never change*

But wait. What changes about the earlier words when a new one is added? Nothing at all! They may only look back, never ahead. So they never notice that the text goes on. Their labels and their contents stay the same for ever. Then why do we work them out again and again? We write them down. A new word only has to work out its own things, and looks at the notes of the others. Now the first word costs as much as before, but the second only forty thousand. That is almost ten times less. And the text is exactly the same.

```text
the first one costs 389,440, the second 40,576, the last 47,872
the same text: True
```

## What is in the notes?

![keep the labels and the contents](images/what-is-in-the-notes.svg)

*keep the labels and the contents*

Each word has three roles, as you know: a question, a label, and a content. Which of them do we have to keep? The question of an old word has long been answered. Nobody needs it any more. But its label and its content are needed again and again, because all the later words look at them. So exactly these two are in the notes, and that for each brick of the tower. When a new word arrives, it asks its question, compares it with all the labels in the notes, and takes the contents that fit. Then it adds its own to the list.

```text
the first one costs 389,440, the second 40,576, the last 47,872
the same text: True
```

## Why the first word takes longer

![first read, and then write quickly](images/why-the-first-word-takes-longer.svg)

*first read, and then write quickly*

Now the pause at the beginning is easy to explain. Before the first word, the model has to read your whole question, and take notes about all of it. If your question has ten words, that is quick. With a thousand words, the first one costs almost two hundred and thirty million multiplications. But the second only costs two hundred and thirty thousand, a thousand times less! So a long question makes you wait for the first word, and not for all the others. Whoever pastes in a whole book has to be patient for a moment.

```text
a question with    10 words: the first word costs     389,440, the second  40,576
a question with   100 words: the first word costs   5,608,000, the second  57,856
a question with 1,000 words: the first word costs 228,865,600, the second 230,656
```

## How much is saved?

![the longer the text, the more it saves](images/how-much-is-saved.svg)

*the longer the text, the more it saves*

How much does it save in total? For ten new words, it is almost eight times less work. For a hundred, fifty-seven times. For four hundred words, about one page, two hundred and thirty-five times less! The longer the text, the more it pays. Without this trick, a page would take minutes in place of seconds. There would be no chat programs as we know them. And it costs no accuracy at all. We have compared both texts word by word, and they are the same. It is rare to get so much for so little.

```text
 10 words:     5,780,800 without notes,     761,536 with notes,   7.6 times less
100 words:   303,472,000 without notes,   5,337,856 with notes,  56.9 times less
400 words: 7,484,608,000 without notes,  31,824,256 with notes, 235.2 times less
```

## Notes need room

![less time, but more space](images/notes-need-room.svg)

*less time, but more space*

Is there really no price? There is one: the notes need room. For ten words, our little model keeps about two thousand numbers. For a thousand words, it is one hundred and ninety-two thousand. So it grows evenly with the text. In our case, that is nothing. But in a large model, each word leaves behind hundreds of thousands of numbers, and the notes can become larger than one would like. We have swapped time for space. You know this trade from the very first chapters, and it turns up again and again in computing.

```text
   10 words:   1,920 numbers
  100 words:  19,200 numbers
1,000 words: 192,000 numbers
```

## What to remember

![never work anything out twice](images/what-to-remember.svg)

*never work anything out twice*

To sum up. When a model writes, the earlier words no longer change, because they never look ahead. So it keeps their labels and contents as notes. Then each new word costs only a little, and the text stays exactly the same. First the question has to be read, and that is why you wait for the first word. After that, it flows. The price is space, which grows with the length of the text. In the next project, we do this for many people at once, and see how large such notes become in practice.

```text
the first one costs 389,440, the second 40,576, the last 47,872
the same text: True
```

## Everything the demo prints

```text
Read everything again
  10 words are given, 40 are written; the first one costs 389,440 multiplications, the last one 2,268,928

Take notes
  the first one costs 389,440, the second 40,576, the last 47,872
  the same text: True

Why the first word takes longer
  a question with    10 words: the first word costs     389,440, the second  40,576
  a question with   100 words: the first word costs   5,608,000, the second  57,856
  a question with 1,000 words: the first word costs 228,865,600, the second 230,656

How much is saved
   10 words:     5,780,800 without notes,     761,536 with notes,   7.6 times less
  100 words:   303,472,000 without notes,   5,337,856 with notes,  56.9 times less
  400 words: 7,484,608,000 without notes,  31,824,256 with notes, 235.2 times less

The notes need room
     10 words:   1,920 numbers
    100 words:  19,200 numbers
  1,000 words: 192,000 numbers
```

[Back to the project](../README.md)
