# Vector Index with Lucene: the story

**The photos move into a real search engine that is simply a Java library. It walks from photo to photo like through a town, and also knows which country they are from.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A search engine in a folder

![a search engine without a server](images/a-search-engine-in-a-folder.svg)

*a search engine without a server*

Our holiday photos already have a cabinet with drawers. We built it by hand, to see how it works. For a real website, we would rather take something that others have tested for many years. Lucene is a search engine, but not a server. It is a Java library. You give it a folder on the disk, and hand over your photos. Each one has a number, a country, and its place on the map of meanings. When everything is written, the folder is the index. Tomorrow, the program opens it again, and nothing has to be sorted a second time.

```text
10000 photos are in the index
```

## Asking the way through the town

![big jumps first, then small steps](images/asking-the-way-through-the-town.svg)

*big jumps first, then small steps*

Lucene does not use drawers. It builds a net of paths. Each photo knows some of its neighbours. A search is like asking the way in a strange town. You start somewhere, and ask: who of your neighbours is nearer to my goal? You go there, and ask again. Soon you have arrived. So that the way is not too long, there are several levels. On top are the motorways, with few exits, for big jumps. Below are the small streets, for the last few metres. So even in a huge town, a few steps are enough.

```text
effort  10:  97.7 percent of the best ten found
effort  20:  99.4 percent of the best ten found
effort  50: 100.0 percent of the best ten found
effort 100: 100.0 percent of the best ten found
```

## How much effort?

![a little more effort, and nothing is missing](images/how-much-effort.svg)

*a little more effort, and nothing is missing*

If you only ever follow the best neighbour, you may end up in a dead end. So it is better to keep several good places in view while you walk. How many, that is the effort. With an effort of ten, almost ninety-eight percent of the ten best photos are found. With twenty, it is more than ninety-nine. And with fifty, all of them, in our test. More effort means more steps, so a little more time. It is the same deal as with the drawers: a knob between fast and certain. And again, we only know it because we have compared it with the exact way.

```text
effort  10:  97.7 percent of the best ten found
effort  20:  99.4 percent of the best ten found
effort  50: 100.0 percent of the best ten found
effort 100: 100.0 percent of the best ten found
```

## Only photos from Japan

![filtered afterwards, almost nothing is left](images/only-photos-from-japan.svg)

*filtered afterwards, almost nothing is left*

Now somebody clicks on a photo, and says: but only from Japan, please. The obvious way is this. We search for the ten most similar ones, and throw away whatever is not from Japan. And what is left? One single photo. The other nine were from Italy, Norway, or Peru. The visitor sees an almost empty page, though there are thousands of photos from Japan. That is a very common mistake, and it is hard to notice. With a frequent country, it still works quite well. With a rare one, suddenly nothing comes at all.

```text
filtered afterwards: 1 of 10 photos are left
filtered while searching: 10 photos, all from Japan: true
```

## The condition comes along

![strict conditions belong into the search](images/the-condition-comes-along.svg)

*strict conditions belong into the search*

So we give the condition to the search itself. While Lucene walks through the town, it goes on through streets with foreign photos. But it only collects the ones from Japan, and does not stop until it has enough. Now we get ten photos, and all ten are from Japan. In Java, this is one more parameter. The same holds for everything that must be strictly true. Is it in stock? May this user see it at all? Particularly with rights, this matters. What somebody is not allowed to see should not even take part in the search.

```text
filtered afterwards: 1 of 10 photos are left
filtered while searching: 10 photos, all from Japan: true
```

## Library or server?

![begin with the library](images/library-or-server.svg)

*begin with the library*

Do you need a big search server, or a special database for your map? Often not. As long as one application writes and searches, a library is enough. There is nothing to install and nothing to look after, and the data stay in your folder. If several applications write at the same time, or if one computer is no longer enough, it is time for a server. Many of them have exactly this library inside. So what you have learned here is still true there: a net of paths, some effort, and the condition in the search.

```text
10000 photos are in the index
```

## What to remember

![a net of paths, and the condition comes along](images/what-to-remember.svg)

*a net of paths, and the condition comes along*

To sum up. Lucene is a search engine that lives inside your Java program, and keeps everything in a folder. For places on the map, it builds a net of paths, with big jumps on top and small steps below. The effort says how many good candidates it keeps in view. More effort finds more, and takes a little longer. Conditions belong into the search, and not behind it, or the page stays empty. And as always, compare a few questions with the exact way. Then you do not have to hope that it is good enough. You know it.

```text
effort  10:  97.7 percent of the best ten found
effort  20:  99.4 percent of the best ten found
effort  50: 100.0 percent of the best ten found
effort 100: 100.0 percent of the best ten found
```

## Everything the demo prints

```text
Writing the index
  10000 photos are in the index

How much effort?
  effort  10:  97.7 percent of the best ten found
  effort  20:  99.4 percent of the best ten found
  effort  50: 100.0 percent of the best ten found
  effort 100: 100.0 percent of the best ten found

Only photos from Japan
  filtered afterwards: 1 of 10 photos are left
  filtered while searching: 10 photos, all from Japan: true
```

[Back to the project](../README.md)
