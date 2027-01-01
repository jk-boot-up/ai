# AI for Java developers: all projects

In learning order. **30 of 47 projects are finished.** [The plan](PLAN.md) says what belongs to the course and what does not.

## 1. How it works inside

Just enough from scratch, in plain Java, so that nothing later feels like magic.

| Project | Worked example | How | |
| --- | --- | --- | --- |
| [01-one-neuron](01-how-it-works/01-one-neuron/README.md) | Will this customer come back? One neuron learns it | plain Java | [story](01-how-it-works/01-one-neuron/docs/explained.md) · [animation](01-how-it-works/01-one-neuron/docs/animation.html) |
| [02-small-network](01-how-it-works/02-small-network/README.md) | A small network learns what one neuron cannot | plain Java | [story](01-how-it-works/02-small-network/docs/explained.md) · [animation](01-how-it-works/02-small-network/docs/animation.html) |
| [03-next-word](01-how-it-works/03-next-word/README.md) | A tiny model that guesses the next word of a recipe | plain Java | [story](01-how-it-works/03-next-word/docs/explained.md) · [animation](01-how-it-works/03-next-word/docs/animation.html) |
| [04-attention](01-how-it-works/04-attention/README.md) | Which words of a sentence look at each other | plain Java | [story](01-how-it-works/04-attention/docs/explained.md) · [animation](01-how-it-works/04-attention/docs/animation.html) |

## 2. Talking to models

A language model as one more service that a Java program calls.

| Project | Worked example | How | |
| --- | --- | --- | --- |
| [01-calling-a-model-v1](02-talking-to-models/01-calling-a-model-v1/README.md) | A shop's first question to a model on this computer | plain Java | [story](02-talking-to-models/01-calling-a-model-v1/docs/explained.md) · [animation](02-talking-to-models/01-calling-a-model-v1/docs/animation.html) |
| [01-calling-a-model-v2](02-talking-to-models/01-calling-a-model-v2/README.md) | A shop's first question to a model on this computer | with a library | [story](02-talking-to-models/01-calling-a-model-v2/docs/explained.md) · [animation](02-talking-to-models/01-calling-a-model-v2/docs/animation.html) |
| [01-calling-a-model-v3](02-talking-to-models/01-calling-a-model-v3/README.md) | A shop's first question to a model on this computer | with Spring AI | [story](02-talking-to-models/01-calling-a-model-v3/docs/explained.md) · [animation](02-talking-to-models/01-calling-a-model-v3/docs/animation.html) |
| [02-prompts](02-talking-to-models/02-prompts/README.md) | The same complaint, sorted with worse and better instructions | one form | [story](02-talking-to-models/02-prompts/docs/explained.md) · [animation](02-talking-to-models/02-prompts/docs/animation.html) |
| [03-structured-answers-v1](02-talking-to-models/03-structured-answers-v1/README.md) | An invoice becomes a Java record | plain Java | [story](02-talking-to-models/03-structured-answers-v1/docs/explained.md) · [animation](02-talking-to-models/03-structured-answers-v1/docs/animation.html) |
| [03-structured-answers-v2](02-talking-to-models/03-structured-answers-v2/README.md) | An invoice becomes a Java record | with a library | [story](02-talking-to-models/03-structured-answers-v2/docs/explained.md) · [animation](02-talking-to-models/03-structured-answers-v2/docs/animation.html) |
| [04-chat-and-streaming](02-talking-to-models/04-chat-and-streaming/README.md) | A travel desk that remembers, and answers word by word | one form | [story](02-talking-to-models/04-chat-and-streaming/docs/explained.md) · [animation](02-talking-to-models/04-chat-and-streaming/docs/animation.html) |
| [05-saving-calls](02-talking-to-models/05-saving-calls/README.md) | The same questions every day: answer from memory | one form | [story](02-talking-to-models/05-saving-calls/docs/explained.md) · [animation](02-talking-to-models/05-saving-calls/docs/animation.html) |
| [06-choosing-a-model](02-talking-to-models/06-choosing-a-model/README.md) | Which model for which job: quality, speed, price, memory | one form | [story](02-talking-to-models/06-choosing-a-model/docs/explained.md) · [animation](02-talking-to-models/06-choosing-a-model/docs/animation.html) |

## 3. Answers from your own documents

The model has never read the company's papers. This is how it gets to know them.

