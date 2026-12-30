# Running an Open Model: the story

**A language model on your own computer, without the internet, and nobody listens in. But will it fit? You can work that out before you download anything.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A file full of numbers

![fewer digits, and a smaller file](images/a-file-full-of-numbers.svg)

*fewer digits, and a smaller file*

You want to ask a language model something very personal, and you do not want anybody to read it. So the model should live on your own computer. Is that possible? Yes, because many models are free to download. And what do you get? Just one large file, full of numbers, which we call weights. A middle-sized model has eight billion of them. As they were trained, they need sixteen gigabytes. But if we keep each number with fewer digits, it is only four and a half. It is like a photo that has been made smaller. You lose a little, but you hardly notice it.

```text
the middle model, as trained  16.0 GB
the middle model, half         8.0 GB
the middle model, packed       4.5 GB
```

## Will the piano fit in the lift?

![measure first, and then carry](images/will-the-piano-fit-in-the-lift.svg)

*measure first, and then carry*

Before you buy a piano, you measure the lift. We do that with the model, too. A laptop with eight gigabytes does not have eight gigabytes to spare. The system, the browser and other programs already take about five. So three are left. The small model needs less than two, and it fits. The middle one needs more than five, so it does not. With sixteen gigabytes, the middle one fits as well. For the large one, you need a good graphics card, and for the very large one, a workstation. You can work all this out in advance, and save yourself a long download.

```text
needs                           tiny       small      middle       large  very large
GB                               1.1         1.7         5.3        19.3        41.0
laptop, 8 GB                     yes         yes          no          no          no
laptop, 16 GB                    yes         yes         yes          no          no
graphics card, 24 GB             yes         yes         yes         yes          no
workstation, 64 GB               yes         yes         yes         yes         yes
```

## The conversation needs room, too

![the notes can outgrow the model](images/the-conversation-needs-room-too.svg)

*the notes can outgrow the model*

The file fits, and still, after an hour, the computer gets slow. Why? The model takes notes. For each piece of a word that has been said, it keeps numbers in every one of its layers, so that it does not have to think everything through again. With a short chat, that is a tenth of a gigabyte. With ten thousand pieces, about as many as in a long article, it is more than one. And with a whole book, it would be more than eleven, much more than the model itself! So at home, keep your conversations short, and begin a new one now and then.

```text
  1,000 word pieces with the small model:  0.1 GB
 10,000 word pieces with the small model:  1.1 GB
100,000 word pieces with the small model: 11.5 GB
```

## How fast can it be?

![what does not fit makes everything crawl](images/how-fast-can-it-be.svg)

*what does not fit makes everything crawl*

For every single piece of a word, the computer has to read all the weights once. So what counts is not how fast it calculates, but how fast it can read. We divide one by the other. Our laptop can write at most one hundred and five pieces a second with the small model. That is faster than you can read. In practice, it will be less. And if we try the middle model anyway? Then a part of it does not fit into the memory, and has to come from the slow disk, every time. Now it is less than one piece a second. It would not break, but you would fall asleep over it.

```text
laptop, 8 GB, small model: at most 105 word pieces a second
laptop, 8 GB, middle model: at most 0.8, because a part of it has to come from the disk
graphics card, 24 GB, middle model: at most 200
```

## How do you talk to it?

![like a play, and now it is its turn](images/how-do-you-talk-to-it.svg)

*like a play, and now it is its turn*

Now the model is there, and you want to say something. But remember that it can only do one thing, and that is to continue a text. So how does it know that you have asked a question? Your conversation is written down as one long text, a bit like a play. There is a sign for the rules, then a sign for you, with your question. And at the very end stands the sign for the assistant, with nothing after it. The model sees that it is the assistant's turn, and goes on writing. Usually, a program puts in these signs for you. If they are wrong, it gets confused.

```text
<system>be brief</system><user>why is the sky blue</user><assistant>
```

## What you need

![you do not need a lorry to fetch bread](images/what-you-need.svg)

*you do not need a lorry to fetch bread*

So which model suits you? With eight gigabytes, take a small one. It can put texts into other words, sort things, and answer simple questions. But it knows less, and makes more mistakes. With sixteen gigabytes, a middle one runs, and that is a clear step up. With a graphics card, you can use a large one. The very best models do not fit into any home at all. They need many graphics chips in a data centre. That is not a failure. You do not need a lorry to fetch bread. Try the small one first, with your own questions, and only then think about buying something.

```text
laptop, 8 GB             up to: small
laptop, 16 GB            up to: middle
graphics card, 24 GB     up to: large
workstation, 64 GB       up to: very large
```

## What to remember

![work it out before you download](images/what-to-remember.svg)

*work it out before you download*

To sum up. An open model is a file full of numbers, and it can run at home, without the internet. Work out first whether it fits. Count the packed weights, the notes about the conversation, and everything else that is running. The speed depends on how fast the memory can be read. If a part of the model has to come from the disk, it crawls. And the conversation is written like a play, in which the assistant has the next line. So far, we have packed the weights without asking what gets lost. How that packing works is worth a closer look.

```text
needs                           tiny       small      middle       large  very large
GB                               1.1         1.7         5.3        19.3        41.0
laptop, 8 GB                     yes         yes          no          no          no
laptop, 16 GB                    yes         yes         yes          no          no
graphics card, 24 GB             yes         yes         yes         yes          no
workstation, 64 GB               yes         yes         yes         yes         yes
```

## Everything the demo prints

```text
A file full of numbers
  the middle model, as trained  16.0 GB
  the middle model, half         8.0 GB
  the middle model, packed       4.5 GB

Does it fit
  needs                           tiny       small      middle       large  very large
  GB                               1.1         1.7         5.3        19.3        41.0
  laptop, 8 GB                     yes         yes          no          no          no
  laptop, 16 GB                    yes         yes         yes          no          no
  graphics card, 24 GB             yes         yes         yes         yes          no
  workstation, 64 GB               yes         yes         yes         yes         yes

The conversation needs room, too
    1,000 word pieces with the small model:  0.1 GB
   10,000 word pieces with the small model:  1.1 GB
  100,000 word pieces with the small model: 11.5 GB

How fast can it be
  laptop, 8 GB, small model: at most 105 word pieces a second
  laptop, 8 GB, middle model: at most 0.8, because a part of it has to come from the disk
  graphics card, 24 GB, middle model: at most 200

How it is spoken to
  <system>be brief</system><user>why is the sky blue</user><assistant>

What you need
  laptop, 8 GB             up to: small
  laptop, 16 GB            up to: middle
  graphics card, 24 GB     up to: large
  workstation, 64 GB       up to: very large
```

[Back to the project](../README.md)
