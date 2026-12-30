# Privacy: the story

**Crossing out the names is not enough. But there are ways of learning something about many people, without giving away anything about a single one.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## The names are crossed out

![without a name, but still recognised](images/the-names-are-crossed-out.svg)

*without a name, but still recognised*

A doctor in a small town wants to help research, and passes on their list. They have crossed out all the names. Only the postcode, the year of birth and the sex are still there, and whether somebody is ill. Now nobody can be recognised, can they? We count. For thirty-two percent of the people, there is only one single person who fits. If you know your neighbour's age and where they live, you will find them on the list, and you will know what is wrong with them. If we only give the decade and a large district, nobody stands alone any more. That is better, but it is still not safe.

```text
2,000 people without names, 249 of them are ill
only one person fits postcode, year of birth and sex: 32% of all people
with rougher data: 0%
```

## The spy who knows nearly everything

![even one number can give somebody away](images/the-spy-who-knows-nearly-everything.svg)

*even one number can give somebody away*

Then we just do not give away any list, but only one single number: how many people in the town are ill. Surely a single number is harmless? Imagine a spy who knows about everybody in town, except for Ben. They know that two hundred and forty others are ill. Now the newspaper says, two hundred and forty-one. And the spy knows: Ben is ill! It works every single time. That may sound far-fetched. But it is enough to publish the number twice, once before somebody moves away, and once after. The difference between the two gives them away.

```text
with the exact number, they guess right in 100% of all cases
```

## A little noise

![slightly wrong for the town, but a shield for Ben](images/a-little-noise.svg)

*slightly wrong for the town, but a shield for Ben*

The remedy sounds strange. We make the number a little wrong, on purpose. We roll a die, and add something, or take something away. Now the newspaper says two hundred and thirty-nine, and the spy cannot tell whether Ben is in it. If we add only very little, they still guess right in ninety-six percent of all cases. With a medium amount, it is seventy. With a lot of noise, it is fifty-one, and that is no better than tossing a coin. The number is then off by ten. For a town with two thousand people, that hardly matters. For Ben, it means everything.

```text
privacy     number is off by   the spy is right
weak                     0.2                96%
medium                   1.0                70%
strong                  10.0                51%
```

## Toss a coin

![every single yes may have been the coin](images/toss-a-coin.svg)

*every single yes may have been the coin*

What if people do not even trust you? You want to ask something embarrassing, for example, whether they have ever cheated on their taxes. Everybody tosses a coin, in secret. If it is heads, they tell the truth. If it is tails, they toss it again, and simply say yes or no, whatever the coin says. If somebody says yes now, it can always have been the coin. Nobody can blame them. But a quarter of all the answers must come from the second coin. We take that away, and double the rest. We get thirty point two percent, and the truth is thirty point three!

```text
asked 20,000 people something embarrassing: 40.1% said yes
worked out from that: 30.2%, and in truth it is 30.3%
with only 100 people: 30% worked out, 34% in truth
```

## The model travels

![the data stay at home](images/the-model-travels.svg)

*the data stay at home*

Eight hospitals would like to learn together which patients a treatment helps. But they may not give away their data. If each one learns on its own, with only sixty patients, it is right in about eighty-three percent of all cases. So we turn it around. The data stay where they are, and the model travels. Every hospital practises with it a little, and only sends back what the model has learned. All of that is averaged, and it goes into the next round. In the end, it is almost eighty-seven percent, practically the same as with all the data in one place.

```text
8 hospitals with 60 patients each, every one on its own: 83.5% right
the model travels, and the data stay: 86.9% right
all the data in one place: 87.1% right
```

## What to remember

![learn about many, and give nobody away](images/what-to-remember.svg)

*learn about many, and give nobody away*

To sum up. Crossing out names is not enough, because age and address are often enough to find somebody. Even one exact number can give a person away. A little noise protects the individual, and hardly disturbs the whole. With a coin, people can answer honestly without risking anything. And with a travelling model, the data stay at home. None of this is free. You pay with some accuracy, or with some effort. The best protection is still not to collect what you do not need. In the next version, we train a whole network in this way, with the help of a library.

```text
privacy     number is off by   the spy is right
weak                     0.2                96%
medium                   1.0                70%
strong                  10.0                51%
```

## Everything the demo prints

```text
Names crossed out
  2,000 people without names, 249 of them are ill
  only one person fits postcode, year of birth and sex: 32% of all people
  with rougher data: 0%

The spy who knows nearly everything
  with the exact number, they guess right in 100% of all cases

A little noise
  privacy     number is off by   the spy is right
  weak                     0.2                96%
  medium                   1.0                70%
  strong                  10.0                51%

Toss a coin
  asked 20,000 people something embarrassing: 40.1% said yes
  worked out from that: 30.2%, and in truth it is 30.3%
  with only 100 people: 30% worked out, 34% in truth

The model travels
  8 hospitals with 60 patients each, every one on its own: 83.5% right
  the model travels, and the data stay: 86.9% right
  all the data in one place: 87.1% right
```

[Back to the project](../README.md)
