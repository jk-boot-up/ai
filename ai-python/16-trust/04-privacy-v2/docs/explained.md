# Learning Without Giving Anything Away: the story

**A network knows by heart what six hundred people have told it. A spy finds out who they are. How do you make it forget?**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Learned by heart

![memorised, including the printing errors](images/learned-by-heart.svg)

*memorised, including the printing errors*

Six hundred people have each written a digit, and said which one it is. But about every tenth of them has told us something strange. They wrote a three, and said it was a seven. That is their secret, and nobody else would say so. The network learns until it knows everything. In the end, it repeats a hundred percent of what it was told, even the strange things. It cannot have worked those out, because they are wrong. So it has learned them by heart. With new digits, it is right in only eighty-two percent. It is like a pupil who has memorised the whole book, including the printing errors.

```text
600 people, and about every tenth of them has told us something strange
the network repeats 100% of what they have said, even the strange things
new digits: 82.4% right
```

## A spy

![whoever does not blink knows somebody](images/a-spy.svg)

*whoever does not blink knows somebody*

Now a spy comes along. He gets two people. One of them was in the school of the network, and the other one was not. Which is which? He asks the network about both, and watches how surprised it is. Whoever it has seen before surprises it less. It is like at a party. If you say a name, and somebody does not blink, then perhaps they know that person. The spy is right in sixty-eight of a hundred cases. With a coin, it would have been fifty. Suppose that this had not been a school, but a clinic. Then he would now know who has been a patient there.

```text
one person from inside, one from outside: the spy finds the right one in 68%
```

## Everybody may pull a little

![nobody may pull too hard, and then there is noise](images/everybody-may-pull-a-little.svg)

*nobody may pull too hard, and then there is noise*

The library changes the learning in two ways. Normally, all people pull at the weights, and some pull very hard, especially the strange ones. Now, each person may only pull with a limited force. And then some noise is added, so that a single person is lost in the crowd. With medium noise, the spy is down to fifty-two percent. He is only guessing. And the new digits? Ninety-two percent, instead of eighty-two! That is a surprise. Because it can no longer memorise the strange answers, the network has to learn the rule. Forgetting can be healthy.

```text
noise   can leak out   new digits right   the spy
  0.5           39.3              92.0%       51%
  1.0            8.2              92.0%       52%
  2.0            2.6              89.4%       52%
  5.0            0.8              67.8%       51%
```

## How much noise?

![like salt in the soup](images/how-much-noise.svg)

*like salt in the soup*

How much noise should it be? The library also tells us how much could leak out at most, even to the cleverest spy in the world. The smaller this number, the better. With little noise, it is thirty-nine, and that is hardly a promise at all. With medium noise, it is eight. With strong noise, less than three, and the network still gets eighty-nine percent right. That is a good place. If we turn it up even further, the number falls below one. But then, only sixty-eight percent are right. So there is a price, and you have to decide where to stop, just like with salt in the soup.

```text
noise   can leak out   new digits right   the spy
  0.5           39.3              92.0%       51%
  1.0            8.2              92.0%       52%
  2.0            2.6              89.4%       52%
  5.0            0.8              67.8%       51%
```

## More people

![in a full stadium, nobody hears a single voice](images/more-people.svg)

*in a full stadium, nobody hears a single voice*

There is one thing that helps without costing anything: more people. We take the same noise, and the same number of steps. With seventy-five people, eighty-three can leak out, so there is practically no protection. With a hundred and fifty, it is thirty-nine. With six hundred, only eight. And at the same time, the digits are read better and better. Why is that? In a small room, you can hear every single voice. In a full stadium, nobody notices whether you are shouting along. So large companies with millions of people can protect them well, if they want to. A small practice finds it much harder.

```text
 75 people:  82.7 can leak out, 77.4% right
150 people:  39.1 can leak out, 88.0% right
600 people:   8.2 can leak out, 92.0% right
```

## What to remember

![learn the rule, and forget the people](images/what-to-remember.svg)

*learn the rule, and forget the people*

To sum up. A network can know people by heart, and a spy can notice that. If you limit how hard each person may pull, and add some noise, everybody disappears in the crowd. A library does that for you, and tells you how much could leak out at most. A little noise may even make the network better, because it has to learn the rule. More people make the protection stronger. So a model can be fair, explained, and discreet. But that is of no use if it tells you things that are simply not true. How do you notice that a model is making something up?

```text
one person from inside, one from outside: the spy finds the right one in 68%
```

## Everything the demo prints

```text
Learned by heart
  600 people, and about every tenth of them has told us something strange
  the network repeats 100% of what they have said, even the strange things
  new digits: 82.4% right

A spy
  one person from inside, one from outside: the spy finds the right one in 68%

With the library
  noise   can leak out   new digits right   the spy
    0.5           39.3              92.0%       51%
    1.0            8.2              92.0%       52%
    2.0            2.6              89.4%       52%
    5.0            0.8              67.8%       51%

More people
   75 people:  82.7 can leak out, 77.4% right
  150 people:  39.1 can leak out, 88.0% right
  600 people:   8.2 can leak out, 92.0% right
```

[Back to the project](../README.md)
