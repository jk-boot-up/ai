# The Coding Agent: the story

**It reads what the test says, understands it, and writes the program again. That works for four of six patients. With the others, it goes round in circles.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Six patients

![turning screws is not enough here](images/six-patients.svg)

*turning screws is not enough here*

There are six small programs in the workshop. One is supposed to find the largest number, but with negative numbers, it says zero. One only gives the first letter of a name, instead of both initials. One believes that the year nineteen hundred was a leap year. A clock turns a hundred and twenty-five minutes into nonsense. A list loses its order. And a price forgets the discount. By turning screws, you cannot repair most of these. Somebody has to understand what is wanted. For each program, there are tests, and each of them complains about something quite specific.

```text
largest  1 of 2 tests fail, for example: largest([-3, -1]) == -1 failed, it gave 0
initials 1 of 2 tests fail, for example: initials('Ada Byron') == 'AB' failed, it gave 'A'
is_leap  1 of 4 tests fail, for example: is_leap(1900) is False failed, it gave True
clock    3 of 3 tests fail, for example: clock(125) == '2:05' failed, it gave '2.0833333333333335:5'
unique   1 of 2 tests fail, for example: unique([3, 1, 3, 2, 1]) == [3, 1, 2] failed, it gave [1, 2, 3]
price    2 of 4 tests fail, for example: price(5) == 40 failed, it gave 50
```

## Read, repair, test

![it understood the complaint](images/read-repair-test.svg)

*it understood the complaint*

We hand the first one to a language model, together with the complaint: the largest of minus three and minus one should be minus one, but it was zero. The model writes the whole function again. And look, it now begins with minus infinity in place of zero. Of course! Every number is larger than that, even a negative one. Our blind mechanic could never have thought of it. We cut the program out of the answer, run the tests, and all of them are satisfied. One attempt. But we did not just believe the model. We tested it. That is the difference.

```text
def largest(numbers):
    best = -float('inf')
    for n in numbers:
        if n > best:
            best = n
    return best
-> all tests pass
```

## Try again

![the same answer, only once again](images/try-again.svg)

*the same answer, only once again*

And the others? The leap year and the price: right at the first attempt. With the list, it did not change anything the first time. After the second complaint, it wrote something new, and then it was right. So four of six are healthy. But with the clock, it gets stuck. It says two, colon, five, and it should be two, colon, zero five. The missing zero is right there in the complaint. The model reads it, and writes exactly the same program again. And again. It is going round in circles, like somebody who only talks louder when they are not understood.

```text
largest  repaired, 1 attempt
initials not repaired, 4 attempts
is_leap  repaired, 1 attempt
clock    not repaired, 4 attempts
unique   repaired, 2 attempts
price    repaired, 1 attempt
```

## What the complaint is worth

![trying more often is not enough](images/what-the-complaint-is-worth.svg)

*trying more often is not enough*

What is a good complaint worth? We try it once without. Instead of the test, the model only hears: something is wrong with it. After the first attempt, three are healthy. And after four attempts, it is still three. It does not get any further, because it does not know what is wrong. With the real complaint, it goes up to four after the second attempt. That is only one more, but it shows where progress comes from. Not from trying more often, but from learning something each time. If you tell somebody ten times, that is wrong, you have still not helped them.

```text
at most 1 attempts: with the complaint of the tests 3 of 6, only told that it is wrong 3 of 6
at most 2 attempts: with the complaint of the tests 4 of 6, only told that it is wrong 3 of 6
at most 4 attempts: with the complaint of the tests 4 of 6, only told that it is wrong 3 of 6
```

## In a room of its own

![never loose in the living room](images/in-a-room-of-its-own.svg)

*never loose in the living room*

One more thing. We run programs here that nobody has read. What if one of them never ends? Or deletes something? So each one gets a room of its own: a separate program, in an empty folder, and after five seconds, it is over. If it goes round in circles, we only say, it never ends. If it breaks, we catch the reason, and that goes back to the model as a complaint. For our small patients, that is enough. If you run programs by strangers, you need thicker walls, a whole computer inside the computer. Never let such an agent loose in the living room unprotected.

```text
a program that never ends: it never ends
a program that breaks: f() == 1 broke: ZeroDivisionError division by zero
```

## What to remember

![the tests have the last word, and not the model](images/what-to-remember.svg)

*the tests have the last word, and not the model*

To sum up. A language model can read a complaint, understand it, and write something new. That is much more than turning screws. But the loop is the same, and the tests have the last word, not the model. Show it exactly what came out, and what should have. Stop when it repeats itself. Give each program a room of its own, with a time limit. And let a person read the change in the end. All this works because programs are made of text. But many things in this world do not have a text, but windows, fields and buttons. Can an agent work with those, too?

```text
at most 1 attempts: with the complaint of the tests 3 of 6, only told that it is wrong 3 of 6
at most 2 attempts: with the complaint of the tests 4 of 6, only told that it is wrong 3 of 6
at most 4 attempts: with the complaint of the tests 4 of 6, only told that it is wrong 3 of 6
```

## Everything the demo prints

```text
Six patients
  largest  1 of 2 tests fail, for example: largest([-3, -1]) == -1 failed, it gave 0
  initials 1 of 2 tests fail, for example: initials('Ada Byron') == 'AB' failed, it gave 'A'
  is_leap  1 of 4 tests fail, for example: is_leap(1900) is False failed, it gave True
  clock    3 of 3 tests fail, for example: clock(125) == '2:05' failed, it gave '2.0833333333333335:5'
  unique   1 of 2 tests fail, for example: unique([3, 1, 3, 2, 1]) == [3, 1, 2] failed, it gave [1, 2, 3]
  price    2 of 4 tests fail, for example: price(5) == 40 failed, it gave 50

Read, repair, test
  def largest(numbers):
      best = -float('inf')
      for n in numbers:
          if n > best:
              best = n
      return best
  -> all tests pass

Try again
  largest  repaired, 1 attempt
  initials not repaired, 4 attempts
  is_leap  repaired, 1 attempt
  clock    not repaired, 4 attempts
  unique   repaired, 2 attempts
  price    repaired, 1 attempt

What the complaint is worth
  at most 1 attempts: with the complaint of the tests 3 of 6, only told that it is wrong 3 of 6
  at most 2 attempts: with the complaint of the tests 4 of 6, only told that it is wrong 3 of 6
  at most 4 attempts: with the complaint of the tests 4 of 6, only told that it is wrong 3 of 6

In a room of its own
  a program that never ends: it never ends
  a program that breaks: f() == 1 broke: ZeroDivisionError division by zero
```

[Back to the project](../README.md)
