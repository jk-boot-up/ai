# Quantisation with PyTorch: the story

**A small writer has to get by with less and less memory. With four bits, nobody notices. With two, it only stammers. Unless it practises.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A writer in full weight

![every word builds on those before it](images/a-writer-in-full-weight.svg)

*every word builds on those before it*

Our small writer has practised well. With all the decimal places, it takes up almost four hundred thousand bytes, and ninety-six percent of its stories are without a mistake. Now it is to move into a smaller flat. With digits, we have seen that rounding does no harm. But writing is something different. Every word builds on all the words before it. If it makes a mistake at the beginning, and confuses she with he, the whole story is spoiled. So is a language model more delicate? We round its weights, and then we simply read what it writes.

```text
32 bits:  397,824 bytes, surprise 0.187, 96% of the stories are good
```

## Fewer and fewer rungs

![four bits, and then comes the cliff](images/fewer-and-fewer-rungs.svg)

*four bits, and then comes the cliff*

With eight bits, it takes up less than a third of the room, and writes just as well. With four bits, it is about a seventh, and ninety-five percent of the stories are good. That can hardly be told apart. With three bits, it begins: only eighty-four percent. And with two bits, it is over. Not one single story is right any more. The surprise has shot up to seven times what it was. So there is no gentle slope here. It is a cliff. That is why so many models are offered with four bits. It is the last safe place before the edge.

```text
 8 bits:  109,056 bytes: surprise 0.187, 96% of the stories are good
 4 bits:   59,904 bytes: surprise 0.187, 95% of the stories are good
 3 bits: stored like 4 bits: surprise 0.194, 84% of the stories are good
 2 bits: stored like 4 bits: surprise 1.348, 0% of the stories are good
```

## Small groups

![one giant only disturbs its neighbours](images/small-groups.svg)

*one giant only disturbs its neighbours*

How do we get a little more out of it? By giving not only each row a ladder of its own, but each small group of weights. If one of them is very large, then it only spoils its few neighbours, and not the whole row. With three bits and groups of sixty-four, the surprise is zero point two zero two. With groups of thirty-two, it is a little less, and with groups of eight, a little less again. But every ladder has to be stored as well. If the groups are too small, you spend more on the ladders than you save on the weights. Thirty-two is a good middle.

```text
3 bits, groups of 64: surprise 0.202
3 bits, groups of 32: surprise 0.194
3 bits, groups of  8: surprise 0.193
```

## Practise on the ladder

![it gets used to the thick gloves](images/practise-on-the-ladder.svg)

*it gets used to the thick gloves*

With two bits, our writer was finished. Can it still be saved? Yes, if it may practise. Think of somebody who has to write with thick gloves on. At first, it is just a scribble. But after a while, the hand gets used to it. So we let the model practise for a short time, with its weights already rounded. On the way there, everything is rounded, and on the way back, we pretend that nothing has been. After one hundred and fifty steps, eighty-eight percent of its stories are good again, in place of zero. With only three different values for each weight!

```text
2 bits after some practice: surprise 0.186, 88% of the stories are good
```

## What fits into your computer?

![thanks to the diet, it fits](images/what-fits-into-your-computer.svg)

*thanks to the diet, it fits*

What does that mean for your computer? Let us say it has eight gigabytes, and the system needs some of that itself. A model with one billion weights always fits. One with eight billion needs sixteen gigabytes with sixteen bits, so it does not fit. With four bits, it takes up only four, and it runs. That is a really useful model! One with seventy billion stays outside, even with four bits. So the diet decides whether you can have a good language model at home at all, without the internet, and without paying anything to anybody.

```text
1 billion weights   16 bits 2.0 GB fits, 4 bits 0.5 GB fits
8 billion weights   16 bits 16.0 GB does not fit, 4 bits 4.0 GB fits
70 billion weights  16 bits 140.0 GB does not fit, 4 bits 35.0 GB does not fit
```

## What to remember

![smaller, and hardly any worse](images/what-to-remember.svg)

*smaller, and hardly any worse*

To sum up. A language model also survives rounding. With four bits, you notice almost nothing. Below that comes a cliff. Small groups with their own ladders help, and with a little practice, even two bits are possible. That is why large models today can live on small computers. They become smaller, and also a bit faster, because there is less to fetch. But one thing stays slow. The model has to think anew for every single word. Could somebody not help it with that?

```text
 8 bits:  109,056 bytes: surprise 0.187, 96% of the stories are good
 4 bits:   59,904 bytes: surprise 0.187, 95% of the stories are good
 3 bits: stored like 4 bits: surprise 0.194, 84% of the stories are good
 2 bits: stored like 4 bits: surprise 1.348, 0% of the stories are good
```

## Everything the demo prints

```text
With all the decimal places
  32 bits:  397,824 bytes, surprise 0.187, 96% of the stories are good

Fewer and fewer rungs
   8 bits:  109,056 bytes: surprise 0.187, 96% of the stories are good
   4 bits:   59,904 bytes: surprise 0.187, 95% of the stories are good
   3 bits: stored like 4 bits: surprise 0.194, 84% of the stories are good
   2 bits: stored like 4 bits: surprise 1.348, 0% of the stories are good

Large and small groups
  3 bits, groups of 64: surprise 0.202
  3 bits, groups of 32: surprise 0.194
  3 bits, groups of  8: surprise 0.193

Practise on the ladder
  2 bits after some practice: surprise 0.186, 88% of the stories are good

What fits into 8 GB
  1 billion weights   16 bits 2.0 GB fits, 4 bits 0.5 GB fits
  8 billion weights   16 bits 16.0 GB does not fit, 4 bits 4.0 GB fits
  70 billion weights  16 bits 140.0 GB does not fit, 4 bits 35.0 GB does not fit
```

[Back to the project](../README.md)
