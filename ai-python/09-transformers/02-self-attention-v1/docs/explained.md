# Self-Attention: the story

**A bank by the river, or a bank with money? Every word looks at all the others, and then it knows what it means.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A word with two meanings

![on its own, bank could be either](images/a-word-with-two-meanings.svg)

*on its own, bank could be either*

The fisher sits on the river bank. The clerk takes my money from the bank. The same word, but you did not hesitate for a moment. You knew at once which bank was meant each time. How? The other words told you. A river, a fisher: so it is the edge of the water. Money, a clerk: so it is the building. But for a computer, bank is always the same row of numbers. Half of it is money, and half of it is water. How can we teach it to listen to the neighbours?

```text
the fisher sits on the river bank
the clerk takes my money from the bank
bank on its own: money 1, water 1
```

## Everybody looks at everybody

![what fits gets a large share](images/everybody-looks-at-everybody.svg)

*what fits gets a large share*

We let every word look at all the others, and ask: how well do you fit me? In the first sentence, bank looks at river with thirty-two percent, and at fisher with nineteen. The small words, such as the and on, get only four percent each. In the second sentence, it is money with thirty percent, and clerk with eighteen. Nobody had to tell bank which words are important. It came out of comparing the numbers. And all the other words do the same at the same moment. Everybody looks at everybody.

```text
bank looks at the 4%, fisher 19%, sits 4%, on 4%, the 4%, river 32%, bank 32%
bank looks at the 4%, clerk 18%, takes 4%, my 4%, money 30%, from 4%, the 4%, bank 30%
```

## The word has changed

![the neighbours decide what it means](images/the-word-has-changed.svg)

*the neighbours decide what it means*

And now bank takes something from each of them, as much as its share says. From river, a lot. From the, hardly anything. When everything is mixed, bank has become a new row of numbers. By the river, it contains mostly water: one point two four, and only zero point three two of money. In the other sentence, it is the other way round. Before that, both banks were exactly the same. Now they are only half alike. The word has not just been read. It has understood its sentence.

```text
by the river  money 0.32, water 1.24
with money    money 1.19, water 0.30
the two banks are alike with 0.49; before, it was 1.00
```

## Question, label and content

![everybody asks, offers and gives](images/question-label-and-content.svg)

*everybody asks, offers and gives*

So far, everybody only looked for words like themselves. But sometimes you need something quite different. The word takes would like to know: who does it? For that, it does not need another verb, but a person. So each word gets three roles. It asks a question. It wears a label that says what it has to offer. And it has a content that it passes on. If takes asks for people, it looks at clerk with sixty-one percent. The network can learn by itself which questions are worth asking.

```text
who does it? takes looks at my 15%, clerk 61%, takes 15%, money 8%
```

## Do not look ahead

![what is still to come is covered up](images/do-not-look-ahead.svg)

*what is still to come is covered up*

There is one rule that is needed for writing. A language model should guess the next word. If it could already look at it, that would be cheating! So we cover up everything that is still to come. The first word can only look at itself. The second one can look at two words, and the third one at three. The shares still make one hundred percent every time, only of fewer words. The word on has no question at all. So it looks at all four equally, with twenty-five percent each.

```text
the     100%   0%   0%   0%
fisher    4%  96%   0%   0%
sits     19%  25%  56%   0%
on       25%  25%  25%  25%
```

## Something is missing

![for this method, both are the same](images/something-is-missing.svg)

*for this method, both are the same*

This method has a great advantage. There is no long way from the first word to the last. Every word reaches every other one in a single step, and all of them can work at the same time. But something strange happens. If we mix up all the words of the sentence, exactly the same comes out for bank! It only looks at who is there, and not at where they stand. The dog bites the man, and the man bites the dog, would be the same. We will have to do something about that later.

```text
bank in a mixed-up sentence is the same as before: True
```

## What to remember

![ask, compare, and take what fits](images/what-to-remember.svg)

*ask, compare, and take what fits*

To sum up. In self-attention, every word looks at every other one. It asks a question, compares it with the labels of the others, and takes from each content as much as fits. After that, the word knows what it means in this sentence. For writing, the future is covered up. Everything happens in one step, and at the same time. The price is that each looks at each, so twice as many words cost four times as much. In the next project, a network learns by itself where to look.

```text
bank looks at the 4%, fisher 19%, sits 4%, on 4%, the 4%, river 32%, bank 32%
bank looks at the 4%, clerk 18%, takes 4%, my 4%, money 30%, from 4%, the 4%, bank 30%
```

## Everything the demo prints

```text
A word with two meanings
  the fisher sits on the river bank
  the clerk takes my money from the bank
  bank on its own: money 1, water 1

Everybody looks at everybody
  bank looks at the 4%, fisher 19%, sits 4%, on 4%, the 4%, river 32%, bank 32%
  bank looks at the 4%, clerk 18%, takes 4%, my 4%, money 30%, from 4%, the 4%, bank 30%

Bank has changed
  by the river  money 0.32, water 1.24
  with money    money 1.19, water 0.30
  the two banks are alike with 0.49; before, it was 1.00

Question, label, content
  who does it? takes looks at my 15%, clerk 61%, takes 15%, money 8%

Only look back
  the     100%   0%   0%   0%
  fisher    4%  96%   0%   0%
  sits     19%  25%  56%   0%
  on       25%  25%  25%  25%

The order does not matter
  bank in a mixed-up sentence is the same as before: True
```

[Back to the project](../README.md)
