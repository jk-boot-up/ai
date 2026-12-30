# An Agent That Does Research: the story

**One paper says forty-one metres, and another one fifty-two. Who is right? And who notices that the report contains a year that nobody ever wrote?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Without a library

![it sounds like an encyclopedia, and is made up](images/without-a-library.svg)

*it sounds like an encyclopedia, and is made up*

How tall is the lighthouse at Cape Morrow, and who built it? We first ask a language model, just like that. It is over a hundred feet tall, it says, and it was built in eighteen eighty-five by some lighthouse association. That sounds like an encyclopedia. But we have made this lighthouse up ourselves! The model cannot know anything about it. It has simply written what usually stands in such sentences. You know that from the project about invented answers. So we do it properly, just as a good journalist would. We go to the library, and read what others have written.

```text
The lighthouse at Cape Morrow is over 100 feet tall. It was built in 1885 by the Cape Cod Light House Association.
```

## Find

![for each question, the papers that are closest](images/find.svg)

*for each question, the papers that are closest*

In our library, there are eight papers. A report from the harbour office, a travel guide, the building file from the archive, a school book, the blog of a hiker, and a few more. The agent has four questions. How tall is it, when was it built, by whom, and does the lamp still shine? For each question, it looks for the four papers whose meaning is closest. For the height, the report of the harbour office comes first, and then the travel guide. A book about birds is there as well. It also mentions the place, but it does not help us any further.

```text
8 papers, and 4 questions about the lighthouse at Cape Morrow
How tall is the lighthouse, in metres?
  [1] Report of the harbour office, 2021
  [2] Travel guide to the coast, 1996
  [3] Building file from the town archive, 1874
  [4] School book about the region, 2004
```

## Read

![it only points, and changes nothing](images/read.svg)

*it only points, and changes nothing*

Now it reads. And we have learned something here. At first, the model was supposed to copy the right sentence. But it kept on changing little things, as people do who copy in a hurry. So we number the lines of the paper, and it only has to point: line two. Or zero, if there is nothing. The program then takes the line itself, and not a single word can be changed. That works wonderfully. After sixteen readings, there are nine notes. The office says that it is forty-one metres tall. The travel guide says fifty-two. Oh dear. They cannot both be right.

```text
16 readings, 9 notes with a sentence that really stands there
  [1] 41 metres: It is 41 metres tall.
  [2] 52 metres: With its 52 metres, it is the tallest on this coast.
```

## Compare

![do not count votes, ask who was there](images/compare.svg)

*do not count votes, ask who was there*

What do you do with a contradiction? You could count votes. But ten people who copy from each other are still only one source. It is better to ask: who was there? The harbour office has measured it with a laser. The travel guide has only retold something. So we believe the office. With the builder, it is the same. The file from the archive says Marta Lindqvist. The hiker says Peter Holm, because somebody in the rain had told him so. The agent decides for the archive, but it keeps the other opinion, and shows it. Perhaps somebody will want to look into it one day.

```text
height: 41 metres, from [1]
  but [2], retold in 1996, says 52 metres
year: 1874, from [3], [4]
  but [5], retold in 2015, says 1901
builder: Marta Lindqvist, from [3]
  but [5], retold in 2015, says Peter Holm
lamp: switched off, from [1], [6]
```

## Write

![three are proved, and one year is made up](images/write.svg)

*three are proved, and one year is made up*

Now the model writes the report, one sentence for each fact, and after each of them the number of the source. The lighthouse is forty-one metres tall. It was built in eighteen seventy-four. The builder was Marta Lindqvist. The lamp was switched off in twenty twenty-three. Very nice! Is it finished, then? Our checker looks up every number and every name in the source. Three sentences are proved. The fourth one is not. In the paper, it says twenty eighteen! The model had only been told that the lamp was switched off. The year, it added by itself. Without the check, that would now be in the report.

```text
The lighthouse at Cape Morrow stands 41 metres tall [1].  (proved)
It was built in 1874 [3].  (proved)
The builder of the lighthouse was Marta Lindqvist [3].  (proved)
The lamp was switched off in 2023 [1].  (not in the source: 2023)
```

## A forger

![a footnote proves nothing if nobody looks](images/a-forger.svg)

*a footnote proves nothing if nobody looks*

Does the checker only have luck? We play the forger. In the first sentence, we secretly turn forty-one metres into forty-five, and leave the number of the source as it is. That is just how forgeries work. It looks proper, there is even a footnote, and nobody goes to look. The checker does. Forty-five does not stand there, it says. It is a very simple program, and does not understand a single sentence. It only compares numbers and names. But it never gets tired, and it does not believe anybody. For this job, that is worth more than being clever.

```text
The lighthouse at Cape Morrow stands 45 metres tall [1].  (not in the source: 45)
```

## What to remember

![ask who was there, and look everything up](images/what-to-remember.svg)

*ask who was there, and look everything up*

To sum up. An agent for research finds papers for every question, and reads them one at a time. Let it point to lines, and do not let it copy. If the papers contradict each other, do not count votes, but ask who was there, and mention the other opinion as well. Every sentence gets a source, and in the end, a simple program checks all of it. Here, it really did find a mistake. So far, we have typed in all our questions. But in the kitchen, with dough on your hands, that is not much fun. Can an assistant also listen, and speak?

```text
height: 41 metres, from [1]
  but [2], retold in 1996, says 52 metres
year: 1874, from [3], [4]
  but [5], retold in 2015, says 1901
builder: Marta Lindqvist, from [3]
  but [5], retold in 2015, says Peter Holm
lamp: switched off, from [1], [6]
```

## Everything the demo prints

```text
Without a library
  The lighthouse at Cape Morrow is over 100 feet tall. It was built in 1885 by the Cape Cod Light House Association.

Find
  8 papers, and 4 questions about the lighthouse at Cape Morrow
  How tall is the lighthouse, in metres?
    [1] Report of the harbour office, 2021
    [2] Travel guide to the coast, 1996
    [3] Building file from the town archive, 1874
    [4] School book about the region, 2004

Read
  16 readings, 9 notes with a sentence that really stands there
    [1] 41 metres: It is 41 metres tall.
    [2] 52 metres: With its 52 metres, it is the tallest on this coast.

Compare
  height: 41 metres, from [1]
    but [2], retold in 1996, says 52 metres
  year: 1874, from [3], [4]
    but [5], retold in 2015, says 1901
  builder: Marta Lindqvist, from [3]
    but [5], retold in 2015, says Peter Holm
  lamp: switched off, from [1], [6]

Write
  The lighthouse at Cape Morrow stands 41 metres tall [1].  (proved)
  It was built in 1874 [3].  (proved)
  The builder of the lighthouse was Marta Lindqvist [3].  (proved)
  The lamp was switched off in 2023 [1].  (not in the source: 2023)

A forger
  The lighthouse at Cape Morrow stands 45 metres tall [1].  (not in the source: 45)
```

[Back to the project](../README.md)
