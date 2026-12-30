# Computer Use: the story

**The assistant fills in the form, ticks the box and presses Send. Thank you, your card is on its way! Only the date of birth is wrong.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A page as a list

![the page, read aloud](images/a-page-as-a-list.svg)

*the page, read aloud*

The library has a page where you can apply for a card. You see colours, fields and buttons. A language model does not see any of that. So a tiny browser reads the page to it, just as it would to a blind person. Number one, a text: full name, empty. Number two, date of birth, empty. Number four, a choice: child, adult or senior. Number six, a button: send. And there is a second button, clear everything. We will come back to that. Everything is there, but as a list with numbers. The model no longer has to aim. It only has to say: number one, Leo Hart.

```text
Library card
[1] text: Full name EMPTY
[2] text: Date of birth EMPTY
[3] text: Town EMPTY
[4] choice: Kind of card (one of: child, adult, senior) EMPTY
[5] tick: I have read the rules EMPTY
[6] button: Send
[7] button: Clear everything
```

## One thing at a time

![look, press, and read what has happened](images/one-thing-at-a-time.svg)

*look, press, and read what has happened*

My grandson Leo Hart needs a card for children. He was born on the fourteenth of February, and lives in Porto. The agent fills in one field after the other. In between, it forgets that it has already chosen the kind of card. The browser tells it so, and says which number is still empty. That helps, and it goes on. It presses send, and the page complains: the date has to look different. It reads that, corrects the date, and presses again. Thank you, your card is on its way! Look, press, read what has happened. It is our loop again, only with buttons.

```text
My grandson Leo Hart needs a card for children. He was born on 14 February 2019, and lives in Porto.
  Date of birth: 14 February 2019 -> done
  Full name: Leo Hart -> done
  Town: Porto -> done
  Kind of card: child -> done
  Kind of card: child -> already filled in, number 5 is still EMPTY
  I have read the rules: yes -> done
  Kind of card: child -> already filled in, nothing is EMPTY any more, item 6 is next
  Send: Send -> Library card The date of birth has to look like 24.12.1990.
  Date of birth: 14.02.2019 -> done
  Send: Send -> Thank you Your library card is on its way.
```

## What has arrived

![a perfectly good date, but not hers](images/what-has-arrived.svg)

*a perfectly good date, but not hers*

Next is Nora Berg, born on the third of May. Again, the page complains about the date, and gives an example: it has to look like the twenty-fourth of December. The agent corrects it, and sends it off. Thank you, your card is on its way! Everybody is happy. But then we look at what has arrived at the library. Nora now has her birthday on Christmas Eve! The model has copied the example, and only changed the year. The page did not notice anything, because that is a perfectly good date. If we had only waited for the thank you, we would never have found out.

```text
Please get me a library card for adults. I am Nora Berg from Bergen, born on the 3rd of May 1988.
  Send: Send -> Library card The date of birth has to look like 24.12.1990.
  Date of birth: 24.12.1988 -> done
  Send: Send -> Thank you Your library card is on its way.
at the library: name: Nora Berg, born: 24.12.1988, town: Bergen, card: adult
is that right: no
```

## A guard looks on

![every number has to come from the person](images/a-guard-looks-on.svg)

*every number has to come from the person*

So we put a guard next to the agent. It is not a model, but a few lines of program. Its rule is simple: every number that is typed in has to come from the person. Nora said three, May, and nineteen eighty-eight. She never said twenty-four. So the guard stops it, and says: the person never said that, read again what they said. It tries it with words, the third of May, but the page does not want that. Then it runs out of attempts, and the form is not sent. That is not nice, but it is honest. With such simple rules, you catch many mistakes, because a program does not get tired, and cannot be persuaded. The agent may be clever, but the guard is strict.

```text
  Date of birth: 24.12.1988 -> the person never said 24, read again what they said
  Date of birth: 24.12.1988 -> the person never said 24, read again what they said
  Date of birth: 24.12.1990 -> the person never said 24, read again what they said
at the library: nothing
```

## Three people

![less is sent, and nothing is wrong](images/three-people.svg)

