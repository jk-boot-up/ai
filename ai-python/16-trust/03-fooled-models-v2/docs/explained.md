# Fooled Models: the story

**A new defence stops every attack, and everybody is relieved. Then somebody simply comes in through another door.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Many small steps

![look at the compass after every step](images/many-small-steps.svg)

*look at the compass after every step*

In our first version, we pushed all the dots of a digit a little in the worst direction, in one large step. Now the network is larger, and can recognise lines and curves. Ninety-seven percent of the digits are right. One large step brings it down to sixty. But it is like walking in fog. If you look at the compass once, and then run off, you will soon be going the wrong way. It is better to take small steps, and look again after each of them. With ten small steps, and without going any further in total, only fifty-five percent are right.

```text
normal pictures: 97% right
one large step: 60% right
ten small steps, just as far in all: 55% right
```

## A goal of its own

![every digit becomes an eight](images/a-goal-of-its-own.svg)

*every digit becomes an eight*

So far, we only wanted the network to be wrong, no matter how. But somebody who is up to no good wants something particular. Say, every digit on a cheque should become an eight. We only have to turn the attack round. Do not run away from the right answer, but towards the one that we want. If each dot may change by ten percent, a quarter of the digits become an eight. With twenty percent, it is ninety-five of a hundred, and with thirty, all of them. We can still read what is really written there. The network cannot, and it is quite sure of itself.

```text
changed by 10%: 25% of all other digits become an eight
changed by 20%: 95% of all other digits become an eight
changed by 30%: 100% of all other digits become an eight
```

## A sticker

![a sticker that shouts louder than the digit](images/a-sticker.svg)

*a sticker that shouts louder than the digit*

The next trick does not hide at all. It is a small sticker, sixteen dots out of sixty-four, and it always goes into the same corner. We work it out once, and then stick it onto any digit. And in sixty-four of a hundred cases, the network says: that is a three. The digit next to it is still completely untouched! The sticker just shouts louder than everything else. People have printed such stickers, and put them next to a banana. The computer then said: a toaster. So nobody has to change a picture in secret. It is enough to put something next to it.

```text
16 of 64 dots, always in the same corner: 64% of all other digits become a three
```

## It only looks like a defence

![the door is locked, and the window is open](images/it-only-looks-like-a-defence.svg)

*the door is locked, and the window is open*

Somebody has an idea. We round every dot first, to black, white or grey. Then tiny changes disappear! We try it out. The attack runs, and ninety-six percent are right, as if nothing had happened. Hurrah? Be careful. We look at the fooled pictures, and they have not changed at all. The attack was looking for a direction, and because of the rounding, it did not find one. So it just stood still. The weakness is still there, it is only hidden. We take pictures that were made for a similar network, and now only thirty-eight percent are right. The front door was locked, and the window was open.

```text
rounded to three greys: 96% right
attacked directly: 96% right
attacked with pictures made for a similar network: 38% right
```

## A real defence

![a good lock, but not a promise](images/a-real-defence.svg)

*a good lock, but not a promise*

The second defence is honest and hard work. While it is learning, the network only gets to see fooled pictures, made by the strong attack, and always with the right answer. That takes several times as long. Afterwards, it is still right with normal digits. And with the changes that it has practised, it gets eighty-one percent, instead of fifty-five. With changes twice as large, it is only twenty-three. That is not much, but before, it was one. So this defence does not promise that nothing can happen. It makes the attack more expensive, and that is what a good lock does, too.

```text
changed by   before   after practising
        0%      97%                98%
       10%      55%                81%
       20%       1%                23%
```

## What to remember

![be suspicious when everything goes too well](images/what-to-remember.svg)

*be suspicious when everything goes too well*

To sum up. Many small steps are stronger than a large one. An attacker can choose a goal, or simply stick something next to it. If a defence stops an attack completely, be suspicious, and try another way in. Practising with fooled pictures really helps, but only up to a point. So nobody should rely on a model alone when somebody has an interest in fooling it. In all of this, we were asking whether a model can be deceived from outside. But can it also give something away, about the people it has learned from?

```text
rounded to three greys: 96% right
attacked directly: 96% right
attacked with pictures made for a similar network: 38% right
```

## Everything the demo prints

```text
Many small steps
  normal pictures: 97% right
  one large step: 60% right
  ten small steps, just as far in all: 55% right

A goal of its own
  changed by 10%: 25% of all other digits become an eight
  changed by 20%: 95% of all other digits become an eight
  changed by 30%: 100% of all other digits become an eight

A sticker
  16 of 64 dots, always in the same corner: 64% of all other digits become a three

A defence that only looks like one
  rounded to three greys: 96% right
  attacked directly: 96% right
  attacked with pictures made for a similar network: 38% right

A real defence
  changed by   before   after practising
          0%      97%                98%
         10%      55%                81%
         20%       1%                23%
```

[Back to the project](../README.md)
