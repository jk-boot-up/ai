# Transfer Learning: the story

**A model has already seen thousands of faces. To know your two pets, it needs only ten photos.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Which one is Mimi?

![Mimi, Momo, Mimi, Momo, on bad photos](images/which-one-is-mimi.svg)

*Mimi, Momo, Mimi, Momo, on bad photos*

You have two pets, Mimi and Momo. Mimi has pointed ears, and Momo has round ones, and both have a white beard. Your phone should sort the photos by itself. So you want to train a network. But you only have ten photos, and they are not even good ones. We know what a network does with ten examples: it learns them by heart. If it begins from zero, it is right in sixty-three percent of the cases. That is not much better than tossing a coin. Do you now have to take a thousand photos?

```text
photos       from zero    only the head    everything, gently
     4            56%              85%                   83%
    10            63%              94%                   92%
    40            88%              98%                   98%
   200            99%              99%                   99%
```

## Somebody has already practised

![faces from the large collection](images/somebody-has-already-practised.svg)

*faces from the large collection*

No. Think of yourself. If a friend shows you their new dog, you recognise it again after one single look. You do not begin from zero, because you have already seen thousands of animals. You know what ears, eyes and a beard are. So we let a network practise first. It gets three thousand faces: some with pointed ears, some with a hat, others with a beard or glasses. After that, it recognises ninety-six percent of new faces. Mimi and Momo were never among them. But it now knows what ears are.

```text
3,000 faces of 10 kinds, for example with pointed ears, a hat or a beard
after a long training: 96% of new faces right
```

## A new head

![the body stays, only the head is new](images/a-new-head.svg)

*the body stays, only the head is new*

Now comes the trick. A network has two parts. The body in front finds things: edges, ears, beards. The head at the end decides what it is. We keep the body, for it knows so much already. We take off the head, because it only knows the ten old answers, and we put on a new one with two answers: Mimi or Momo. The body has fourteen thousand weights, and the new head not even six hundred. Only the head has to learn. For that, a few photos are enough.

```text
both have a white beard; Mimi has pointed ears, Momo has round ones
the body has 14,208 weights, the new head only 578
```

## Ten photos are enough

![the fewer photos, the more the old knowledge helps](images/ten-photos-are-enough.svg)

*the fewer photos, the more the old knowledge helps*

Now the test. With four photos, the network that starts from zero is at fifty-six percent, and the one with the old body at eighty-five. With ten photos, sixty-three against ninety-four! Not until two hundred photos are they equally good. So the old knowledge has saved you from taking almost two hundred photos. That is why hardly anybody begins from zero today. You take a network that others have trained for weeks, and add your own small part.

```text
photos       from zero    only the head    everything, gently
     4            56%              85%                   83%
    10            63%              94%                   92%
    40            88%              98%                   98%
   200            99%              99%                   99%
```

## Should the body learn, too?

![with few photos, leave the body alone](images/should-the-body-learn-too.svg)

*with few photos, leave the body alone*

Could the body not go on learning a little as well? It could. But then with very small steps, so that it does not lose what it knows. In our test, this was as good as with a frozen body, and with very few photos even slightly worse. As a rule of thumb: with few photos, train only the head. If you have many, first train the head, and then everything together, very gently. If your photos are quite different from the large collection, for example X-rays, then it is worth waking up the body.

```text
photos       from zero    only the head    everything, gently
     4            56%              85%                   83%
    10            63%              94%                   92%
    40            88%              98%                   98%
   200            99%              99%                   99%
```

## It can forget

![new knowledge can overwrite the old](images/it-can-forget.svg)

*new knowledge can overwrite the old*

What happens if you take large steps? We try it out. The network learns your two pets with a heavy hand. Then we put its old head back on, and ask about the old faces. With a frozen body, it still knows ninety-six percent. With large steps, it is only forty-five. It has forgotten the old things while learning the new ones. People are different: whoever learns Spanish does not forget how to cycle. For networks, that is a real problem, and it is still being worked on today.

```text
body frozen  96% of the old faces right, with the old head put back
large steps  45% of the old faces right, with the old head put back
```

## What to remember

![stand on the shoulders of others](images/what-to-remember.svg)

*stand on the shoulders of others*

To sum up. Do not begin from zero, if somebody has already learned something similar. Take a trained network, keep its body, and give it a new head. With a few photos, only the head learns. With many, the body may learn, too, but with tiny steps, or it forgets what it knew. This trick is used for photos, language, music and medicine. The great language models are also bodies that have read a lot, and people only add a little of their own.

```text
both have a white beard; Mimi has pointed ears, Momo has round ones
the body has 14,208 weights, the new head only 578
```

## Everything the demo prints

```text
The large collection
  3,000 faces of 10 kinds, for example with pointed ears, a hat or a beard
  after a long training: 96% of new faces right

Your two pets
  both have a white beard; Mimi has pointed ears, Momo has round ones
  the body has 14,208 weights, the new head only 578

Only a few photos
  photos       from zero    only the head    everything, gently
       4            56%              85%                   83%
      10            63%              94%                   92%
      40            88%              98%                   98%
     200            99%              99%                   99%

Does it still know the old faces
  body frozen  96% of the old faces right, with the old head put back
  large steps  45% of the old faces right, with the old head put back
```

[Back to the project](../README.md)
