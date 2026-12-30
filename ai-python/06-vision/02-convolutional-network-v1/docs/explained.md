# Convolutional Network: the story

**A digit may stand anywhere on the sheet. One network gets confused, and another does not care.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## Digits that wander

![a digit may be anywhere](images/digits-that-wander.svg)

*a digit may be anywhere*

Our digits used to sit neatly in the middle. But real people write wherever they like: at the top, at the bottom, further to the right. So we put each digit on a larger sheet, at a random place. For you, a six stays a six, wherever it is. For an ordinary network, it is something completely new every time, because it looks at each point by itself. If a point at the top left was dark before, it is now light, and it no longer recognises anything. How can we give it your calm view of things?

```text
1,297 to learn from, 500 for the exam, sheets of 14 x 14
                            
                            
                            
                            
                            
                            
            OO::            
          ::OO              
          OO..              
          @@                
          @@oooooo          
          @@oo..::oo        
          OOoo..OOoo        
            oo@@oo          
this is a 6
```

## Look, choose, look again, decide

![smaller and smaller, but thicker and thicker](images/look-choose-look-again-decide.svg)

*smaller and smaller, but thicker and thicker*

We take what we already know, and put it in a row. First, sixteen windows slide over the sheet. Then the bend. Then only the strongest answers are kept, so everything becomes half as large. After that, the same again, with thirty-two windows, which look at the answers of the first ones. At the end, an ordinary layer decides which digit it is. So the picture gets smaller and smaller, and the stack of answers thicker and thicker. From where something is, it becomes what it is.

```text
sheet 1 x 14 x 14 -> windows 16 x 12 x 12 -> bend 16 x 12 x 12 -> strongest 16 x 6 x 6 -> windows 32 x 4 x 4 -> bend 32 x 4 x 4 -> strongest 32 x 2 x 2 -> full 10
```

## Half as many weights

![learned once, used everywhere](images/half-as-many-weights.svg)

*learned once, used everywhere*

You might think that such a network must be much larger. It is the other way round! The network with windows has about six thousand weights, and the ordinary one more than thirteen thousand. The reason is that the windows are used again and again, at each place of the sheet. Whatever a window has learned at the top left, it also knows at the bottom right. It does not have to learn the same thing a hundred times. When learning, all places together send their blame to the same few weights. So they learn very quickly.

```text
with windows 6,090, without 13,258
```

## The race

![both know the old ones, but only one reads new ones](images/the-race.svg)

*both know the old ones, but only one reads new ones*

Now both of them learn with the same digits. In the end, both know the old ones by heart: ninety-nine and one hundred percent. If you only looked at that, you would think that they are equally good. But then come five hundred new digits. The ordinary network reads only sixty-eight percent of them correctly. The one with windows, ninety-one! The ordinary one has just remembered which points are dark together. The other has understood what a digit is made of: strokes, curves and corners.

```text
without windows  surprise 2.33 -> 0.13, known 99.2%, new 68.2%
with windows     surprise 2.32 -> 0.00, known 100.0%, new 91.0%
```

## One small step to the side

![a tiny step reveals a lot](images/one-small-step-to-the-side.svg)

*a tiny step reveals a lot*

We try something mean. We move each new digit by one single point to the right. You would not even notice. Does the network give the same answer as before? The ordinary one does so in only sixty percent of the cases, so it is very easily confused. The one with windows, in eighty-four. That is much better, but not perfect, because the last layer still remembers a little where something was. Such small tests are very useful. They show whether a network has understood something, or only looks as if it had.

```text
without windows  says the same as before for 60%
with windows     says the same as before for 84%
```

## What to remember

![windows in front, a decision at the end](images/what-to-remember.svg)

*windows in front, a decision at the end*

To sum up. A network for seeing has two parts. In front, windows slide over the picture, and only the strongest answers are kept, several times in a row. At the end, an ordinary layer decides. Because the windows are used everywhere, few weights are enough, and it hardly matters where something is. The blame walks back through all the layers as always. With this kind of network, computers learned to see. In the next step, we let the library do the work, and go a good deal further.

```text
sheet 1 x 14 x 14 -> windows 16 x 12 x 12 -> bend 16 x 12 x 12 -> strongest 16 x 6 x 6 -> windows 32 x 4 x 4 -> bend 32 x 4 x 4 -> strongest 32 x 2 x 2 -> full 10
```

## Everything the demo prints

```text
Digits anywhere on the sheet
  1,297 to learn from, 500 for the exam, sheets of 14 x 14
                              
                              
                              
                              
                              
                              
              OO::            
            ::OO              
            OO..              
            @@                
            @@oooooo          
            @@oo..::oo        
            OOoo..OOoo        
              oo@@oo          
  this is a 6

The way through the network
  sheet 1 x 14 x 14 -> windows 16 x 12 x 12 -> bend 16 x 12 x 12 -> strongest 16 x 6 x 6 -> windows 32 x 4 x 4 -> bend 32 x 4 x 4 -> strongest 32 x 2 x 2 -> full 10

Weights
  with windows 6,090, without 13,258

Both learn
  without windows  surprise 2.33 -> 0.13, known 99.2%, new 68.2%
  with windows     surprise 2.32 -> 0.00, known 100.0%, new 91.0%

Move a digit by one point
  without windows  says the same as before for 60%
  with windows     says the same as before for 84%
```

[Back to the project](../README.md)
