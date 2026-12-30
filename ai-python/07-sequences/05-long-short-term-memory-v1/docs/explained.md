# Long Short-Term Memory: the story

**One important day, and sixty days of chatter. A plain memory forgets it, and a diary with doors does not.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## One important day

![what was it on the first day?](images/one-important-day.svg)

*what was it on the first day?*

On the first day, somebody tells you something important: plus one, or minus one. Then come sixty days on which people chatter: plus, minus, minus, plus. None of that matters. At the end, somebody asks you: what was it on the first day? You simply wrote it into your diary, so it is easy. A plain memory, however, is written anew every day. Each day, it mixes the old with the new. After sixty days of chatter, nothing is left of the important thing.

```text
said each day: [1, -1, -1, -1, -1, -1], important: [1, 0, 0, 0, 0, 0]
the question at the end: what was said on the first day? +1
```

## A diary with three doors

![three doors, and the network turns the handles](images/a-diary-with-three-doors.svg)

*three doors, and the network turns the handles*

So we give the network a diary, in addition to its memory. And we put doors on it. The keep door decides every day how much of what is written stays there. The write door decides whether something new is added. And the say door decides how much of it is spoken aloud. Each door can be closed, open, or half open. The network itself controls them: it looks at the day and at its memory, and turns the handles. When to open which door is something that it learns.

```text
the write door is open 61% on the important day, and 54% on the others
the keep door is open 96% on the days of chatter
```

## Who remembers?

![guessing would be fifty percent](images/who-remembers.svg)

*guessing would be fifty percent*

Let us compare. After five days of chatter, both still know it: one hundred percent. After twenty days, the plain memory is at forty-seven percent. That is guessing, so it has forgotten everything. The diary is at one hundred. And after sixty days? The diary is still at one hundred percent! It wrote the important thing down on the first day, kept it safe, and brought it out again when it was asked. The chatter in between could not harm it.

```text
days of chatter       5     20     60
plain memory       100%    47%    48%
diary with doors   100%   100%   100%
the diary, if its keep door is only half open at the start: 53% after 60 days
```

## Why it can learn that

![an open door is a lift through time](images/why-it-can-learn-that.svg)

*an open door is a lift through time*

The trick is on the way back. At the end, the network was wrong, and now the blame has to go back to the first day, sixty steps. With the plain memory, it is multiplied by weights and by the bend at every step. Of one, only zero point zero zero zero zero one is left. With the diary, the way back leads through the keep door. If that is open, the blame is multiplied by one, so it arrives in full. You know this idea. It is the lift in the tall building again, only that this time it runs through the days.

```text
plain memory      for each 1 at the end, 0.00001 arrive at the first day
diary with doors  for each 1 at the end, 1.42453 arrive at the first day
```

## The door must be open at the start

![first keep everything, then learn to forget](images/the-door-must-be-open-at-the-start.svg)

*first keep everything, then learn to forget*

There is a pitfall. If the keep door is only half open at the beginning, the network never learns it: fifty-three percent. Why? Every day, half of the diary fades, so after a few days, everything is gone, and the blame does not get through either. So it never finds out that it should open the door. Therefore, we open it wide from the very start. It is easier to learn what you may forget than to learn what you should have kept. A single starting number decides between success and failure.

```text
days of chatter       5     20     60
plain memory       100%    47%    48%
diary with doors   100%   100%   100%
the diary, if its keep door is only half open at the start: 53% after 60 days
```

## Almost open is not open

![small losses every day add up](images/almost-open-is-not-open.svg)

*small losses every day add up*

How far must the door be open? Ninety percent sounds like a lot. But that is per day! After sixty days, zero point two percent is left. Even with ninety-nine percent, only about a half remains. Only a door that is completely open keeps everything. It is like money that loses a little of its value every year. The network has learned that. During the chatter, its keep door is open ninety-six percent on average, and for the important numbers in it, still further.

```text
a keep door that is open 50%: after 60 days 0.0% are left
a keep door that is open 90%: after 60 days 0.2% are left
a keep door that is open 99%: after 60 days 54.7% are left
a keep door that is open 100%: after 60 days 100.0% are left
```

## What to remember

![a memory that decides what to keep](images/what-to-remember.svg)

*a memory that decides what to keep*

To sum up. A plain memory is written anew at every step, and so it forgets quickly. The other one keeps a diary with three doors: what stays, what is written, and what is said. If the keep door is open, nothing gets lost, neither on the way there nor for the blame on its way back. So open it wide at the start. For almost twenty years, such diaries listened to our speech, translated, and wrote. Then somebody asked: why should we remember, if we can simply look back?

```text
the write door is open 61% on the important day, and 54% on the others
the keep door is open 96% on the days of chatter
```

## Everything the demo prints

```text
One important day
  said each day: [1, -1, -1, -1, -1, -1], important: [1, 0, 0, 0, 0, 0]
  the question at the end: what was said on the first day? +1

How long do they remember
  days of chatter       5     20     60
  plain memory       100%    47%    48%
  diary with doors   100%   100%   100%
  the diary, if its keep door is only half open at the start: 53% after 60 days

Why: the blame on its way back
  plain memory      for each 1 at the end, 0.00001 arrive at the first day
  diary with doors  for each 1 at the end, 1.42453 arrive at the first day

Look at the doors
  the write door is open 61% on the important day, and 54% on the others
  the keep door is open 96% on the days of chatter

How much is kept
  a keep door that is open 50%: after 60 days 0.0% are left
  a keep door that is open 90%: after 60 days 0.2% are left
  a keep door that is open 99%: after 60 days 54.7% are left
  a keep door that is open 100%: after 60 days 100.0% are left
```

[Back to the project](../README.md)
