# Knowledge Graph: the story

**Who is related to whom at a big family party? Small sentences become a net, and the net answers questions.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A big family party

![each arrow says: is a parent of](images/a-big-family-party.svg)

*each arrow says: is a parent of*

You are at a big party, and you do not know anybody. Somebody explains: Rosa is a parent of Paul. Rosa is a parent of Eva. Paul is a parent of Lena and of Max. Eva is a parent of Nina. Nina lives in Rome, and works as a baker. After a while your head is spinning. So you take a napkin, and draw. Each person is a dot. Each sentence is an arrow from one dot to another. Every fact has just three parts: who, how, and whom. Such a drawing is called a knowledge graph.

```text
Paul parent-of Lena
Paul parent-of Max
Nina lives-in Rome
Nina works-as baker
13 facts altogether
```

## Ask with a blank

![Paul is a parent of whom?](images/ask-with-a-blank.svg)

*Paul is a parent of whom?*

Now the napkin can answer questions. A question is simply a fact with a blank. Paul is a parent of whom? Follow the arrows that leave Paul: Lena and Max. Who is a parent of Nina? Follow the arrows that arrive at Nina, but backwards: Eva and Jan. Who lives in Rome? Lena and Nina. So that this is fast, the program keeps three lists for each word: the facts that begin with it, the facts with this relation, and the facts that end with it. It never has to read through everything.

```text
Paul parent-of ?   Lena, Max
? parent-of Nina   Eva, Jan
? lives-in Rome    Lena, Nina
```

## Two blanks in one question

![a parent, a child, and Rome](images/two-blanks-in-one-question.svg)

*a parent, a child, and Rome*

Questions can be longer. Who has a child in Rome? There is no arrow for that. So we ask in two parts. First: who is a parent of whom? That gives eight pairs. Then we keep only the pairs in which the child lives in Rome. Three are left: Paul with Lena, and Eva and Jan with Nina. The person in the middle has to be the same one in both parts. In this way, you can put questions together like toy bricks, and get answers that nobody has ever written down.

```text
Eva has a child in Rome: Nina
Jan has a child in Rome: Nina
Paul has a child in Rome: Lena
```

## Facts that nobody told you

![Paul and Eva are siblings, so their children are cousins](images/facts-that-nobody-told-you.svg)

*Paul and Eva are siblings, so their children are cousins*

Now it becomes clever. Nobody has said that Lena and Nina are cousins. But you can work it out. If two people have the same parent, they are siblings: Paul and Eva. If two people are siblings, their children are cousins: Lena and Nina. We write down three such rules, for grandparents, siblings and cousins. The program applies them, and finds fourteen new facts, more than the thirteen that we typed in! A few sentences were enough, because the net knew more than anybody had said.

```text
14 new facts, and none of them was typed in
Lena cousin-of Nina
Rosa grandparent-of Lena, Max, Nina
```

## How is Max connected with a baker?

![five facts join Max with a baker](images/how-is-max-connected-with-a-baker.svg)

*five facts join Max with a baker*

You can also ask how two things are connected. What has Max got to do with a baker? The program starts at Max, and spreads over the net like a wave, until it reaches the baker. Paul is a parent of Max. Paul is a parent of Lena too. Lena lives in Rome. Nina lives in Rome as well. And Nina works as a baker. So Max has a sister in the same town as a baker. Detectives, banks and researchers in medicine use nets like this one to find connections that nobody had thought of.

```text
Paul parent-of Max
Paul parent-of Lena
Lena lives-in Rome
Nina lives-in Rome
Nina works-as baker
```

## What is missing

![one arrow arrives at Lena, but there should be two](images/what-is-missing.svg)

*one arrow arrives at Lena, but there should be two*

Now ask: who are the parents of Lena? The net says: Paul. Only Paul? Everybody has a mother! But nobody has written her down. A net knows only what somebody has told it, and most nets are full of holes. So the answer should be: I know of one parent. Not: there is only one. This is important today, too. When a language model looks facts up in a knowledge graph, it no longer has to guess. But it still has to know that a missing arrow is not a no.

```text
? parent-of Lena   Paul: her mother was never written down
```

## What to remember

![small sentences, one large net](images/what-to-remember.svg)

*small sentences, one large net*

To sum up. Cut knowledge into small sentences with three parts: who, how, and whom. Together they form a net. A question is a sentence with a blank, and larger questions are put together from small ones. Rules add new facts that nobody typed in. A walk along the arrows shows how two things are connected. And if something is missing in the net, that does not mean that it is not true.

```text
Paul parent-of Lena
Paul parent-of Max
Nina lives-in Rome
Nina works-as baker
13 facts altogether
```

## Everything the demo prints

```text
Knowledge in small sentences
  Paul parent-of Lena
  Paul parent-of Max
  Nina lives-in Rome
  Nina works-as baker
  13 facts altogether

Questions with a blank
  Paul parent-of ?   Lena, Max
  ? parent-of Nina   Eva, Jan
  ? lives-in Rome    Lena, Nina

Questions with several blanks
  Eva has a child in Rome: Nina
  Jan has a child in Rome: Nina
  Paul has a child in Rome: Lena

New facts from old ones
  14 new facts, and none of them was typed in
  Lena cousin-of Nina
  Rosa grandparent-of Lena, Max, Nina

How are two people connected
  Paul parent-of Max
  Paul parent-of Lena
  Lena lives-in Rome
  Nina lives-in Rome
  Nina works-as baker

What is missing
  ? parent-of Lena   Paul: her mother was never written down
```

[Back to the project](../README.md)