| Project | Worked example | How | |
| --- | --- | --- | --- |
| [01-embedding-search-v1](03-your-own-documents/01-embedding-search-v1/README.md) | Find the recipe by its meaning, not by its words | plain Java | [story](03-your-own-documents/01-embedding-search-v1/docs/explained.md) · [animation](03-your-own-documents/01-embedding-search-v1/docs/animation.html) |
| [01-embedding-search-v2](03-your-own-documents/01-embedding-search-v2/README.md) | Find the recipe by its meaning, not by its words | with a library | [story](03-your-own-documents/01-embedding-search-v2/docs/explained.md) · [animation](03-your-own-documents/01-embedding-search-v2/docs/animation.html) |
| [02-embeddings-inside-java](03-your-own-documents/02-embeddings-inside-java/README.md) | The same search with no other program running | with a library | [story](03-your-own-documents/02-embeddings-inside-java/docs/explained.md) · [animation](03-your-own-documents/02-embeddings-inside-java/docs/animation.html) |
| [03-splitting-documents](03-your-own-documents/03-splitting-documents/README.md) | A manual, cut so that no answer is torn apart | plain Java | [story](03-your-own-documents/03-splitting-documents/docs/explained.md) · [animation](03-your-own-documents/03-splitting-documents/docs/animation.html) |
| [04-vector-index-v1](03-your-own-documents/04-vector-index-v1/README.md) | A hundred thousand texts, searched in no time | plain Java | [story](03-your-own-documents/04-vector-index-v1/docs/explained.md) · [animation](03-your-own-documents/04-vector-index-v1/docs/animation.html) |
| [04-vector-index-v2](03-your-own-documents/04-vector-index-v2/README.md) | A hundred thousand texts, searched in no time | with a library | [story](03-your-own-documents/04-vector-index-v2/docs/explained.md) · [animation](03-your-own-documents/04-vector-index-v2/docs/animation.html) |
| [05-answers-from-documents-v1](03-your-own-documents/05-answers-from-documents-v1/README.md) | The staff handbook answers, and names the page | plain Java | [story](03-your-own-documents/05-answers-from-documents-v1/docs/explained.md) · [animation](03-your-own-documents/05-answers-from-documents-v1/docs/animation.html) |
| [05-answers-from-documents-v2](03-your-own-documents/05-answers-from-documents-v2/README.md) | The staff handbook answers, and names the page | with a library | [story](03-your-own-documents/05-answers-from-documents-v2/docs/explained.md) · [animation](03-your-own-documents/05-answers-from-documents-v2/docs/animation.html) |
| [05-answers-from-documents-v3](03-your-own-documents/05-answers-from-documents-v3/README.md) | The staff handbook answers, and names the page | with Spring AI | [story](03-your-own-documents/05-answers-from-documents-v3/docs/explained.md) · [animation](03-your-own-documents/05-answers-from-documents-v3/docs/animation.html) |
| [06-better-retrieval](03-your-own-documents/06-better-retrieval/README.md) | Words and meaning together, then sorted again | with a library | [story](03-your-own-documents/06-better-retrieval/docs/explained.md) · [animation](03-your-own-documents/06-better-retrieval/docs/animation.html) |
| [07-evaluation](03-your-own-documents/07-evaluation/README.md) | Is the new version really better? Count it | one form | [story](03-your-own-documents/07-evaluation/docs/explained.md) · [animation](03-your-own-documents/07-evaluation/docs/animation.html) |

## 4. Agents

A model that may use the methods of a Java program.

| Project | Worked example | How | |
| --- | --- | --- | --- |
| [01-tool-use-v1](04-agents/01-tool-use-v1/README.md) | Ask for the stock, and a Java method answers | plain Java | [story](04-agents/01-tool-use-v1/docs/explained.md) · [animation](04-agents/01-tool-use-v1/docs/animation.html) |
| [01-tool-use-v2](04-agents/01-tool-use-v2/README.md) | Ask for the stock, and a Java method answers | with a library | [story](04-agents/01-tool-use-v2/docs/explained.md) · [animation](04-agents/01-tool-use-v2/docs/animation.html) |
| [02-agent-loop-v1](04-agents/02-agent-loop-v1/README.md) | An order goes wrong, and the agent repairs it step by step | plain Java | [story](04-agents/02-agent-loop-v1/docs/explained.md) · [animation](04-agents/02-agent-loop-v1/docs/animation.html) |
| [02-agent-loop-v2](04-agents/02-agent-loop-v2/README.md) | An order goes wrong, and the agent repairs it step by step | with a library | [story](04-agents/02-agent-loop-v2/docs/explained.md) · [animation](04-agents/02-agent-loop-v2/docs/animation.html) |
| [03-agent-memory](04-agents/03-agent-memory/README.md) | An assistant that still knows you tomorrow | one form | [story](04-agents/03-agent-memory/docs/explained.md) · [animation](04-agents/03-agent-memory/docs/animation.html) |
| [04-tool-protocol-v1](04-agents/04-tool-protocol-v1/README.md) | The library's catalogue, open to every assistant | plain Java | [story](04-agents/04-tool-protocol-v1/docs/explained.md) · [animation](04-agents/04-tool-protocol-v1/docs/animation.html) |
| 04-tool-protocol-v2 | The library's catalogue, open to every assistant | with a library | planned |
| 05-agent-workflows-v1 | A holiday request that waits for the boss | plain Java | planned |
| 05-agent-workflows-v2 | A holiday request that waits for the boss | with a library | planned |
| 06-several-agents | A writer, a checker and one who decides | with a library | planned |
| 07-measuring-agents | It says it is done. Is it? | one form | planned |

## 5. In a real system

What changes when other people depend on it.

| Project | Worked example | How | |
| --- | --- | --- | --- |
| 01-ai-in-a-spring-service | A help desk behind a web address | with Spring AI | planned |
| 02-slow-and-broken-models | The model hangs, and the shop stays open | one form | planned |
| 03-model-from-python-in-java | Trained in Python, running inside Java | with a library | planned |
| 04-tracing-and-cost | Where did the time and the money go | with a library | planned |
| 05-tests-for-ai | A test that passes although the words differ | one form | planned |
| 06-watching-a-model | The customers change, and nobody has noticed | one form | planned |

## 6. Safety

What can go wrong, and what a Java program can do about it.

| Project | Worked example | How | |
| --- | --- | --- | --- |
| 01-prompt-injection | A letter that gives orders to the assistant | one form | planned |
| 02-invented-answers | No source, no answer | one form | planned |
| 03-personal-data | Names and numbers never leave the house | one form | planned |
| 04-red-teaming | Attack your own assistant before others do | one form | planned |

## 7. Putting it together

Larger projects that join the chapters.

| Project | Worked example | How | |
| --- | --- | --- | --- |
| 01-company-help-desk | Documents, search, tools, tests and a service in one | one form | planned |
| 02-research-agent | Finds, reads, compares, and proves every sentence | one form | planned |
