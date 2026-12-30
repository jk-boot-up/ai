# Choosing the Next Word: the story

**Always the safest word is boring, and any word at all is nonsense. In between lies good writing.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## What goes into the soup?

![it gives chances, and not one word](images/what-goes-into-the-soup.svg)

*it gives chances, and not one word*

Into the soup, I put some. What comes next? A language model does not answer with one word. It gives every word it knows a chance. Salt gets forty-five percent, pepper twenty-five, and onions seventeen. Love gets six percent, which is a charming idea. Even shoes get a tiny chance, one in a thousand. The model is never completely sure that something is impossible. And now somebody has to choose! This last step is often overlooked. But it decides whether the text becomes dull, lively, or completely crazy.

```text
salt 45.5%, pepper 25.0%, onions 16.7%, love 6.2%, carrots 5.0%, honey 1.4%, sand 0.2%, shoes 0.1%, clouds 0.0%
```

## Always the safest word

![safe, but terribly boring](images/always-the-safest-word.svg)

*safe, but terribly boring*

The simplest way is to always take the likeliest word. That sounds sensible. But then every soup gets salt, and nothing but salt: salt, salt, salt, salt. And everybody who asks the same question gets exactly the same answer. In longer texts, it is even worse. The model runs into a loop, and repeats the same sentence for ever, because after this sentence, the same one is again the likeliest. Sometimes that is just what you want, for example in calculations. But nobody would like to read a novel like that.

```text
salt, salt, salt, salt, salt, salt
```

## Cold and warm

![one wheel, from careful to adventurous](images/cold-and-warm.svg)

*one wheel, from careful to adventurous*

So we throw a dice, and there is a wheel for it: the warmth. If we turn it towards cold, the favourite gets even stronger. Salt then has eighty-five percent. If we turn it towards warm, the others get a chance as well. Salt falls to twenty-four percent, and honey rises to seven. That makes surprising soups! But with three times the warmth, ninety-three of a thousand contain sand, shoes or clouds. Nobody can eat those. So cold is careful, warm is adventurous, and very warm is dangerous.

```text
warmth 0.3: salt 85%, honey 0.0%, shoes 0.0%; of 1,000 soups, 0 cannot be eaten
warmth 1.0: salt 45%, honey 1.4%, shoes 0.1%; of 1,000 soups, 7 cannot be eaten
warmth 3.0: salt 24%, honey 7.4%, shoes 2.7%; of 1,000 soups, 93 cannot be eaten
```

## Cut off the nonsense

![wide where there is freedom](images/cut-off-the-nonsense.svg)

*wide where there is freedom*

Can we have the adventure without the shoes? Yes, by first throwing out what is really nonsense. The easy way: only the three best may take part. But sometimes ten words are good, and sometimes only one. A cleverer way asks: how many of the best do I need to reach ninety-five percent? In our soup, these are five words, up to the carrots. If the model is quite sure, it is only one. So the choice is wide where there is freedom, and narrow where there is none. Most programs do it like that today.

```text
only the three best: salt, pepper, onions
only what makes up 95%: salt, pepper, onions, love, carrots
if it is quite sure: salt
```

## Not the same again

![a little less of what was already there](images/not-the-same-again.svg)

*a little less of what was already there*

There is another small rule against boredom. Whatever has already been written loses some points, once for each time. Without this rule, our soup gets salt, onions, pepper, salt, salt, salt. With it, it becomes salt, onions, pepper, salt, love, onions. It is the same dice, but there is more in the pot. You should not overdo it, though. If you punish repetition too hard, the model may not even use the word the any more. Then the sentences become very strange. In writing as in cooking, it is a question of the right amount.

```text
without the rule: salt, onions, pepper, salt, salt, salt
with the rule:    salt, onions, pepper, salt, love, onions
```

## Several drafts

![a weaker start, but a better sentence](images/several-drafts.svg)

*a weaker start, but a better sentence*

One problem remains. The likeliest first word does not always lead to the best sentence. Word by word, we get: the guest sings, with twelve percent. But if we keep two drafts at the same time, and only decide at the end, we find: my grandmother sings, with thirty-two percent! It began with a slightly weaker word, but after that, it went much better. Translators work like this. They try out several versions, before they decide. For translations, it is a good method. For a chat, it is often too stiff.

```text
word by word  the guest sings       12% likely
two drafts    my grandmother sings  32% likely
```

## What to remember

![a different answer: only another throw](images/what-to-remember.svg)

*a different answer: only another throw*

To sum up. A model gives chances, and somebody has to choose. Always the likeliest word is safe, but boring. With the warmth, you decide how adventurous it may be. Cut off the nonsense first, best with a share, because then the choice adapts to how sure the model is. A small penalty helps against repetition. And if one single best sentence is needed, keep several drafts. So if a chat program gives you a different answer today than yesterday, it has not changed its mind. It has only thrown its dice again.

```text
warmth 0.3: salt 85%, honey 0.0%, shoes 0.0%; of 1,000 soups, 0 cannot be eaten
warmth 1.0: salt 45%, honey 1.4%, shoes 0.1%; of 1,000 soups, 7 cannot be eaten
warmth 3.0: salt 24%, honey 7.4%, shoes 2.7%; of 1,000 soups, 93 cannot be eaten
```

## Everything the demo prints

```text
Into the soup, I put some ...
  salt 45.5%, pepper 25.0%, onions 16.7%, love 6.2%, carrots 5.0%, honey 1.4%, sand 0.2%, shoes 0.1%, clouds 0.0%

Always the safest word
  salt, salt, salt, salt, salt, salt

Cold and warm
  warmth 0.3: salt 85%, honey 0.0%, shoes 0.0%; of 1,000 soups, 0 cannot be eaten
  warmth 1.0: salt 45%, honey 1.4%, shoes 0.1%; of 1,000 soups, 7 cannot be eaten
  warmth 3.0: salt 24%, honey 7.4%, shoes 2.7%; of 1,000 soups, 93 cannot be eaten

Cut off the nonsense
  only the three best: salt, pepper, onions
  only what makes up 95%: salt, pepper, onions, love, carrots
  if it is quite sure: salt

Not the same again
  without the rule: salt, onions, pepper, salt, salt, salt
  with the rule:    salt, onions, pepper, salt, love, onions

The best sentence
  word by word  the guest sings       12% likely
  two drafts    my grandmother sings  32% likely
```

[Back to the project](../README.md)
