# Actor-Critic: the story

**A player acts, and a coach says at once whether it was better or worse than expected. Both learn from each other.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A coach at the edge of the field

![one acts, and the other one judges](images/a-coach-at-the-edge-of-the-field.svg)

*one acts, and the other one judges*

Imagine that you play football, and only at the final whistle does somebody tell you: you have lost. Which pass was the bad one? You will hardly find out. It would be much better to have a coach at the edge of the field, who calls out after each move: good, or, that was a mistake! That is what we build now. There are two networks. The player decides where to push. The coach only watches, and says how many points are still to come from here. At the beginning, both of them have no idea.

```text
the player has 450 weights, the coach 385; before training the pole stands for 35 steps
```

## Better than expected?

![the coach notices it at once](images/better-than-expected.svg)

*the coach notices it at once*

How does the coach judge a push? Before it, they expected ten more points. After it, they still expect ten, and one has already come. So it was one better than expected: well done! A later push: before it, ten were expected, and suddenly only three are left. One plus three minus ten makes minus six. That was a mistake! We do not have to wait for the pole to fall. The coach notices it at once, as soon as the position has become bad.

```text
only this step     +1.00, +1.00, -6.00
with what follows  -3.46, -4.70, -6.00
```

## Who led up to it?

![earlier pushes share the blame](images/who-led-up-to-it.svg)

*earlier pushes share the blame*

But was only the last push to blame? Perhaps the two before it had already led to the trouble. So the surprises are passed on to the earlier pushes, a little weaker each time. Then minus six for the last one becomes minus four point seven for the one before, and minus three and a half for the first. There is a wheel for that. If you turn it to zero, only the coach's judgement of each moment counts. If you turn it to one, everything up to the end counts. In between, it works best.

```text
only this step     +1.00, +1.00, -6.00
with what follows  -3.46, -4.70, -6.00
```

## They train together

![together, they learn very quickly](images/they-train-together.svg)

*together, they learn very quickly*

Now both of them train, with sixteen poles at the same time. Before that, the pole stood for thirty-five steps. After the very first round, it stands for two hundred! That was only one thousand pushes. The network with the memory needed eight thousand. The player learns from the coach what was good, and the coach learns from the games what is to be expected. If one gets better, it helps the other one, too. You will find this pair everywhere today, in walking robots and in the training of language models.

```text
round  1: 200 steps
round  2: 198 steps
round  4: 200 steps
round  8: 200 steps
round 30: 200 steps
```

## Not too far in one go

![small changes, and it does not collapse](images/not-too-far-in-one-go.svg)

*small changes, and it does not collapse*

Every handful of games was expensive, so we want to use it several times. But that is dangerous. After a few steps, the player already plays differently, and the old games no longer fit. Without a limit, they run away: the average falls to one hundred and forty-nine, and once even to twenty-two steps. So there is a rule. If the chance of a push has changed by more than a fifth, there is no more praise for it. With this care, it stays at one hundred and ninety-five. A good coach says: one thing at a time.

```text
careful          last five rounds 195 steps on average, the worst 151
without a limit  last five rounds 149 steps on average, the worst 22
```

## Even a coach can be wrong

![the coach hardly knows the last one](images/even-a-coach-can-be-wrong.svg)

*the coach hardly knows the last one*

In the end, we ask the coach. If the pole stands upright in the middle, they expect fifty points. At the edge of the track, only thirty-two, because there is hardly any room left. That makes sense. But if the pole has almost fallen, they still say forty-six. That is nonsense, it can hardly be saved! Why are they wrong? Because the player has become so good that this almost never happens any more. The coach has hardly ever seen it. So do not ask anybody about something that they do not know.

```text
upright in the middle      50.0 points to come; player pushes right with 48%
at the edge of the track   32.1 points to come; player pushes right with 84%
almost fallen              46.2 points to come; player pushes right with 100%
```

## What to remember

![act, compare, change a little](images/what-to-remember.svg)

*act, compare, change a little*

To sum up. A player acts, and a coach says what they expect. The difference between what came and what was expected tells the player immediately whether a move was good. Earlier moves get a share of it, a little weaker each time. Both of them learn together, and very quickly. If you use the same games several times, set a limit, so that the habit does not run away. This careful team is the workhorse of today. But there is one thing that it does not do: think ahead before it acts.

```text
the player has 450 weights, the coach 385; before training the pole stands for 35 steps
```

## Everything the demo prints

```text
A player and a coach
  the player has 450 weights, the coach 385; before training the pole stands for 35 steps

Better or worse than expected
  only this step     +1.00, +1.00, -6.00
  with what follows  -3.46, -4.70, -6.00

They train together
  round  1: 200 steps
  round  2: 198 steps
  round  4: 200 steps
  round  8: 200 steps
  round 30: 200 steps

What the coach says
  upright in the middle      50.0 points to come; player pushes right with 48%
  at the edge of the track   32.1 points to come; player pushes right with 84%
  almost fallen              46.2 points to come; player pushes right with 100%

Not too far in one go
  careful          last five rounds 195 steps on average, the worst 151
  without a limit  last five rounds 149 steps on average, the worst 22
```

[Back to the project](../README.md)
