# Graph Retrieval: the story

**Who is the boss of the person who repaired the lift? No note says that. But three notes together do, if you follow the thread from one to the next.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A question without an answer

![a detective would take a red thread](images/a-question-without-an-answer.svg)

*a detective would take a red thread*

Somebody has repaired the lift in the Rose House, and you would like to praise the company to its boss. Who is the boss of the person who repaired it? You have a box with sixteen notes. One says that Olga Winter repaired the lift. Another one says for which company she works. And a third one says who runs this company. No single note answers your question. But a detective would smile. They would take a pin and a red thread, and go from one note to the next. That is just what we are going to teach the computer.

```text
16 notes, for example: Olga Winter repaired the lift in the Rose House.
the question: Who is the boss of the person who repaired the lift in the Rose House?
```

## Take what sounds similar

![the link between them is missing](images/take-what-sounds-similar.svg)

*the link between them is missing*

First, we try the usual search. It brings the three notes that sound most like the question. The one about Olga and the lift is among them, very good. Then comes a note about a boss, by luck even the right one. And the third one says that Tom Baker replaced some windows. What does he have to do with it? Nothing, but the sentence sounds similar. What is missing is the note that says where Olga works. It speaks neither of a lift nor of a boss. So the most important link is missing, because it does not sound like the question. The model then has to guess.

```text
Olga Winter repaired the lift in the Rose House.
The boss of Swift Lifts is Ivan Reed.
Tom Baker replaced the windows in the Hill House.
the model says: Ivan Reed
```

## Tie a net

![whoever occurs in two notes ties them together](images/tie-a-net.svg)

*whoever occurs in two notes ties them together*

So we tie a net. We go through all the notes, and write down which names occur in them. In the first one, there are Olga Winter and the Rose House. In the second one, Olga Winter and Swift Lifts. Do you notice something? Olga occurs in both. So there is a thread from the first note to the second. That is all. In the end, we have sixteen names and sixteen notes, and it is connected like a real net. This is done only once, before anybody asks. And it does not need a clever model here, because we recognise the names by their capital letters.

```text
names in the first two notes: Olga Winter, Rose House and Olga Winter, Swift Lifts
16 names, and 16 notes between them
```

## Walk along the threads

![each note leads on to the next one](images/walk-along-the-threads.svg)

*each note leads on to the next one*

Now we walk. In the question, there is the Rose House. That is where we begin. First step: which note mentions it? Olga repaired the lift there. A new name has turned up, Olga. Second step: where else does she occur? She works for Swift Lifts. Third step: what do we know about this company? The boss is Ivan Reed. There we are! On the desk, there are now exactly those notes that we need, and not a single one about windows. The model reads them, and says: Ivan Reed. We did not search for something similar. We followed the connection.

```text
after step 1: Olga Winter repaired the lift in the Rose House.
after step 2: Olga Winter works for the company Swift Lifts.
after step 3: The boss of Swift Lifts is Ivan Reed.
the model says: Ivan Reed
```

## The longer the way

![the longer the way, the more the net helps](images/the-longer-the-way.svg)

*the longer the way, the more the net helps*

How do the two compare? If one note is enough, both ways are always right. With two or three notes, the usual search is right in only half the cases, and partly by luck. With four, not once. The net finds all the notes every time, and all sixteen answers are right. But we had to help a little. At first, the model was supposed to answer immediately, and got confused, although everything was on its desk. Then we asked it to write down the way first, from note to note, and only after that the name. From then on, everything was right. People also make fewer mistakes if they write down their working.

```text
needs         similar: found, right   net: found, right
one note                   4      4            4      4
two notes                  2      2            4      4
three notes                0      2            4      4
four notes                 0      0            4      4
always out of 4
```

## What to remember

![follow the thread, step by step](images/what-to-remember.svg)

*follow the thread, step by step*

To sum up. Some answers are spread over several notes, and the one in the middle often does not sound like the question. So tie a net: whoever occurs in two notes connects them. Begin with the names in the question, and walk from there, step by step. Do not walk further than necessary, or the desk will be full again. And let the model write down its way before it answers. In real life, the hardest part is recognising that two names mean the same person. So much for finding. Now let us think about what should lie on the desk at all, and what should not.

```text
after step 1: Olga Winter repaired the lift in the Rose House.
after step 2: Olga Winter works for the company Swift Lifts.
after step 3: The boss of Swift Lifts is Ivan Reed.
the model says: Ivan Reed
```

## Everything the demo prints

```text
A question without an answer
  16 notes, for example: Olga Winter repaired the lift in the Rose House.
  the question: Who is the boss of the person who repaired the lift in the Rose House?

Take what sounds similar
  Olga Winter repaired the lift in the Rose House.
  The boss of Swift Lifts is Ivan Reed.
  Tom Baker replaced the windows in the Hill House.
  the model says: Ivan Reed

Tie a net
  names in the first two notes: Olga Winter, Rose House and Olga Winter, Swift Lifts
  16 names, and 16 notes between them

Walk along the threads
  after step 1: Olga Winter repaired the lift in the Rose House.
  after step 2: Olga Winter works for the company Swift Lifts.
  after step 3: The boss of Swift Lifts is Ivan Reed.
  the model says: Ivan Reed

The longer the way
  needs         similar: found, right   net: found, right
  one note                   4      4            4      4
  two notes                  2      2            4      4
  three notes                0      2            4      4
  four notes                 0      0            4      4
  always out of 4
```

[Back to the project](../README.md)
