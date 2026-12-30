# Experiment Tracking: the story

**Yesterday, the model was better than ever. Today, nobody knows which settings it had. A notebook would have helped, one that writes by itself.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Which settings were that?

![the best cake, and no recipe](images/which-settings-were-that.svg)

*the best cake, and no recipe*

You bake a cake, and it is the best one of your life. Everybody wants the recipe. But how much sugar did you use? You have tried so many things today. That is just what happens when training models. Ours is to guess how much ice cream is sold when it gets warm. In one afternoon, we make forty attempts, each with different settings. One of them is off by only about seven. Wonderful! But which one was it? If you only remember that it was some time after coffee, then the best result of the day is lost.

```text
40 attempts in one afternoon, and one of them was only 7.16 off
```

## It writes by itself

![one line for every attempt, good or bad](images/it-writes-by-itself.svg)

*one line for every attempt, good or bad*

So we need a notebook. But if you have to fill it in yourself, you will forget it, at the latest when things get exciting. That is why the program writes. Each time it trains, it adds one line to a simple file: the settings, a fingerprint of the data, and the result. It also notes the start number for chance, which we call the seed. Lines are only ever added, and never changed. Bad attempts are written down, too. That is not embarrassing. Later, you will be glad to know what does not work.

```text
{"run": 1, "settings": {"bends": 1, "calm": 0.001, "seed": 0}, "data": "6503f309", "off": 12.813547389338998}
```

## Ask the notebook

![the notebook knows the best ones](images/ask-the-notebook.svg)

*the notebook knows the best ones*

Now we can simply ask. Which attempts were the best? Run twenty-four was off by seven point one six. In second place comes run thirty-four, with seven point three two. And what is the difference between the two? The notebook compares the settings, and says: only the bends, that is, how winding the curve may be. Everything else was the same. Such a question would be very hard to answer from memory. And your colleagues can ask as well. They do not have to try again what you already tried last week.

```text
run 24: 7.16 off, bends 5, calm 0.001, seed 3
run 34: 7.32 off, bends 12, calm 0.001, seed 3
run 14: 7.69 off, bends 3, calm 0.001, seed 3
the first two differ in: bends
```

## Do it again

![one number, and a new fingerprint](images/do-it-again.svg)

*one number, and a new fingerprint*

Now for the test. We take the settings from the notebook, and train again. Seven point one six, exactly as before, down to the last digit. That works because the seed was written down as well. Then something happens that happens in every company. Somebody corrects one single number in the data, and tells nobody. We train again with the same settings, and suddenly it is off by sixteen. Without the notebook, you would search for the mistake for days. But the fingerprint of the data is completely different. So you know at once: it was not the program. It was the data.

```text
the same data: yes, off by 7.16, exactly as before: yes
somebody corrected one number: 6503f309 is now db9be6d8
the same data: no, off by 16.59
```

## Skill or luck?

![three of them are practically equal](images/skill-or-luck.svg)

*three of them are practically equal*

Something is odd. The three best attempts all have the same seed. It decides which days are used for checking, and with this one, the days happened to be easy. So was it skill, or luck? Because everything has been written down, we can find out. We take the average for each setting. One bend is clearly worse than the others. But three, five and twelve bends are almost the same, and between the best and the worst attempt with the same setting, there is much more of a difference. So the winner was mostly lucky. A single good result is not yet a discovery.

```text
bends   on average   best    worst
    1        12.58   11.28   13.96
    3         9.59    7.69   11.50
    5         9.21    7.16   11.07
   12         9.50    7.32   11.36
```

## What to remember

![write everything down, always](images/what-to-remember.svg)

*write everything down, always*

To sum up. Write down every attempt: settings, seed, data and result. Let the program do it, because people forget. Then you can find the best one, repeat it exactly, and see what has changed. Look at averages, and not only at the winner, because luck is always involved. Our notebook is one small file, and for a single person, that is enough. If a whole team is working, you want a page with charts, which everybody can open. There are finished tools for that, and we will use one of them in the next version.

```text
{"run": 1, "settings": {"bends": 1, "calm": 0.001, "seed": 0}, "data": "6503f309", "off": 12.813547389338998}
```

## Everything the demo prints

```text
Which settings were that
  40 attempts in one afternoon, and one of them was only 7.16 off

The notebook writes by itself
  {"run": 1, "settings": {"bends": 1, "calm": 0.001, "seed": 0}, "data": "6503f309", "off": 12.813547389338998}

Ask the notebook
  run 24: 7.16 off, bends 5, calm 0.001, seed 3
  run 34: 7.32 off, bends 12, calm 0.001, seed 3
  run 14: 7.69 off, bends 3, calm 0.001, seed 3
  the first two differ in: bends

Do it again
  the same data: yes, off by 7.16, exactly as before: yes
  somebody corrected one number: 6503f309 is now db9be6d8
  the same data: no, off by 16.59

Skill or luck
  bends   on average   best    worst
      1        12.58   11.28   13.96
      3         9.59    7.69   11.50
      5         9.21    7.16   11.07
     12         9.50    7.32   11.36
```

[Back to the project](../README.md)
