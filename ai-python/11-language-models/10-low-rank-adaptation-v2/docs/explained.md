# Low-Rank Adaptation with PyTorch: the story

**Three customers want three different models. You need only one, and three small caps.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Three customers

![almost the same is not the same](images/three-customers.svg)

*almost the same is not the same*

A translation office has one very good translator, a small transformer. It turns letters into a secret code, and it is always right. Now three customers come along. Each of them wants almost the same code, but with eight of the twenty letters swapped. With their codes, our translator is right in fewer than six out of ten cases. What now? Three new translators would cost three salaries. And if we retrain the one we have, what happens to our main job? You can probably guess how it goes on.

```text
53,332 weights; 100% right with its own code
with the codes of three customers: 58%, 59%, 59%
the customers have changed 8 of 20 letters each
```

## Rebuild everything

![it has learned the new, and lost the old](images/rebuild-everything.svg)

*it has learned the new, and lost the old*

First, the obvious thing. We train the whole model for Anna, with two hundred examples. That works very well. For Anna, ninety-nine percent are right now. But in its main job, it has fallen from one hundred percent to fifty-eight. It has learned the new, and lost the old. This is so common with neural networks that it has a name of its own: catastrophic forgetting. So we would have to keep a complete copy for every customer. With a large model, that would be many gigabytes each time.

```text
all weights learn from 200 examples: 99% right for the customer, and in the main job 58%
```

## A cap for each customer

![as good as a complete rebuild](images/a-cap-for-each-customer.svg)

*as good as a complete rebuild*

Now with caps. We freeze the whole model, so nothing in it can change. On four of its layers, we put holders, and on these, small add-ons can be hung. A cap has about three and a half thousand weights, while the model has fifty-three thousand. For each customer, we train only their cap, with the same two hundred examples. And the result? Ninety-nine percent for Anna, one hundred for Bruno, ninety-nine for Carla. That is just as good as with a complete rebuild. And the model itself has not noticed anything at all.

```text
anna   3,584 weights learn: 99% right
bruno  3,584 weights learn: 100% right
carla  3,584 weights learn: 99% right
```

## Change caps

![the right cap for each job](images/change-caps.svg)

*the right cap for each job*

Now the model works for everybody. A letter for Bruno comes in, so on with Bruno's cap. Then one for the main job: off with the cap, and it is right one hundred percent, as if nothing had ever happened. Changing takes no time at all, because only one name is different. But you have to be careful. If the model wears Anna's cap and translates for Bruno, only a third is right. That is even worse than with no cap at all. So whoever has many caps should label them well.

```text
no cap code 0: 100%, code 1:  58%, code 2:  59%, code 3:  59%
anna   code 0:  58%, code 1:  99%, code 2:  33%, code 3:  33%
bruno  code 0:  58%, code 1:  33%, code 2: 100%, code 3:  29%
carla  code 0:  59%, code 1:  34%, code 2:  29%, code 3:  99%
```

## How much room does it take?

![as small as a few photos](images/how-much-room-does-it-take.svg)

*as small as a few photos*

And how much room do we need? Three complete models would have one hundred and sixty thousand weights. One model with three caps has only sixty-four thousand. With large models, the difference is huge. A model with seven billion weights takes up fourteen thousand megabytes. A cap for it has about thirty, so no more than a few photos. You could send it by mail. That is why there are thousands of such caps on the internet, for all kinds of tasks and styles. One model for everybody, and a cap for each taste.

```text
three whole models 159,996 weights; one model and three caps 64,084
for a model with 7 billion weights: 14,000 MB, and a cap about 30 MB
```

## What to remember

![one head, and many caps](images/what-to-remember.svg)

*one head, and many caps*

To sum up. If you retrain a whole model, it learns the new, and forgets the old. With small caps, the model stays as it is. For each task, only a few weights learn, and that is just as good. You can change caps in a moment, and they take up hardly any room. But a cap fits only the model for which it was made, and only the right one helps. So a model can now answer, and fit in with different customers. But which answers do people really like? You have to ask them, and that is what happens next.

```text
no cap code 0: 100%, code 1:  58%, code 2:  59%, code 3:  59%
anna   code 0:  58%, code 1:  99%, code 2:  33%, code 3:  33%
bruno  code 0:  58%, code 1:  33%, code 2: 100%, code 3:  29%
carla  code 0:  59%, code 1:  34%, code 2:  29%, code 3:  99%
```

## Everything the demo prints

```text
The main job
  53,332 weights; 100% right with its own code
  with the codes of three customers: 58%, 59%, 59%
  the customers have changed 8 of 20 letters each

Rebuild everything
  all weights learn from 200 examples: 99% right for the customer, and in the main job 58%

A cap for each customer
  anna   3,584 weights learn: 99% right
  bruno  3,584 weights learn: 100% right
  carla  3,584 weights learn: 99% right

Change caps
  no cap code 0: 100%, code 1:  58%, code 2:  59%, code 3:  59%
  anna   code 0:  58%, code 1:  99%, code 2:  33%, code 3:  33%
  bruno  code 0:  58%, code 1:  33%, code 2: 100%, code 3:  29%
  carla  code 0:  59%, code 1:  34%, code 2:  29%, code 3:  99%

How much room
  three whole models 159,996 weights; one model and three caps 64,084
  for a model with 7 billion weights: 14,000 MB, and a cap about 30 MB
```

[Back to the project](../README.md)
