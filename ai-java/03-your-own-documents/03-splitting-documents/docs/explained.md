# Splitting Documents: the story

**The manual of a coffee machine is cut into pieces. Cut with a ruler, half of the answers are torn apart. Cut at the headings, almost all stay whole.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Where do you cut?

![a boring question, with great effect](images/where-do-you-cut.svg)

*a boring question, with great effect*

Your coffee machine is blinking red. How do I start removing the lime? The answer is somewhere in the manual. A search by meaning can find it, but first the manual has to be cut into pieces. If a piece is too large, it is about everything and nothing, and the search cannot place it on the map. If it is too small, half of the answer is missing. So where do we put the scissors? It sounds like a detail. But in practice, this question decides more often about good and bad answers than the choice of the model.

```text
How do I start removing the lime?
```

## Cut with the ruler

![the ruler cannot read](images/cut-with-the-ruler.svg)

*the ruler cannot read*

The simplest way is a ruler. After every two hundred letters, we cut, no matter what is written there. The search even finds a good place. Mix one bag of powder with half a litre of water, and pour it into the tank. Hold both b, u. And there the piece ends, in the middle of the word buttons! How long do you have to hold them, and which ones? Nobody knows, because that is on the next piece. A language model that gets this text would now have to guess. And you know how much they like doing that.

```text
 hard to remove.  # Removing lime Hard water leaves lime in the pipes. The red light tells you when it is time. Mix one bag of powder with half a litre of water and pour it into the tank. Hold both bu
```

## Whole sentences

![whole sentences, and mixed subjects](images/whole-sentences.svg)

*whole sentences, and mixed subjects*

So let us be more careful, and only cut between two sentences. No word is torn apart any more. Many guides also recommend repeating the last sentence at the start of the next piece, so that nothing gets lost in between. We do that. What comes out? Wipe the pipe at once, because dried milk is hard to remove. And then, hard water leaves lime. That is the end of one chapter and the beginning of the next, mixed together. Each sentence is whole, but the piece does not know what it is about. Milk or lime?

```text
Wipe the pipe at once, because dried milk is hard to remove. Hard water leaves lime in the pipes. The red light tells you when it is time.
```

## The author has already cut

![what belongs together stays together](images/the-author-has-already-cut.svg)

*what belongs together stays together*

Then we look at the manual itself. It has headings! First use, making coffee, milk foam, removing lime. The author has already thought about what belongs together. We only have to follow. Each chapter becomes one piece, and carries its heading in front. Removing lime: mix the powder, hold both buttons for five seconds, never use vinegar. There it is, the complete answer in one piece. The heading helps twice. The search knows what the piece is about, and so does the reader. Only if a chapter is very long, we cut it by sentences, and every part keeps the heading.

```text
Removing lime: Hard water leaves lime in the pipes. The red light tells you when it is time. Mix one bag of powder with half a litre of water and pour it into the tank. Hold both buttons for five seconds. Never use vinegar, because it damages the seals.
```

## An exam for scissors

![the good advice was wrong here](images/an-exam-for-scissors.svg)

*the good advice was wrong here*

One question proves nothing, so we hold an exam. Six questions, and for each of them we know which words a complete answer needs. The ruler with one hundred letters does not manage a single one. With two hundred letters, it is three. Whole sentences bring four. And with the repeated sentence, which everybody recommends? Only two! It mixes the subjects even more. The headings win, with five of six. This does not mean that repeating is always bad. It means that advice from other people was made with other documents. Yours has to take its own exam.

```text
ruler, 100 letters         13 of   94 letters: 0 of 6 answers complete
ruler, 200 letters          7 of  175 letters: 3 of 6 answers complete
sentences, 200              7 of  160 letters: 4 of 6 answers complete
sentences, 200, repeated    9 of  166 letters: 2 of 6 answers complete
headings, 300               6 of  201 letters: 5 of 6 answers complete
everything in one piece     1 of 1225 letters: 6 of 6 answers complete
```

## Look at the one that is missing

![the word coffee pulls it to the wrong chapter](images/look-at-the-one-that-is-missing.svg)

*the word coffee pulls it to the wrong chapter*

Which question went wrong? What do I do before the first coffee? The answer is in the chapter called first use. But the search finds: making coffee. Quite understandable, because the word coffee is all over it, and hardly appears in the right chapter. There are several ways out. You could fetch the two best pieces instead of one. Or combine the search by meaning with a search for words, which is coming soon in this chapter. And why not take the whole manual as one piece? For a few pages, that is a very good idea. For three hundred pages, it no longer fits.

```text
What do I do before the first coffee?
found: Making coffee: Put ground coffee into the filter, seven grams for one cup. Press the round button once for a small cup, and twice for a large one. The light blinks while the water is heating up. When the light is steady, the coffee runs.
```

## What to remember

![follow the author, and then measure](images/what-to-remember.svg)

*follow the author, and then measure*

To sum up. Before you can search in a document, it has to be cut, and that decides a great deal. A ruler tears answers apart. Whole sentences are better. The best place is where the author has already divided the text, and each piece keeps its heading. Collect some real questions, write down what a complete answer needs, and hold an exam. Do not believe any advice that you have not tried on your own documents, and this includes ours. And look at your pieces from time to time. It takes five minutes, and often it is a surprise.

```text
ruler, 100 letters         13 of   94 letters: 0 of 6 answers complete
ruler, 200 letters          7 of  175 letters: 3 of 6 answers complete
sentences, 200              7 of  160 letters: 4 of 6 answers complete
sentences, 200, repeated    9 of  166 letters: 2 of 6 answers complete
headings, 300               6 of  201 letters: 5 of 6 answers complete
everything in one piece     1 of 1225 letters: 6 of 6 answers complete
```

## Everything the demo prints

```text
The question
  How do I start removing the lime?

Cut with the ruler
   hard to remove.  # Removing lime Hard water leaves lime in the pipes. The red light tells you when it is time. Mix one bag of powder with half a litre of water and pour it into the tank. Hold both bu

Whole sentences
  Wipe the pipe at once, because dried milk is hard to remove. Hard water leaves lime in the pipes. The red light tells you when it is time.

With the heading
  Removing lime: Hard water leaves lime in the pipes. The red light tells you when it is time. Mix one bag of powder with half a litre of water and pour it into the tank. Hold both buttons for five seconds. Never use vinegar, because it damages the seals.

The exam
  ruler, 100 letters         13 of   94 letters: 0 of 6 answers complete
  ruler, 200 letters          7 of  175 letters: 3 of 6 answers complete
  sentences, 200              7 of  160 letters: 4 of 6 answers complete
  sentences, 200, repeated    9 of  166 letters: 2 of 6 answers complete
  headings, 300               6 of  201 letters: 5 of 6 answers complete
  everything in one piece     1 of 1225 letters: 6 of 6 answers complete

What is still missing
  What do I do before the first coffee?
  found: Making coffee: Put ground coffee into the filter, seven grams for one cup. Press the round button once for a small cup, and twice for a large one. The light blinks while the water is heating up. When the light is steady, the coffee runs.
```

[Back to the project](../README.md)
