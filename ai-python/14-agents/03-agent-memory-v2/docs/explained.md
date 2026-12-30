# Agent Memory: the story

**The guest once mentioned that coriander tastes like soap. A week later, the assistant still knows it, although nobody asks for coriander.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## What is worth remembering?

![do not ask whether, but where it belongs](images/what-is-worth-remembering.svg)

*do not ask whether, but where it belongs*

A guest arrives at a small hotel, and chats. I cannot stand coriander, it tastes like soap to me. The bus was so full this morning. My daughter Ida starts school in September. Our diary by hand would have understood nothing of that, because none of it is an official statement. A real model does better. But not if you ask, is this important? Then it says yes to everything. So we show it some drawers: home, family, taste, habits, health, and nothing. Into which one does the sentence go? Now it decides like a person in eight of nine cases. Only the tiredness of today ends up under health.

```text
I can't stand coriander, it tastes like soap to me. -> taste
The bus was so full this morning. -> nothing
My daughter Ida starts school in September. -> family
We have just bought a small house in Bergen. -> home
I'm so tired today. -> health
I go swimming every Thursday evening. -> habit
Have you heard the thunder? -> nothing
My knee has been hurting since the marathon. -> health
Actually, I would rather have tea than coffee. -> taste
decided as a person would: 8 of 9
```

## One week later

![found, without a single common word](images/one-week-later.svg)

*found, without a single common word*

A week later, the guest is back. The kitchen asks: which herb should I leave out? Without a memory, the assistant says honestly, I do not know. Now it searches its notes. The word herb does not occur in any of them. But the search looks for meaning, and at the top is: I cannot stand coriander, it tastes like soap to me. And the assistant tells the kitchen: coriander. That is quite something. Nobody has ever told it that coriander is a herb, or that you should leave out what somebody does not like. Three parts have worked together: the note, the search, and the model.

```text
Which herb should I leave out when I cook for this person?
without a memory: I do not know.
  found: I can't stand coriander, it tastes like soap to me. 0.43
  found: Actually, I would rather have tea than coffee. 0.23
with a memory: Coriander.
```

## Six questions

![keep the words as they were said](images/six-questions.svg)

*keep the words as they were said*

We ask six questions like that. Which evening is not free? Thursday, because of the swimming. Would a long run be a good idea? Rather not, the knee has been hurting since the marathon. What can I offer them to drink? Tea. All six are right. By the way, we made a mistake at first. We had the model write a neat little summary of every sentence. It turned, I am tired, into a possible illness, and invented reasons. So now, we simply keep the guest's own words. It is like a witness: what was really said is worth more than what somebody has made of it.

```text
Which herb should I leave out when I cook for this person? Coriander.
What is the name of the child? The name of the child is Ida.
Where is the house? Bergen.
Which evening is not free? The guest has told you that they go swimming every Thursday evening. Therefore, the evening that is not free is Thursday.
Would a long run be a good idea? The guest mentioned that their knee has been hurting since the marathon, so a long run might not be a good idea.
What can I offer them to drink? I can offer them tea.
right: 6 of 6
```

## When something changes

![there is one home, but a family can grow](images/when-something-changes.svg)

*there is one home, but a family can grow*

The guest says: we have sold the house, and moved to Porto. The model puts that into the drawer called home. And our program has a rule for this drawer: there can be only one home. So the note about Bergen goes, and the one about Porto stays. Then the guest tells us about a new cat called Milo. That goes under family, and nothing has to go, because a family can grow. We did not leave this decision to the model. We asked it whether both notes could be true at the same time, and it got hopelessly tangled up. A simple rule was better here.

```text
We have sold the house, and moved to Porto. -> home, replaces: We have just bought a small house in Bergen.
We have got a cat called Milo. -> family, one more note
Where is the new home of the guest? The new home of the guest is in Porto.
notes in the file: 8
```

## What to remember

![keep what was said, and find it again](images/what-to-remember.svg)

*keep what was said, and find it again*

To sum up. Let the model decide into which drawer something belongs, and make one of the drawers nothing. Keep the original words, and do not have them rewritten. Search by meaning, because the question will use other words than the note. If there can be only one of something, a simple rule clears out the old one. And ask people before you write down things about them. Our assistant can now use tools, think in a loop, and remember. What is still missing is looking ahead. How do you get through a whole day without missing the train? For that, you need a plan.

```text
Which herb should I leave out when I cook for this person?
without a memory: I do not know.
  found: I can't stand coriander, it tastes like soap to me. 0.43
  found: Actually, I would rather have tea than coffee. 0.23
with a memory: Coriander.
```

## Everything the demo prints

```text
What is worth remembering
  I can't stand coriander, it tastes like soap to me. -> taste
  The bus was so full this morning. -> nothing
  My daughter Ida starts school in September. -> family
  We have just bought a small house in Bergen. -> home
  I'm so tired today. -> health
  I go swimming every Thursday evening. -> habit
  Have you heard the thunder? -> nothing
  My knee has been hurting since the marathon. -> health
  Actually, I would rather have tea than coffee. -> taste
  decided as a person would: 8 of 9

One week later
  Which herb should I leave out when I cook for this person?
  without a memory: I do not know.
    found: I can't stand coriander, it tastes like soap to me. 0.43
    found: Actually, I would rather have tea than coffee. 0.23
  with a memory: Coriander.

Six questions
  Which herb should I leave out when I cook for this person? Coriander.
  What is the name of the child? The name of the child is Ida.
  Where is the house? Bergen.
  Which evening is not free? The guest has told you that they go swimming every Thursday evening. Therefore, the evening that is not free is Thursday.
  Would a long run be a good idea? The guest mentioned that their knee has been hurting since the marathon, so a long run might not be a good idea.
  What can I offer them to drink? I can offer them tea.
  right: 6 of 6

When something changes
  We have sold the house, and moved to Porto. -> home, replaces: We have just bought a small house in Bergen.
  We have got a cat called Milo. -> family, one more note
  Where is the new home of the guest? The new home of the guest is in Porto.
  notes in the file: 8
```

[Back to the project](../README.md)
