# Probability: the story

**A good test says that you are ill. How sure is that? Most people, and many doctors, guess wrong.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The test says yes

![three facts about the test](images/the-test-says-yes.svg)

*three facts about the test*

You take a medical test, only to be safe. The letter comes, and the test is positive. You read that the test is good: it finds ninety of every hundred ill people. So are you ill with a chance of ninety percent? Stop, and guess before you go on. You need two more facts. The illness is rare. Only one person in a hundred has it. And the test is sometimes wrong with healthy people. It alarms nine of every hundred for nothing. Now, how likely is it that you are ill? Most people say about ninety percent. Let us count.

```text
the illness: 1% of all people have it
the test finds 90% of the ill people
it also alarms 9% of the healthy people, for nothing
```

## Count a thousand people

![four groups, and everybody is in one of them](images/count-a-thousand-people.svg)

*four groups, and everybody is in one of them*

Percentages confuse the mind, but people are easy to count. Imagine a thousand people in a hall, and all of them take the test. One in a hundred is ill, so there are ten ill people. The test finds nine of them, and misses one. Now to the other nine hundred and ninety. They are healthy. But the test alarms nine of every hundred for nothing, and that makes eighty-nine people. All the others, about nine hundred, get a calm answer. So everybody in the hall belongs to one of four groups. Every yes or no question in this course has these same four groups.

```text
ill and found           9
ill and missed          1
healthy but alarmed    89
healthy and calm      901
```

## Who got a letter like yours?

![9 of 98, so about 9 percent](images/who-got-a-letter-like-yours.svg)

*9 of 98, so about 9 percent*

Now ask everybody with a positive test to stand up. Nine ill people stand up, and eighty-nine healthy ones. That is ninety-eight people. You are one of them, but which one? Only nine of the ninety-eight are ill. So your chance is nine percent, not ninety! The test is not bad. The illness is so rare that the few false alarms among very many healthy people are far more than the few who are really ill. This way of thinking is called the rule of Bayes. Of all cases that look like mine, how many are really it?

```text
positive tests: 9 ill and 89 healthy, together 98
the chance to be ill after a positive test: 9%
```

## Do not believe it? Try it out

![play it many times, and count](images/do-not-believe-it-try-it-out.svg)

*play it many times, and count*

If you do not trust the calculation, let the computer play it. We make up people, one after another. For each one, we throw dice: is this person ill? Is the test positive? At the end we count. With only a hundred people the answer is far off, because there is perhaps one ill person among them, or none. With ten thousand it comes close. With two hundred thousand it is almost exactly nine percent. Remember this trick for life. When you do not know the right formula, you can often simply play it many times, and count.

```text
    100 made-up people: 0.0% of the positive ones are ill
 10,000 made-up people: 8.1% of the positive ones are ill
200,000 made-up people: 9.2% of the positive ones are ill
worked out: 9.2%
```

## New knowledge changes the chance

![one belief, changed twice](images/new-knowledge-changes-the-chance.svg)

*one belief, changed twice*

So was the test useless? Not at all. Before the test, your chance was one percent. After it, it is nine percent, nine times as much. Now you take another test, of a different kind, and it is positive too. We do the same calculation again, but this time we start with nine percent in place of one. And the answer is about fifty percent. Do you see how it works? You have a belief, you see something new, and you change the belief by just the right amount. Not too little, and not too much. That is what reasoning with uncertain facts means.

```text
before any test:              1%
after a positive test:        9%
after another positive test:  50%
```

## The same test, other people

![what a positive test means](images/the-same-test-other-people.svg)

*what a positive test means*

The same test can mean very different things. If the illness is even rarer, one in a thousand, then a positive test means only one percent. But in a hospital, where one of three patients with these signs is ill, the same positive answer means eighty-three percent. The test did not change. What we knew before did. So whenever a program says that it is right in ninety percent of all cases, ask back: how common is the thing that you are looking for?

```text
rare, 1 in 1,000       a positive test means 1%
usual, 1 in 100        a positive test means 9%
in a hospital, 1 in 3  a positive test means 83%
```

## What to remember

![imagine a thousand people, and count](images/what-to-remember.svg)

*imagine a thousand people, and count*

To sum up. A probability is a number for how sure we are. When percentages confuse you, imagine a thousand people, and count them. There are always four groups: found, missed, false alarm, and calm. Finding ninety percent of the ill does not mean that ninety percent of the alarms are right. How common something is matters just as much as how good the test is. And when you learn something new, start from what you believed before, and change it.

```text
positive tests: 9 ill and 89 healthy, together 98
the chance to be ill after a positive test: 9%
```

## Everything the demo prints

```text
A test with a good name
  the illness: 1% of all people have it
  the test finds 90% of the ill people
  it also alarms 9% of the healthy people, for nothing

Counting a thousand people
  ill and found           9
  ill and missed          1
  healthy but alarmed    89
  healthy and calm      901

How many of the positive ones are ill
  positive tests: 9 ill and 89 healthy, together 98
  the chance to be ill after a positive test: 9%

Trying it out
      100 made-up people: 0.0% of the positive ones are ill
   10,000 made-up people: 8.1% of the positive ones are ill
  200,000 made-up people: 9.2% of the positive ones are ill
  worked out: 9.2%

New knowledge changes the chance
  before any test:              1%
  after a positive test:        9%
  after another positive test:  50%

The same test, other people
  rare, 1 in 1,000       a positive test means 1%
  usual, 1 in 100        a positive test means 9%
  in a hospital, 1 in 3  a positive test means 83%
```

[Back to the project](../README.md)
