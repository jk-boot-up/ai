# Graph Network: the story

**Tell me who your friends are, and I will tell you what you like.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The new teacher

![friends often like the same things](images/the-new-teacher.svg)

*friends often like the same things*

A new teacher comes to a school with one hundred and fifty pupils. She would like to know who likes music, who likes sport, and who likes books. But she only has time to ask twelve of them. About the others, she has just a few vague hints. But she has noticed something in the playground: who is friends with whom. On average, everybody has about five friends, and eighty-five percent of the friendships are between pupils who like the same thing. Can the friendships tell her what she does not know?

```text
359 friendships, 4.8 friends each; 85% are between pupils with the same interest
the teacher has asked 12 pupils: 4 each for music, sport, books
```

## Listen to your friends

![first listen, then think](images/listen-to-your-friends.svg)

*first listen, then think*

The idea is as simple as it is beautiful. Before the network thinks about Ann, she listens to her friends. She has two: Ben and Cem. She mixes what they say with her own hints. Each of them counts about one third. If somebody has a great many friends, each single one counts less, or the popular ones would drown out all the others. Then comes the normal layer, with weights and a bend. After that, everybody listens again. Now Cem has already heard Dia, and so something of Dia arrives at Ann, too, although they do not know each other.

```text
Ann has two friends; she hears herself with 0.33, Ben with 0.41 and Cem with 0.33
```

## With and without friends

![twelve answers are enough for a whole school](images/with-and-without-friends.svg)

*twelve answers are enough for a whole school*

Now to the test. A normal network that only knows the vague hints guesses fifty-three percent of the other pupils correctly. That is better than chance, but not good. Then the same network with the friendships: eighty-nine percent! And only twelve pupils were ever asked. The others helped as well, although nobody knows what they like. They pass on their hints, and the blame walks back through them, along the friendships. So a few answers spread through the whole school, like a rumour in the playground.

```text
only the hints  53% of the other pupils guessed right
with friends    89% of the other pupils guessed right
```

## What if friendships say nothing?

![wrong connections are worse than none](images/what-if-friendships-say-nothing.svg)

*wrong connections are worse than none*

Does it always work? Let us imagine another school. There, the children were put together by drawing lots, so friends have nothing in common. Then it is right in forty-two percent. That is worse than without any friends! Listening to people who have nothing to do with the question only confuses you. So first ask yourself whether the connections really mean something. With friendships, payments, streets and molecules, they often do. If you just invent connections, you harm your network.

```text
friends chosen by chance: 42% right
```

## Listening too often

![in the end, everybody says the same](images/listening-too-often.svg)

*in the end, everybody says the same*

Would it be even better to listen ten times, or fifty times? No. Think of a room in which everybody keeps repeating what the others say. In the end, all of them say the same. We have measured it. After listening twice, seventy-eight percent of the differences are left. After five times, about half. After fifty times, there is one percent, so all pupils are almost the same, and nobody can tell them apart any more. That is why most graph networks have only two or three layers.

```text
after listening  1 times: 88% of the differences are left
after listening  2 times: 78% of the differences are left
after listening  5 times: 54% of the differences are left
after listening 50 times: 1% of the differences are left
```

## Where you meet them

![whenever things are connected](images/where-you-meet-them.svg)

*whenever things are connected*

You meet such networks more often than you think. When a map tells you how long you will need, streets have listened to their neighbours, because a traffic jam spreads. In the search for new medicines, the points are atoms, and the connections hold them together. A bank looks for groups of accounts that send money in circles. And a shop suggests something to you because people like you have bought it. Whenever things are connected, and the connection means something, it is worth listening.

```text
Ann has two friends; she hears herself with 0.33, Ben with 0.41 and Cem with 0.33
```

## What to remember

![first listen, then think](images/what-to-remember.svg)

*first listen, then think*

To sum up. In a graph network, everybody first listens to their friends and then thinks. After two layers, you also know something about the friends of your friends. That way, a few known answers are enough, because they spread along the connections. But it only works if connected things are alike. If friends were drawn by lot, it does harm. And do not listen too often, or everybody will say the same in the end. Tell me who your friends are, and I will tell you who you are.

```text
only the hints  53% of the other pupils guessed right
with friends    89% of the other pupils guessed right
```

## Everything the demo prints

```text
A school with 150 pupils
  359 friendships, 4.8 friends each; 85% are between pupils with the same interest
  the teacher has asked 12 pupils: 4 each for music, sport, books

Listen to your friends
  Ann has two friends; she hears herself with 0.33, Ben with 0.41 and Cem with 0.33

With and without friends
  only the hints  53% of the other pupils guessed right
  with friends    89% of the other pupils guessed right

What if friendships say nothing
  friends chosen by chance: 42% right

Listen too often
  after listening  1 times: 88% of the differences are left
  after listening  2 times: 78% of the differences are left
  after listening  5 times: 54% of the differences are left
  after listening 50 times: 1% of the differences are left
```

[Back to the project](../README.md)
