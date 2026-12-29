# Local Search: the story

**A timetable with as few clashes as possible: begin with any one, and make it better by small changes.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Too many wishes, too few hours

![far too many to try them all](images/too-many-wishes-too-few-hours.svg)

*far too many to try them all*

A teacher has to make a timetable. There are ten courses: maths, art, music and so on. There are four hours in which they can take place. Forty pupils have chosen three courses each. If two courses of the same pupil take place at the same hour, that is a clash, because nobody can sit in two rooms. The teacher wants as few clashes as possible. Could a computer try everything? Each course has four possible hours, so there are more than one million timetables. With thirty courses, it would be a number with nineteen digits. We need another idea.

```text
each pupil has chosen 3 courses, for example sport, physics, music
ways to place 10 courses in 4 hours: 1,048,576
```

## Make it a little better, again and again

![from 19 clashes to 12](images/make-it-a-little-better-again-and-again.svg)

*from 19 clashes to 12*

Here is a lazy but clever plan. Begin with any timetable, just by chance. It has nineteen clashes. Now try all small changes: move one single course to another hour. Take the change that helps the most. Then do it again. After only two changes we are down to twelve clashes. And then? No single change helps any more. This is called hill climbing. You always take the best step from where you stand, and you stop when every step would make it worse.

```text
after 2 changes no single change helps any more: 12 clashes
```

## Stuck in a small valley

![every step goes up, but there is something better](images/stuck-in-a-small-valley.svg)

*every step goes up, but there is something better*

Is twelve the best that is possible? We do not know! Imagine a landscape with valleys, where low means few clashes. You walk downhill in thick fog, and you arrive in a valley. Every step from here goes up. So you stop. But perhaps behind the next hill there is a valley that is much deeper. You cannot see it from here. This is the great weakness of small steps, and you will meet it everywhere in AI.

```text
after 2 changes no single change helps any more: 12 clashes
```

## Start somewhere else

![twenty starts, and one very good end](images/start-somewhere-else.svg)

*twenty starts, and one very good end*

The first cure is simple. Start again, from somewhere else. We take twenty timetables by chance, and improve each one until it is stuck. They end in different valleys. The worst one still has seventeen clashes. Many have twelve or thirteen. And one of them has only eleven. We keep that one. It costs twenty times the work, but it is easy, and the climbs can even run at the same time on several computers.

```text
20 starts end with 11, 12, 12, 12, 12, 12, 13, 13, 13, 13, 13, 14, 14, 15, 15, 15, 15, 16, 16, 17
```

## Sometimes a step back

![a step back can lead out of a small valley](images/sometimes-a-step-back.svg)

*a step back can lead out of a small valley*

The other cure sounds strange. Now and then, allow a step that makes things worse. That way you can climb out of a small valley. But not always, or you would only stumble about. A smith has the same problem with hot metal. While it is hot, its parts move freely. If it cools slowly, they settle in good places. So we begin hot, and allow almost any change. Then we slowly get colder, and at the end we only allow improvements. We did this five times. Three times it ended with eleven clashes, the best we know.

```text
five walks that were allowed to get worse: 11, 11, 11, 12, 13
```

## The timetable for the school

![eleven clashes, for forty pupils](images/the-timetable-for-the-school.svg)

*eleven clashes, for forty pupils*

So here is the timetable for the school. In the first hour there are drama and physics. In the next one, music, French and history. Then maths and biology, and at the end art, sport and chess. Eleven clashes are left, for forty pupils. Is it perfect? We cannot say that. We can only say that we have found nothing better. For many tasks in real life that is enough: for parcel vans, for the plans of a hospital, and for the layout of a computer chip.

```text
hour 1: drama, physics
hour 2: music, French, history
hour 3: maths, biology
hour 4: art, sport, chess
11 clashes
```

## What to remember

![small steps, several starts](images/what-to-remember.svg)

*small steps, several starts*

To sum up. When there are too many possibilities, begin with any solution, and improve it with small changes. That is quick, but you can get stuck in a place where no small change helps, although something better exists elsewhere. Start again from other places, or allow a step back while it is still hot. You will not know whether your result is the best. But very often it is good enough, and that is worth a lot.

```text
20 starts end with 11, 12, 12, 12, 12, 12, 13, 13, 13, 13, 13, 14, 14, 15, 15, 15, 15, 16, 16, 17
```

## Everything the demo prints

```text
Forty pupils, ten courses, four hours
  each pupil has chosen 3 courses, for example sport, physics, music
  ways to place 10 courses in 4 hours: 1,048,576

A first timetable by chance
  19 clashes

Small changes for the better
  after 2 changes no single change helps any more: 12 clashes

Other starts, other ends
  20 starts end with 11, 12, 12, 12, 12, 12, 13, 13, 13, 13, 13, 14, 14, 15, 15, 15, 15, 16, 16, 17

Sometimes a step back
  five walks that were allowed to get worse: 11, 11, 11, 12, 13

The best timetable that was found
  hour 1: drama, physics
  hour 2: music, French, history
  hour 3: maths, biology
  hour 4: art, sport, chess
  11 clashes
```

[Back to the project](../README.md)