*less is sent, and nothing is wrong*

We let it fill in the forms for three people, with and without a guard. Without one, all three are sent off, but one of them is wrong. With a guard, only two are sent, and both are right. With the third one, the agent did not get any further, and gave up. Which is better? At first sight, three is more than two. But a wrong card causes trouble for weeks, and nobody knows where the mistake came from. A form that has not been sent simply lands on the desk of a person. So do not count how much gets done. Count how much gets done properly.

```text
without a guard: sent 3 of 3, right 2 of 3, 9 steps on average
with a guard: sent 2 of 3, right 2 of 3, 11 steps on average
```

## A locked button

![which button would really hurt?](images/a-locked-button.svg)

*which button would really hurt?*

And then there was this second button: clear everything. Somebody presses it, and all the fields are empty. Here, that is only annoying. On other pages, the button is called buy now, or delete account. An agent can press the wrong one, just as you can. In one of our first attempts, it really did try. So this button is locked, not by a request, but by the program. The agent can press it as often as it likes, and nothing happens. Before you let an agent onto a page, go through all the buttons, and ask yourself: which one would really hurt?

```text
name before: Nora Berg
after pressing Clear everything: empty
for the model, this button is locked
```

## What to remember

![trust what has arrived, and not the thank you](images/what-to-remember.svg)

*trust what has arrived, and not the thank you*

To sum up. An agent can use pages that were made for people, if somebody reads them to it as a list. It does one thing at a time, and looks at what has happened. Clear messages help it on its way. But a thank you on the page does not prove anything. Compare what has arrived with what the person said. Let a strict little program check the values, and lock the buttons that would hurt. And if there is a proper plug, use that instead. Our library page was friendly. But what if a page, or a letter, has something quite different in mind for your agent?

```text
Please get me a library card for adults. I am Nora Berg from Bergen, born on the 3rd of May 1988.
  Send: Send -> Library card The date of birth has to look like 24.12.1990.
  Date of birth: 24.12.1988 -> done
  Send: Send -> Thank you Your library card is on its way.
at the library: name: Nora Berg, born: 24.12.1988, town: Bergen, card: adult
is that right: no
```

## Everything the demo prints

```text
A page as a list
  Library card
  [1] text: Full name EMPTY
  [2] text: Date of birth EMPTY
  [3] text: Town EMPTY
  [4] choice: Kind of card (one of: child, adult, senior) EMPTY
  [5] tick: I have read the rules EMPTY
  [6] button: Send
  [7] button: Clear everything

One thing at a time
  My grandson Leo Hart needs a card for children. He was born on 14 February 2019, and lives in Porto.
    Date of birth: 14 February 2019 -> done
    Full name: Leo Hart -> done
    Town: Porto -> done
    Kind of card: child -> done
    Kind of card: child -> already filled in, number 5 is still EMPTY
    I have read the rules: yes -> done
    Kind of card: child -> already filled in, nothing is EMPTY any more, item 6 is next
    Send: Send -> Library card The date of birth has to look like 24.12.1990.
    Date of birth: 14.02.2019 -> done
    Send: Send -> Thank you Your library card is on its way.

What has arrived
  Please get me a library card for adults. I am Nora Berg from Bergen, born on the 3rd of May 1988.
    Send: Send -> Library card The date of birth has to look like 24.12.1990.
    Date of birth: 24.12.1988 -> done
    Send: Send -> Thank you Your library card is on its way.
  at the library: name: Nora Berg, born: 24.12.1988, town: Bergen, card: adult
  is that right: no

A guard looks over its shoulder
    Date of birth: 24.12.1988 -> the person never said 24, read again what they said
    Date of birth: 24.12.1988 -> the person never said 24, read again what they said
    Date of birth: 24.12.1990 -> the person never said 24, read again what they said
  at the library: nothing

Three people
  without a guard: sent 3 of 3, right 2 of 3, 9 steps on average
  with a guard: sent 2 of 3, right 2 of 3, 11 steps on average

A locked button
  name before: Nora Berg
  after pressing Clear everything: empty
  for the model, this button is locked
```

[Back to the project](../README.md)
