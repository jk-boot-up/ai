# Tool Protocol: the story

**In the past, every telephone had its own charger. Then came one plug for all of them. For tools that assistants use, there is such a plug, too.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## One plug for all

![two programs that have never met](images/one-plug-for-all.svg)

*two programs that have never met*

Do you remember the drawer full of chargers? Every telephone had its own plug, and it was always the wrong one. Then people agreed on one plug, and suddenly, everything fitted. Assistants had the same trouble. Each of them needed its own cable for the calendar, for the mail, and for the search. So there is now a common plug for tools. We build both sides of it. On one side, there is a kitchen, a small program of its own. On the other side is an assistant that has never seen this kitchen before. First of all, they say hello, and tell each other their names.

```text
the other side introduces itself: kitchen
they are two separate programs, with a pipe between them
```

## What can you do?

![a card for each tool](images/what-can-you-do.svg)

*a card for each tool*

Then the assistant asks: what can you do? The kitchen hands over a card for each tool. In store: how many of a thing are there? It needs the name of a thing. Use up: takes some pieces off the shelf. It needs a name and a number. That is all the assistant ever gets to know. It does not see how the tools work inside. A model reads these cards, and decides by them which tool it takes. So the description is not just for show. If you write something unclear on it, the tool will be used wrongly, or not at all. Write it as if for a new colleague.

```text
in_store (thing: string): How many of a thing are there in the kitchen?
use_up (thing: string, pieces: integer): Takes some pieces off the shelf.
```

## Use a tool

![the number links question and answer](images/use-a-tool.svg)

*the number links question and answer*

Now the assistant uses one. It writes a line of text: question number three, please use the tool in store, and the thing is eggs. The kitchen reads the line, looks on the shelf, and answers with a line, too: this is the answer to number three, six. So there are six eggs. That is the whole secret. No magic, only lines of text that go back and forth. That is why the two sides can be written in different languages, and even run on different computers. And the number makes sure that answers are not mixed up, just like the number on a ticket in a cloakroom.

```text
asked:    {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "in_store", "arguments": {"thing": "eggs"}}}
answered: {"jsonrpc": "2.0", "id": 3, "result": {"content": [{"type": "text", "text": "6"}], "isError": false}}
so there are 6 eggs
```

## Something goes wrong

![a clear reason helps to do it right](images/something-goes-wrong.svg)

*a clear reason helps to do it right*

What if the assistant makes a mistake? It asks for butter. The kitchen does not crash. It says: there is no shelf for butter, only for eggs, milk and flour. With this answer, the assistant can do something. Then it wants to use up two eggs, but writes the word two in place of a number. The kitchen says kindly: pieces has to be a number. The assistant corrects itself, and now it works. Four eggs are left. Always check what comes in, and always say what was wrong. A model that gets a clear reason usually does it right the second time.

```text
in_store {'thing': 'butter'}: not done, there is no shelf for butter, only for eggs, milk, flour
use_up {'thing': 'eggs', 'pieces': 'two'}: not done, pieces has to be of the kind integer
use_up {'thing': 'eggs', 'pieces': 2}: done, 4 of eggs left
```

## Count the cables

![multiplied, or only added](images/count-the-cables.svg)

*multiplied, or only added*

Is it worth the trouble? Let us count. With three assistants and four tools, you would need twelve special cables. With the common plug, there are seven: one for each assistant, and one for each tool. That is not much of a difference. But with ten assistants and fifty tools, it is five hundred cables, compared with sixty plugs. And if somebody invents a new tool, it works with all the assistants on the same day. One word of warning, though. Whoever plugs in a strange server lets a strange program onto their computer. So do not plug in everything that you find in the street.

```text
3 assistants and 4 tools: 12 special cables, or 7 plugs
10 assistants and 50 tools: 500 special cables, or 60 plugs
```

## What to remember

![one plug that fits everywhere](images/what-to-remember.svg)

*one plug that fits everywhere*

To sum up. Assistants and tools need a common language. The tools are offered by a server, and used by a client. First they say hello, then the server shows its cards, and then the tools are used, line by line, each question with a number. Inputs are checked, and mistakes are explained. The server knows nothing about the model, and the model knows nothing about how the tool works inside. And only plug in what you trust. You now know what the wire looks like. In the next version, a library does all of that, and a tool takes only three lines.

```text
asked:    {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "in_store", "arguments": {"thing": "eggs"}}}
answered: {"jsonrpc": "2.0", "id": 3, "result": {"content": [{"type": "text", "text": "6"}], "isError": false}}
so there are 6 eggs
```

## Everything the demo prints

```text
Say hello
  the other side introduces itself: kitchen
  they are two separate programs, with a pipe between them

What can you do
  in_store (thing: string): How many of a thing are there in the kitchen?
  use_up (thing: string, pieces: integer): Takes some pieces off the shelf.

Use a tool
  asked:    {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "in_store", "arguments": {"thing": "eggs"}}}
  answered: {"jsonrpc": "2.0", "id": 3, "result": {"content": [{"type": "text", "text": "6"}], "isError": false}}
  so there are 6 eggs

Something goes wrong
  in_store {'thing': 'butter'}: not done, there is no shelf for butter, only for eggs, milk, flour
  use_up {'thing': 'eggs', 'pieces': 'two'}: not done, pieces has to be of the kind integer
  use_up {'thing': 'eggs', 'pieces': 2}: done, 4 of eggs left

Count the plugs
  3 assistants and 4 tools: 12 special cables, or 7 plugs
  10 assistants and 50 tools: 500 special cables, or 60 plugs
```

[Back to the project](../README.md)
