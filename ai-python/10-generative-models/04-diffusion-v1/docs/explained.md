# Diffusion: the story

**Making something unclear is easy. But if you can take away a little fog at a time, a picture appears from nothing.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Something with a shape

![new points should lie on the spiral, too](images/something-with-a-shape.svg)

*new points should lie on the spiral, too*

Take two hundred points on a sheet of paper. They lie on a spiral, like the shell of a snail. This is our picture. We want a machine that makes new points which also lie on this spiral. But the machine does not know the word spiral. It only knows the points. In a real painting machine, each point would be a whole photo, and the spiral would be everything that looks like a photo. On paper, we can watch what happens there. And you will not need more than a pencil to understand it.

```text
              o oooooooo
          oooooooo     ooooo
        oooo               oooo
     oooo                    ooo
    ooo                        o
   ooo                         oo
   o             o o             o
  oo          ooooo              o
  oo         ooo                oo
              o                 oo
              oo               ooo
               oo            ooo
                 oooo oo  ooo
                      oo oo
```

## Into the fog

![getting into the fog is easy](images/into-the-fog.svg)

*getting into the fog is easy*

We begin with the opposite. We push every point a little, in a random direction. With a little fog, you can still recognise the spiral. With more, it gets blurred. With very much fog, only a big cloud is left, and nobody could say what was there before. Destroying is easy! Anybody can do it, without having learned anything. It is like a drop of ink in a glass of water. It spreads, until everything is evenly grey. And now comes the crazy question. Can we go backwards? Can the drop come together again?

```text
fog of 0.05: the points are 0.04 away from the pattern
fog of 0.3 : the points are 0.23 away from the pattern
fog of 3.0 : the points are 2.72 away from the pattern
```

## Where did it come from?

![the thinner the fog, the better the guess](images/where-did-it-come-from.svg)

*the thinner the fog, the better the guess*

The way back begins with a small question. Here is a point in the fog. Where did it probably come from? If the fog is thin, it must have been close by, and we can say it fairly exactly. If the fog is thick, it could have come from anywhere. Then the best answer is somewhere in the middle of all points. We can calculate that. Every known point gets a weight, and the easier it could have landed here, the more it counts. Then we take the average. No network is needed for this, only patience.

```text
a point at 0.60, 0.60 in a fog of 3.0: probably from [-0.12, 0.38]
a point at 0.60, 0.60 in a fog of 0.5: probably from [0.67, 0.68]
a point at 0.60, 0.60 in a fog of 0.1: probably from [0.81, 0.78]
```

## Not in one go

![guess, go a little way, and guess again](images/not-in-one-go.svg)

*guess, go a little way, and guess again*

So let us begin with pure fog, guess, and go straight there. What happens? Almost all the points land in the same few places in the middle. Only thirteen of two hundred places are reached. Of course: in thick fog, the guess is only the average of everything. The trick is not to trust the first guess too much. You go only a part of the way. There, the fog is already a little thinner, and the view is better. You guess again, and go on. With forty such steps, the points are spread over one hundred and fifty-three places.

```text
fog levels for 8 steps: [3.0, 1.17, 0.45, 0.18, 0.07, 0.03, 0.01, 0.0, 0.0]
 1 step : 0.177 away from the pattern, spread over 13 of 200 places
 3 steps: 0.000 away from the pattern, spread over 48 of 200 places
 8 steps: 0.000 away from the pattern, spread over 139 of 200 places
40 steps: 0.000 away from the pattern, spread over 153 of 200 places
```

## Out of the fog

![order comes out of pure chance](images/out-of-the-fog.svg)

*order comes out of pure chance*

Now watch what happens on the way. At first, there is only a big cloud without any order. After twenty of forty steps, the points gather. After thirty, there is a spiral in the haze. In the end, it is clear and sharp, as if it had always been there! We began with pure chance, and pure chance has become a pattern. Each point only took small steps, and each one only asked: where did I probably come from? But where it lands was decided by the chance at the start. That is why something else comes out each time.

