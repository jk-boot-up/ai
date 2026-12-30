# Vector Index: the story

**Drawers, a net of paths, or only short notes? A finished library offers several kinds of shelves. Which one is the right one for you?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The honest shelf

![the honest shelf is the yardstick](images/the-honest-shelf.svg)

*the honest shelf is the yardstick*

You have built drawers with your own hands, and now you know how they work. For your real project, you go to the shop, and there are several shelves to choose from. We put the same sixty thousand places onto each of them, and ask the same two hundred questions. The first one is the honest shelf. It has no order at all, and it looks at everything. So it always finds all the true neighbours. It needs fifteen megabytes. This is our yardstick. Whoever wants to be quicker has to show how much they miss compared with it.

```text
60,000 places with 64 numbers each
look at all of them: 100% found, 15 MB
```

## Drawers from the shop

![an old friend, now ready-made](images/drawers-from-the-shop.svg)

*an old friend, now ready-made*

The second shelf is an old friend. It has one hundred and twenty-eight drawers, and for each question, it opens the four nearest. That is only about three percent of all the places. Still, it finds ninety-five percent of the true neighbours. It hardly needs any more room than the honest one. In the library, all of this is three lines of program. But the knobs are the same as in our own version: how many drawers there are, and how many are opened. If you have not understood them, you will not be able to turn them. So it was worth building it ourselves.

```text
128 drawers, 4 of them opened: 95% found, 16 MB
```

## A net of paths

![my friend lives closer to it](images/a-net-of-paths.svg)

*my friend lives closer to it*

The third shelf works in quite a different way. Imagine that you are looking for a house in a strange town. You ask somebody, and they say: I do not know it, but my friend over there lives closer to it. You go there, and ask again. With each step, you get nearer, until nobody knows anyone who is closer. In this net, each place knows a few neighbours. To avoid getting lost, the search keeps several candidates in mind. With sixteen, it finds ninety-seven percent, and with sixty-four, practically everything. In return, it has to store the paths, and needs twenty-four megabytes.

```text
keeps  16 candidates in mind: 97% found
keeps  64 candidates in mind: 100% found
keeps 256 candidates in mind: 100% found
it needs 24 MB
```

## Only short notes

![near the church, and then the exact address](images/only-short-notes.svg)

*near the church, and then the exact address*

The fourth shelf saves room. In place of the exact place, it only writes a short note. It is like saying, the house near the church, in place of the full address. Fifteen megabytes become two. But now, only forty-nine percent are found, because many houses are near the church. Is that useless? No, there is a trick. With the short notes, we fetch fifty candidates, which is more than we need. Then we look up the exact address of these fifty, and compare again. And now we have ninety-five percent. So a rough search and a second look belong together.

```text
16 small numbers for each place: 2 MB, 49% found
fetch 50, and compare those exactly: 95% found
```

## Save it, and open it again

![one shelf belongs to one model](images/save-it-and-open-it-again.svg)

*one shelf belongs to one model*

Building such a shelf takes time. With many millions of places, it can take hours. So you build it once, and save it in a file. In the morning, the program opens the file, and is ready at once. We try it. All sixty thousand places are back, and the answers are the same as before. But note down which model the places came from. If you change the model later, all the places on the map move. Then the old shelf is worthless, and has to be built again. That sounds obvious, but it is one of the most common mistakes in practice.

```text
60,000 places are back, the same answers as before: yes
```

## What to remember

![choose the one that suits you](images/what-to-remember.svg)

*choose the one that suits you*

To sum up. The honest shelf is always right, and for a few thousand texts, it is all you need. Drawers save most of the work, and need little extra room. A net of paths finds nearly everything very quickly, but needs more memory. Short notes are tiny, but only good together with a second look. There is no best shelf, only one that suits you. Measure what is found, and what it costs. Now we can find texts quickly. But what is a text, actually? A whole book, or a sentence? How to cut documents properly comes next.

```text
keeps  16 candidates in mind: 97% found
keeps  64 candidates in mind: 100% found
keeps 256 candidates in mind: 100% found
it needs 24 MB
```

## Everything the demo prints

```text
The honest shelf
  60,000 places with 64 numbers each
  look at all of them: 100% found, 15 MB

Drawers from the shop
  128 drawers, 4 of them opened: 95% found, 16 MB

A net of paths
  keeps  16 candidates in mind: 97% found
  keeps  64 candidates in mind: 100% found
  keeps 256 candidates in mind: 100% found
  it needs 24 MB

Only short notes
  16 small numbers for each place: 2 MB, 49% found
  fetch 50, and compare those exactly: 95% found

Save it and open it again
  60,000 places are back, the same answers as before: yes
```

[Back to the project](../README.md)
