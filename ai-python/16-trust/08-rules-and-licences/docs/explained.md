# Rules and Licences: the story

**Five ingredients are on the table, and the model could be finished by the evening. Two of them would ruin everything.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Read the label

![no label does not mean that it is free](images/read-the-label.svg)

*no label does not mean that it is free*

If you bake for other people, you read what is on the packets. Does it contain nuts? Is it still good? With models, it is just the same. Every picture, every text, and every finished model has a label, called a licence. Some say: take it, but name me. Some say: take it, but not for business. Some say: do not change it. And training is a change, so it is out. And what if there is no label at all? Many people think that it is free then. It is exactly the other way round. If nothing is written there, nothing has been allowed.

```text
free, name the author       sell: yes  train: yes
free, and it stays free     sell: yes  train: yes
public                      sell: yes  train: yes
not for business            sell: no   train: yes
no changes                  sell: yes  train: no
open model with conditions  sell: yes  train: yes
no label                    sell: no   train: no
```

## Five ingredients

![two of them are enough to stop everything](images/five-ingredients.svg)

*two of them are enough to stop everything*

A small company wants to build a plant doctor. You send a picture of a sick leaf, and it tells you what to do. Five ingredients are on the table. Pictures of leaves from a botanical garden. Letters from customers, who have agreed. A small language model. A book about plants. And thousands of posts from a garden forum. Our program reads the labels, and says no. The book must not be used for business. And the forum has no label, and it contains people who have never been asked. Perhaps somebody wrote there about their illness. Two of the five are enough to stop everything.

```text
leaf pictures, garden forum, plant book, letters from customers, small language model
may it be built and sold? no
  garden forum: contains people who have never been asked
  garden forum: no label, so nothing is allowed. Ask the author.
  plant book: must not be sold
```

## Other ingredients

![before the baking, and not afterwards](images/other-ingredients.svg)

*before the baking, and not afterwards*

Now it is a good thing that they asked before the training. A cook who notices the nuts in time takes other flour. Once they are baked in, nobody can pick them out again. The same goes for a model: what it has learned, it cannot simply forget. So the forum is left out. In place of the book, there is a lexicon by volunteers, which may be sold. Now the program says yes. But it also gives us a list. Name the garden, and the volunteers. Use the letters only for what the people have agreed to. And say that it is a machine.

```text
the forum is left out, and a free lexicon takes the place of the book
may it be built and sold? yes
what still has to be done:
  leaf pictures: name the botanical garden
  letters from customers: use it only for what the people have agreed to, and delete whoever wants to be deleted
  small language model: name a research lab
  plant lexicon: name a group of volunteers
  say that it is a machine
```

## Free means different things

![free, and it has to stay free](images/free-means-different-things.svg)

*free, and it has to stay free*

There is a trap in the word free. Somebody suggests a large open encyclopedia. It is free, everybody knows that! But on its label, it says: whatever you make of it, you have to pass on under the same terms. It is like a recipe that a grandmother gives away. You may have it, but only if you do not keep your own version secret, either. If the company wants to hide how its plant doctor was made, the answer is no. If it opens everything up, the answer is yes. Neither is wrong. But you have to know it before you begin.

```text
with the open encyclopedia, kept secret: no
with the open encyclopedia, open for everybody: yes
```

## The same model, another job

![the more it can do to people, the more it has to prove](images/the-same-model-another-job.svg)

*the more it can do to people, the more it has to prove*

The labels are one half. The other half is what you want to do with it. If the plant doctor gives a wrong tip, a geranium dies. That is sad, but not more. So it is enough to say that a machine is speaking. If the same model were to judge human illnesses, it would be different. Then a person has to decide in the end, every decision is written down, somebody checks whether it is fair, and whoever asks gets an explanation. You know all of that from this chapter. And some things must not be built at all, for example grading people by how they behave.

```text
help desk: talks to people, say that it is a machine
medicine: high, let a person decide in the end, write down every decision, measure whether it is fair, explain it to whoever asks
grading people by their behaviour: forbidden, must not be built
```

## A label of our own

![ten minutes for you, and gold for the next one](images/a-label-of-our-own.svg)

*ten minutes for you, and gold for the next one*

In the end, the plant doctor gets a label, too. What is its name, and what is it made from? Whom do we have to thank? What is it for, and how much care does it need? That takes ten minutes. But for the next person who wants to use it, it is worth gold. They do not have to guess, and they do not have to write to anybody. Do you remember how annoyed we were about the forum without a label? Now it is our turn to do better. If everybody did that, this whole chapter would have been a good deal shorter.

```text
name: plant doctor
made from: leaf pictures, letters from customers, small language model, plant lexicon
thanks to: a group of volunteers, a research lab, the botanical garden
for: help desk
level: talks to people
to be done: 5 things
```

## What to remember

![read, ask, and write a label yourself](images/what-to-remember.svg)

*read, ask, and write a label yourself*

To sum up. Read the labels before you begin, because what has been trained in cannot be taken out again. No label means that nothing is allowed. Free can mean several things. Whoever is in the data should have been asked. The more a program can do to people, the more it has to prove, and some things are not built at all. And give your own model a label. Now you know everything that you need, from the first number to the rules. So let us put it together. In the next chapter, we build a small assistant, entirely from nothing.

```text
leaf pictures, garden forum, plant book, letters from customers, small language model
may it be built and sold? no
  garden forum: contains people who have never been asked
  garden forum: no label, so nothing is allowed. Ask the author.
  plant book: must not be sold
```

## Everything the demo prints

```text
Read the label
  free, name the author       sell: yes  train: yes
  free, and it stays free     sell: yes  train: yes
  public                      sell: yes  train: yes
  not for business            sell: no   train: yes
  no changes                  sell: yes  train: no
  open model with conditions  sell: yes  train: yes
  no label                    sell: no   train: no

Five ingredients
  leaf pictures, garden forum, plant book, letters from customers, small language model
  may it be built and sold? no
    garden forum: contains people who have never been asked
    garden forum: no label, so nothing is allowed. Ask the author.
    plant book: must not be sold

Other ingredients
  the forum is left out, and a free lexicon takes the place of the book
  may it be built and sold? yes
  what still has to be done:
    leaf pictures: name the botanical garden
    letters from customers: use it only for what the people have agreed to, and delete whoever wants to be deleted
    small language model: name a research lab
    plant lexicon: name a group of volunteers
    say that it is a machine

Free means different things
  with the open encyclopedia, kept secret: no
  with the open encyclopedia, open for everybody: yes

The same model, another job
  help desk: talks to people, say that it is a machine
  medicine: high, let a person decide in the end, write down every decision, measure whether it is fair, explain it to whoever asks
  grading people by their behaviour: forbidden, must not be built

A label of our own
  name: plant doctor
  made from: leaf pictures, letters from customers, small language model, plant lexicon
  thanks to: a group of volunteers, a research lab, the botanical garden
  for: help desk
  level: talks to people
  to be done: 5 things
```

[Back to the project](../README.md)
