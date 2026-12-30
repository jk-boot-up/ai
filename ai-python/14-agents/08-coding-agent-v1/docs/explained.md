# The Coding Agent: the story

**A mechanic who understands nothing turns one screw after the other. And repairs four out of five programs, because the tests tell the truth.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A broken program

![a single wrong sign](images/a-broken-program.svg)

*a single wrong sign*

Here is a small program that is supposed to find the largest number. It takes the first one, and goes through all the others. If one is smaller than the best so far, it becomes the new best. Did you notice something? Smaller! It should be larger. One single wrong sign, and the program does the exact opposite. People make such mistakes every day, and then they stare at the lines for half an hour. Our mechanic cannot do that. It does not know what a program is for. It cannot even read. But it has one thing that is worth more than any knowledge.

```text
def largest(numbers):
    best = numbers[0]
    for n in numbers:
        if n < best:
            best = n
    return best
```

## The tests complain

![they do not say where, but they say whether](images/the-tests-complain.svg)

*they do not say where, but they say whether*

It has tests. A test is a small question to which we already know the answer. What is the largest of three, nine and four? It should be nine, and the program says three. What is the largest of minus three and minus one? It should be minus one, and it says minus three. The third question has only one number, and there it is right by accident. So the tests do not say where the mistake is. But they say very clearly that something is wrong. And above all, they will tell us immediately when it is right. That is all that our mechanic needs.

```text
largest([3, 9, 4]) gives 3, but should give 9
largest([-3, -1]) gives -3, but should give -1
```

## Try, and test again

![change, test, and look at the result](images/try-and-test-again.svg)

*change, test, and look at the result*

Now the mechanic gets going. It turns one screw, and only one: a sign becomes another sign, or a number becomes larger or smaller by one. Then it runs all the tests. Still broken? Screw back, next one. At the fourth attempt, smaller turns into larger, and suddenly all the tests are satisfied. Done! The mechanic has no idea what it has just repaired. It only knows that nobody is complaining any more. That is the core of every agent that writes programs: change something, test it, look at the result, and again from the start.

```text
after 4 attempts, all tests pass
line 4: n < best becomes n > best
```

## Five patients

![repairing is possible, inventing is not](images/five-patients.svg)

*repairing is possible, inventing is not*

Five programs are in the waiting room. The average was wrong because it began with one instead of zero. One attempt was enough. The shipping costs had a mistake at the limit of fifty euros: three attempts. For the countdown, a single screw was not enough. Two had to be turned at the same time, and that took thirty. And the initials? There, a whole piece of the program is missing. The mechanic tries everything, and gives up honestly. By turning screws, you can repair something, but you cannot invent anything. For that, somebody has to understand what is wanted.

```text
largest       4 attempts: line 4: n < best becomes n > best
average       1 attempts: line 2: 1 becomes 0
shipping      3 attempts: line 2: euros > 50 becomes euros >= 50
countdown    30 attempts: line 3: n > 1 becomes n >= 1; then line 3: 1 becomes 0
initials      5 attempts: not repaired
```

## Too few tests

![the only test is happy, and the customers are not](images/too-few-tests.svg)

*the only test is happy, and the customers are not*

And now for the most important lesson. We take away all the tests for the shipping costs, except for one: with fifty euros, it is free. The mechanic finds a solution very quickly. It turns the sign round, so that from now on, it is free up to fifty euros. The only test is happy! But whoever orders for forty-nine euros now pays nothing, and whoever orders for eighty pays five. That is nonsense. It was not the mechanic's fault. It did exactly what was demanded, and not a bit more. An agent is only as good as the tests that it is given. So write them for the edges as well.

```text
with a single test, shipping(50) gives 0: line 2: euros > 50 becomes euros <= 50
this one test passes: True
but: shipping(49) gives 0, but should give 5
```

## What to remember

![good tests are worth more than a clever agent](images/what-to-remember.svg)

*good tests are worth more than a clever agent*

To sum up. An agent that repairs programs needs three things: a way to change something, tests that tell the truth, and a loop. It is so successful there because the answer comes at once, and is clear. It does what the tests demand, and not what you had in mind. So good tests are more valuable than a clever agent. Give strange programs a limit, and do not let anybody change the tests. Our mechanic turns screws blindly. How far would we get with somebody who can read the complaint, and understand it? We will hand the workshop over to a language model.

```text
after 4 attempts, all tests pass
line 4: n < best becomes n > best
```

## Everything the demo prints

```text
A broken program
  def largest(numbers):
      best = numbers[0]
      for n in numbers:
          if n < best:
              best = n
      return best

The tests complain
  largest([3, 9, 4]) gives 3, but should give 9
  largest([-3, -1]) gives -3, but should give -1

Try, and test again
  after 4 attempts, all tests pass
  line 4: n < best becomes n > best

Five patients
  largest       4 attempts: line 4: n < best becomes n > best
  average       1 attempts: line 2: 1 becomes 0
  shipping      3 attempts: line 2: euros > 50 becomes euros >= 50
  countdown    30 attempts: line 3: n > 1 becomes n >= 1; then line 3: 1 becomes 0
  initials      5 attempts: not repaired

Too few tests
  with a single test, shipping(50) gives 0: line 2: euros > 50 becomes euros <= 50
  this one test passes: True
  but: shipping(49) gives 0, but should give 5
```

[Back to the project](../README.md)
