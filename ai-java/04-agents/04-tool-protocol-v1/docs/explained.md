# Tool Protocol: the story

**A town library wants every assistant to be able to search its catalogue. But each assistant is built differently. So they agree on a language: one message per line, and three questions are enough.**

This is the story of [the animation](animation.html), to read at your own speed. The boxes show what the demo prints.

## A socket for every assistant

![one socket for everybody](images/a-socket-for-every-assistant.svg)

*one socket for everybody*

A town library has a fine catalogue. The librarian would like every assistant to be able to search it. The one in the phone, the one at work, and the one at school. But each of them is built in another way. So the library would need a special solution for each. And the museum, and the swimming pool would need them as well. It is like travelling without an adapter: another plug in each country. The way out is a socket that looks the same everywhere. For assistants and tools, there is such a socket. It is called the Model Context Protocol. Build it once, and everybody can plug in.

```text
-> {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"capabilities":{},"clientInfo":{"name":"course","version":"1"},"protocolVersion":"2025-06-18"}}
<- {"jsonrpc":"2.0","id":1,"result":{"capabilities":{"tools":{}},"protocolVersion":"2025-06-18","serverInfo":{"name":"town library","version":"1"}}}
-> {"jsonrpc":"2.0","method":"notifications/initialized"}
```

## Two programs say hello

![a short greeting, and both know where they stand](images/two-programs-say-hello.svg)

*a short greeting, and both know where they stand*

How does it work? The assistant starts the library as a small program of its own. Then both talk, line by line, through the normal input and output. Each line is one message in JSON. At first, they say hello. The assistant says which version of the language it speaks. The library answers with its name, and says: I have tools. Then the assistant says: fine, I am ready. This last message has no number, so it expects no answer. That is all of the ceremony. It looks formal, but it means that both sides know whom they are dealing with.

```text
-> {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"capabilities":{},"clientInfo":{"name":"course","version":"1"},"protocolVersion":"2025-06-18"}}
<- {"jsonrpc":"2.0","id":1,"result":{"capabilities":{"tools":{}},"protocolVersion":"2025-06-18","serverInfo":{"name":"town library","version":"1"}}}
-> {"jsonrpc":"2.0","method":"notifications/initialized"}
```

## Tools that introduce themselves

![the tools describe themselves](images/tools-that-introduce-themselves.svg)

*the tools describe themselves*

Now comes the best part. The assistant asks: what can you do? And the library sends a list. There is a tool called find book. It finds books by a word in the title or by the author. And it needs one input, a word. Does that look familiar? It is exactly the description that we gave to the language model in the other projects. Only now, it comes from the other program. So the assistant does not have to know anything about libraries. It passes this description on to its model. If the library gets a new tool tomorrow, it simply appears in the list.

```text
-> {"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}
<- {"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Finds books by a word in the title or by the author, and says whether they are on the shelf","inputSchema":{"properties":{"word":{"type":"string"}},"required":["word"],"type":"object"},"name":"find_book"}]}}
```

## Question and answer

![the assistant stands in the middle](images/question-and-answer.svg)

*the assistant stands in the middle*

Let us use it. The assistant writes: please call find book, with the word whale. The library looks, and answers in one line. The Whale at Night is on the shelf. Whales and Men is borrowed. Question and answer carry the same number, and so they belong together. Who decided that it should be the word whale? In a real assistant, the language model did. Somebody asked it for a book about the sea. The model wishes for a tool, the assistant asks the library, and the result goes back to the model. Here we have left out the model, so that you can watch the messages alone.

```text
-> {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"arguments":{"word":"whale"},"name":"find_book"}}
<- {"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"The Whale at Night by R. Olsen, on the shelf; Whales and Men by T. Brandt, borrowed","type":"text"}],"isError":false}}
```

## Two kinds of mistakes

![tell the one who can correct it](images/two-kinds-of-mistakes.svg)

*tell the one who can correct it*

What if something goes wrong? There are two kinds of mistakes. Somebody asks for a tool called burn book. There is no such tool, thank goodness, and so the answer is an error. Something is wrong with the assistant itself, and a programmer should look at it. But if only the word is missing, that is different. Then the library sends a normal result, with the remark: this did not work, word is missing. The model reads that, and tries again with a word. So ask yourself who can correct the mistake. Is it the model? Then tell the model, and tell it kindly.

```text
without a word -> word is missing
burn_book -> unknown tool burn_book
```

## Whom do you let in?

![do not plug in everything you find](images/whom-do-you-let-in.svg)

*do not plug in everything you find*

The assistant knows nothing about books, and can use the library all the same. That is wonderful, and a little dangerous. Because such a server is a program on your computer. It may read your files, just like any other program that you start. And its description of the tools goes straight to your model. If somebody writes nasty instructions into it, the model reads them as well. So only take servers from people that you trust. Look at which tools they bring along. And for everything that changes something, let a person say yes. A socket is practical, but you do not plug in everything that you find on the street.

```text
find_book: Finds books by a word in the title or by the author, and says whether they are on the shelf
whale -> The Whale at Night by R. Olsen, on the shelf; Whales and Men by T. Brandt, borrowed
keller -> Bread from the Village by A. Keller, on the shelf
dragon -> no book found
```

## What to remember

![three questions, and everybody can join in](images/what-to-remember.svg)

*three questions, and everybody can join in*

To sum up. A protocol saves you from building a special solution for each pair. The Model Context Protocol is such an agreement for assistants and tools. The assistant says hello, asks what there is, and then calls a tool. Each message is one line, and question and answer carry the same number. Mistakes that the model can correct are sent to the model. Only use servers that you trust, for they are programs like all the others. And if only your own program needs the tool, take an ordinary method. Then you have saved yourself the whole conversation.

```text
find_book: Finds books by a word in the title or by the author, and says whether they are on the shelf
whale -> The Whale at Night by R. Olsen, on the shelf; Whales and Men by T. Brandt, borrowed
keller -> Bread from the Village by A. Keller, on the shelf
dragon -> no book found
```

## Everything the demo prints

```text
Getting to know each other
  -> {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"capabilities":{},"clientInfo":{"name":"course","version":"1"},"protocolVersion":"2025-06-18"}}
  <- {"jsonrpc":"2.0","id":1,"result":{"capabilities":{"tools":{}},"protocolVersion":"2025-06-18","serverInfo":{"name":"town library","version":"1"}}}
  -> {"jsonrpc":"2.0","method":"notifications/initialized"}

What can you do?
  -> {"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}
  <- {"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Finds books by a word in the title or by the author, and says whether they are on the shelf","inputSchema":{"properties":{"word":{"type":"string"}},"required":["word"],"type":"object"},"name":"find_book"}]}}

Using it
  -> {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"arguments":{"word":"whale"},"name":"find_book"}}
  <- {"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"The Whale at Night by R. Olsen, on the shelf; Whales and Men by T. Brandt, borrowed","type":"text"}],"isError":false}}

The assistant only knows the protocol
  find_book: Finds books by a word in the title or by the author, and says whether they are on the shelf
  whale -> The Whale at Night by R. Olsen, on the shelf; Whales and Men by T. Brandt, borrowed
  keller -> Bread from the Village by A. Keller, on the shelf
  dragon -> no book found

When something is wrong
  without a word -> word is missing
  burn_book -> unknown tool burn_book
```

[Back to the project](../README.md)