```text
after  0 steps: 2.67 away
after 20 steps: 0.08 away
after 30 steps: 0.02 away
after 40 steps: 0.00 away
              o ooo oooo
          oooooooo     ooo o
        ooo                oooo
      ooo                    ooo
    ooo                        o
    oo                         oo
   o             o o             o
  oo          ooo o              o
  oo         ooo                o
              o                 oo
              oo               ooo
               oo            ooo
                 ooo  oo  ooo
                      oo oo
```

## Too perfect

![only somebody imperfect invents new things](images/too-perfect.svg)

*only somebody imperfect invents new things*

There is a catch, though. We look closely, and find that ninety-five percent of the new points lie exactly on a known one. We have not invented anything new, only copied! Why? Our guess is perfect. It knows all two hundred points by heart, and always leads back to one of them. A real painting machine does not calculate this guess. A network has to learn it, and it cannot remember everything exactly. It understands roughly how things go. And this little bit of inaccuracy is the very reason why it can create something new.

```text
95% of the new points lie exactly on a known one
```

## What to remember

![a little less fog each time](images/what-to-remember.svg)

*a little less fog each time*

To sum up. It is easy to dissolve a picture in fog. The way back goes little by little. At each step, you guess what is behind the fog, go only a part of the way there, and guess again. The thinner the fog, the better the guess. In this way, order comes out of pure chance. If the guess is perfect, only copies come out. So in the next project, a network has to learn to guess, and in place of points on paper, there will be handwritten digits, which appear from the noise.

```text
fog levels for 8 steps: [3.0, 1.17, 0.45, 0.18, 0.07, 0.03, 0.01, 0.0, 0.0]
 1 step : 0.177 away from the pattern, spread over 13 of 200 places
 3 steps: 0.000 away from the pattern, spread over 48 of 200 places
 8 steps: 0.000 away from the pattern, spread over 139 of 200 places
40 steps: 0.000 away from the pattern, spread over 153 of 200 places
```

## Everything the demo prints

```text
A pattern
                o oooooooo
            oooooooo     ooooo
          oooo               oooo
       oooo                    ooo
      ooo                        o
     ooo                         oo
     o             o o             o
    oo          ooooo              o
    oo         ooo                oo
                o                 oo
                oo               ooo
                 oo            ooo
                   oooo oo  ooo
                        oo oo

Into the fog
  fog of 0.05: the points are 0.04 away from the pattern
  fog of 0.3 : the points are 0.23 away from the pattern
  fog of 3.0 : the points are 2.72 away from the pattern

Where did it come from
  a point at 0.60, 0.60 in a fog of 3.0: probably from [-0.12, 0.38]
  a point at 0.60, 0.60 in a fog of 0.5: probably from [0.67, 0.68]
  a point at 0.60, 0.60 in a fog of 0.1: probably from [0.81, 0.78]

In one go, or little by little
  fog levels for 8 steps: [3.0, 1.17, 0.45, 0.18, 0.07, 0.03, 0.01, 0.0, 0.0]
   1 step : 0.177 away from the pattern, spread over 13 of 200 places
   3 steps: 0.000 away from the pattern, spread over 48 of 200 places
   8 steps: 0.000 away from the pattern, spread over 139 of 200 places
  40 steps: 0.000 away from the pattern, spread over 153 of 200 places

Out of the fog
  after  0 steps: 2.67 away
  after 20 steps: 0.08 away
  after 30 steps: 0.02 away
  after 40 steps: 0.00 away
                o ooo oooo
            oooooooo     ooo o
          ooo                oooo
        ooo                    ooo
      ooo                        o
      oo                         oo
     o             o o             o
    oo          ooo o              o
    oo         ooo                o
                o                 oo
                oo               ooo
                 oo            ooo
                   ooo  oo  ooo
                        oo oo

Too perfect
  95% of the new points lie exactly on a known one
```

[Back to the project](../README.md)
