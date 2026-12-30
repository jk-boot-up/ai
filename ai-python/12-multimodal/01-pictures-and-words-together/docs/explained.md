# Pictures and Words Together: the story

**You type in: a red ball on the left. And out of hundreds of photos come exactly the right ones, although nobody has ever labelled them.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Searching without labels

![letters here, and coloured dots there](images/searching-without-labels.svg)

*letters here, and coloured dots there*

You are looking for that one photo with the red ball on the beach. You have thousands of them on your telephone, and none of them has a label. Still, you type in, red ball, and there it is. How is that possible? A computer cannot compare a word with a photo. The one consists of letters, and the other one of coloured dots. They have nothing in common. We build something like this ourselves. We have three thousand small painted photos, and for each one a sentence that somebody has said about it. For example, the ring is white.

```text
3,000 photos with sentences for learning, and 400 new ones without any
one of the sentences: the ring is white
```

## A map for both

![pull together, and push apart](images/a-map-for-both.svg)

*pull together, and push apart*

The idea is a map. One network looks at a photo, and says where it belongs on the map. A second one reads a sentence, and puts it on the same map. At first, everything lies there higgledy-piggledy. Then they play a game. Sixty-four photos and their sixty-four sentences are shuffled, and each photo has to find its own sentence. If they are close together, good. Everything that does not belong together is pushed apart. Nobody ever says what a ball is, or what red means. They have to find that out by themselves.

```text
the loss falls from 4.3 to 1.5
search the new photos: of the first five, 5% fit before, and 97% after
```

## Search with a sentence

![take whatever lies closest](images/search-with-a-sentence.svg)

*take whatever lies closest*

Now we take four hundred new photos that it has never seen. We ask for a red ball on the left. The sentence gets its place on the map, and we take the photos that lie closest to it. All of the first three show a red ball on the left. There is something yellow: a yellow ball, a yellow box, another yellow ball. Of the first five photos, ninety-seven percent fit. Before the training, it was only five. And searching is very quick, because each photo keeps its place on the map. Only the new sentence has to be worked out.

```text
a red ball on the left    -> red ball left, red ball left, red ball left
there is something yellow -> yellow ball right, yellow box right, yellow ball right
a white box               -> white box right, white box right, white box right
```

## Never seen together

![blue it knows, and balls it knows, too](images/never-seen-together.svg)

*blue it knows, and balls it knows, too*

Now a trap. In the training, there was never a blue ball. There were blue boxes and red balls, but never a blue ball. The same goes for four more combinations. Nobody has ever said this sentence to it, and no such photo was ever shown. Then we ask for it. And it finds them, without a single mistake! So it has not learned photos by heart. It has understood that blue is one thing, and a ball is another, and that you can put them together. Children do that, too. If you know a cow, and you know purple, then you will also recognise a purple cow.

```text
a blue ball never occurred in the training: blue ball left, blue ball left, blue ball left
for all five secret combinations: 100% of the first five fit
```

## Drawers made of words

![a new drawer is only a new sentence](images/drawers-made-of-words.svg)

*a new drawer is only a new sentence*

There is one more surprise. Usually, if you want to sort photos into drawers, you need a separate training with many examples for each drawer. Here, we just write a sentence on each drawer: a photo of a ball, a photo of a ring, and so on. Every photo goes to the nearest sentence. Ninety-five percent land in the right drawer, and with colours, it is one hundred. We have not trained anything for it. If you need a new drawer tomorrow, you simply write a new sentence. That is why this kind of model has become so popular.

```text
shapes   95% in the right drawer, without any training for it
colours  100% in the right drawer, without any training for it
```

## What to remember

![one map for everything](images/what-to-remember.svg)

*one map for everything*

To sum up. Pictures and sentences cannot be compared directly. But two networks can give both of them a place on the same map. They learn by pulling together what belongs together, and pushing the rest apart. After that, you can search photos with sentences, sort them into drawers made of words, and even find things that were never seen together. But the map only says, this fits. It cannot answer a question. How much is the tea on this receipt? For that, the network has to look more closely, and this is what it does next.

```text
the loss falls from 4.3 to 1.5
search the new photos: of the first five, 5% fit before, and 97% after
```

## Everything the demo prints

```text
An album without labels
  3,000 photos with sentences for learning, and 400 new ones without any
  one of the sentences: the ring is white

Who belongs to whom
  the loss falls from 4.3 to 1.5
  search the new photos: of the first five, 5% fit before, and 97% after

Search with a sentence
  a red ball on the left    -> red ball left, red ball left, red ball left
  there is something yellow -> yellow ball right, yellow box right, yellow ball right
  a white box               -> white box right, white box right, white box right

Never seen together
  a blue ball never occurred in the training: blue ball left, blue ball left, blue ball left
  for all five secret combinations: 100% of the first five fit

Drawers made of words
  shapes   95% in the right drawer, without any training for it
  colours  100% in the right drawer, without any training for it
```

[Back to the project](../README.md)
