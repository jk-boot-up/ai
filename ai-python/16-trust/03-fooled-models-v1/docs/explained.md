# Fooled Models: the story

**There is a famous picture of a panda. Somebody changed it by so little that no human being noticed. After that, the model saw an ape in it, and was very sure.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A good model

![for us, it is still the same panda](images/a-good-model.svg)

*for us, it is still the same panda*

There is a famous picture of a panda. A model recognised it straight away. Then somebody changed each dot by a tiny amount, so little that you and I would swear it was the same picture. After that, the model saw an ape in it, and was almost completely sure. How is that possible? We try it ourselves, with something smaller. Our model has learned to read handwritten digits, from about thirteen hundred examples. With new ones, it is right in ninety-seven percent of all cases. That is a good model. Nobody would think of being suspicious of it.

```text
learned from 1,297 digits, 97% of 500 new ones are right
```

## A one becomes a three

![a one, and still a one, but not for the model](images/a-one-becomes-a-three.svg)

*a one, and still a one, but not for the model*

How do you fool it? With its own weapons. In learning, the model works out how its weights have to change so that the mistake gets smaller. We turn that around. We leave the weights alone, and ask how each dot of the picture would have to change so that the mistake gets larger. Then we move every dot a little in this direction, by at most a tenth. Before, the model says: this is a one, and I am ninety-nine percent sure. After that, it says: this is a three, and I am ninety-eight percent sure. For you, it is still a one.

```text
before: it is a 1, 99% sure, and that is right
each dot is changed by at most 10%
after:  it is a 3, 98% sure
```

## Not just any change

![shaking the door, or using the key](images/not-just-any-change.svg)

*shaking the door, or using the key*

Perhaps the model is simply sensitive? Then any dirt on the lens would confuse it. We check that. We change each dot by just as much, but up or down by chance. Ninety-five percent are still right. The model hardly notices. If the same change is made on purpose, it is only fifty-four percent. And with twice as much, practically everything is wrong, while chance still leaves ninety-two percent. Imagine a door with a lock. You can shake it for a long time, and it will not open. But with the right little key, one turn is enough.

```text
change   by chance   on purpose
    5%         96%          84%
   10%         95%          54%
   20%         92%           1%
```

## It works on strangers, too

![the key also fits next door](images/it-works-on-strangers-too.svg)

*the key also fits next door*

Then I just keep my model secret, you might say. Nobody can work out the right change without it. We try that, too. We train a second model, larger, and with a different start. It has nothing to do with the first one. Then we show it the pictures that were made to fool the first one. It drops from ninety-seven to sixty-six percent. The key fits the lock of the neighbour! Both have learned from similar digits, and so they have similar weaknesses. An attacker can build their own model at home, practise on it, and then come to you.

```text
another model, trained separately: 97% right
with the pictures made for the first one: 66% right
```

## Practise with the tricks

![like a vaccination: it helps, but not against everything](images/practise-with-the-tricks.svg)

*like a vaccination: it helps, but not against everything*

What helps? The same as with a vaccination. While it is learning, we show the model each digit twice: once as it is, and once fooled, but with the right answer. Now it gets used to it. With the tricks, it is right in seventy-nine percent of all cases, in place of fifty-four. For this, it is one percent worse with normal digits, and learning takes longer. But we are not safe. If somebody changes the dots by twice as much, only thirty percent are right. The defence helps against what it has practised. So far, nobody knows a protection against everything.

```text
                      normal   fooled
as before                97%      54%
practised with tricks    96%      79%
and with twice as much change: 30%
```

## What to remember

![nearly always right is not the same as safe](images/what-to-remember.svg)

*nearly always right is not the same as safe*

To sum up. A model can be right nearly always, and still be fooled with a tiny change. Chance does not manage that, but whoever knows the direction does. The tricks often work on other models as well, so secrecy is no protection. Practising with fooled examples helps, but only up to a point. So do not let a model decide on its own when somebody has an interest in fooling it, for example at a border, or in traffic. In the next version, we do the same with a library, with a larger network, and with stronger attacks.

```text
before: it is a 1, 99% sure, and that is right
each dot is changed by at most 10%
after:  it is a 3, 98% sure
```

## Everything the demo prints

```text
A good model
  learned from 1,297 digits, 97% of 500 new ones are right

A digit becomes another one
  before: it is a 1, 99% sure, and that is right
  each dot is changed by at most 10%
  after:  it is a 3, 98% sure

Not just any change
  change   by chance   on purpose
      5%         96%          84%
     10%         95%          54%
     20%         92%           1%

It works on strangers, too
  another model, trained separately: 97% right
  with the pictures made for the first one: 66% right

Practise with the tricks
                        normal   fooled
  as before                97%      54%
  practised with tricks    96%      79%
  and with twice as much change: 30%
```

[Back to the project](../README.md)
