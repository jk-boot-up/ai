# AI for Java developers: the plan

**47 projects on 36 topics, in 7 chapters.**

## What this course is

It is not the Python course once more. Models are built and trained in Python, and the [Python course](../ai-python/index.md) teaches that. This course teaches what
Java programmers do with AI: put models into real applications, with their own documents, tools, tests and safety. Each project links to the Python
animation with its theory.

It is for somebody who knows Java. Nothing about AI is assumed.

## The rules

Those of [SPEC.md](../SPEC.md), as for Python: one connected story, nothing numbered in it, best, average and worst case, tests, Amy as the voice with a list of other voices, audio on and off, light,
medium and dark, and a page on how to run it as Markdown, HTML and PDF. In addition:

- **Java 25 and Gradle**, with one wrapper and one list of libraries for the whole course, pinned to stable releases close to the latest. Each project still runs alone.
- **It runs on 8 GB.** The model is the same small one as in Python. Its recorded answers are part of the project, so that demo and tests run without it, and
  `LIVE=1` asks the real one.
- **No account and no key.** A model on the internet is explained, and never needed.
- **Form by form:** first plain Java, to see what happens; then LangChain4j; Spring AI only where a Spring application would really do it.
- **No new voice repository.** The recordings go to `ai-voices`, about 45 MB more.

## The projects

### How it works inside

Just enough from scratch, in plain Java, so that nothing later feels like magic. Folder `01-how-it-works/`.

| Project | Worked example | Form | The theory, in Python |
| --- | --- | --- | --- |
| `01-one-neuron` | Will this customer come back? One neuron learns it | plain Java | [01-perceptron](../ai-python/05-neural-networks/01-perceptron) |
| `02-small-network` | A small network learns what one neuron cannot | plain Java | [03-backpropagation](../ai-python/05-neural-networks/03-backpropagation) |
| `03-next-word` | A tiny model that guesses the next word of a recipe | plain Java | [07-sequences](../ai-python/07-sequences) |
| `04-attention` | Which words of a sentence look at each other | plain Java | [02-self-attention-v1](../ai-python/09-transformers/02-self-attention-v1) |

### Talking to models

A language model as one more service that a Java program calls. Folder `02-talking-to-models/`.

| Project | Worked example | Form | The theory, in Python |
| --- | --- | --- | --- |
| `01-calling-a-model-v1` | A shop's first question to a model on this computer | plain Java | [01-calling-a-model](../ai-python/13-ai-engineering/01-calling-a-model) |
| `01-calling-a-model-v2` | A shop's first question to a model on this computer | LangChain4j or another usual library | [01-calling-a-model](../ai-python/13-ai-engineering/01-calling-a-model) |
| `01-calling-a-model-v3` | A shop's first question to a model on this computer | Spring AI | [01-calling-a-model](../ai-python/13-ai-engineering/01-calling-a-model) |
| `02-prompts` | The same complaint, sorted with worse and better instructions | one form | [02-prompts](../ai-python/13-ai-engineering/02-prompts) |
| `03-structured-answers-v1` | An invoice becomes a Java record | plain Java | [03-structured-answers](../ai-python/13-ai-engineering/03-structured-answers) |
| `03-structured-answers-v2` | An invoice becomes a Java record | LangChain4j or another usual library | [03-structured-answers](../ai-python/13-ai-engineering/03-structured-answers) |
| `04-chat-and-streaming` | A travel desk that remembers, and answers word by word | one form | [10-context-engineering](../ai-python/13-ai-engineering/10-context-engineering) |
| `05-saving-calls` | The same questions every day: answer from memory | one form | [12-saving-calls-v1](../ai-python/13-ai-engineering/12-saving-calls-v1) |
| `06-choosing-a-model` | Which model for which job: quality, speed, price, memory | one form | [17-measuring-language-models-v1](../ai-python/11-language-models/17-measuring-language-models-v1) |

### Answers from your own documents

The model has never read the company's papers. This is how it gets to know them. Folder `03-your-own-documents/`.

| Project | Worked example | Form | The theory, in Python |
| --- | --- | --- | --- |
| `01-embedding-search-v1` | Find the recipe by its meaning, not by its words | plain Java | [04-embedding-search-v1](../ai-python/13-ai-engineering/04-embedding-search-v1) |
| `01-embedding-search-v2` | Find the recipe by its meaning, not by its words | LangChain4j or another usual library | [04-embedding-search-v1](../ai-python/13-ai-engineering/04-embedding-search-v1) |
| `02-embeddings-inside-java` | The same search with no other program running | LangChain4j or another usual library | [04-embedding-search-v2](../ai-python/13-ai-engineering/04-embedding-search-v2) |
| `03-splitting-documents` | A manual, cut so that no answer is torn apart | plain Java | [06-splitting-documents-v1](../ai-python/13-ai-engineering/06-splitting-documents-v1) |
| `04-vector-index-v1` | A hundred thousand texts, searched in no time | plain Java | [05-vector-index-v1](../ai-python/13-ai-engineering/05-vector-index-v1) |
| `04-vector-index-v2` | A hundred thousand texts, searched in no time | LangChain4j or another usual library | [05-vector-index-v1](../ai-python/13-ai-engineering/05-vector-index-v1) |
| `05-answers-from-documents-v1` | The staff handbook answers, and names the page | plain Java | [07-answers-from-documents-v1](../ai-python/13-ai-engineering/07-answers-from-documents-v1) |
| `05-answers-from-documents-v2` | The staff handbook answers, and names the page | LangChain4j or another usual library | [07-answers-from-documents-v1](../ai-python/13-ai-engineering/07-answers-from-documents-v1) |
| `05-answers-from-documents-v3` | The staff handbook answers, and names the page | Spring AI | [07-answers-from-documents-v1](../ai-python/13-ai-engineering/07-answers-from-documents-v1) |
| `06-better-retrieval` | Words and meaning together, then sorted again | LangChain4j or another usual library | [08-better-retrieval-v1](../ai-python/13-ai-engineering/08-better-retrieval-v1) |
| `07-evaluation` | Is the new version really better? Count it | one form | [11-evaluation-v1](../ai-python/13-ai-engineering/11-evaluation-v1) |

### Agents

A model that may use the methods of a Java program. Folder `04-agents/`.

| Project | Worked example | Form | The theory, in Python |
| --- | --- | --- | --- |
| `01-tool-use-v1` | Ask for the stock, and a Java method answers | plain Java | [01-tool-use-v1](../ai-python/14-agents/01-tool-use-v1) |
| `01-tool-use-v2` | Ask for the stock, and a Java method answers | LangChain4j or another usual library | [01-tool-use-v1](../ai-python/14-agents/01-tool-use-v1) |
| `02-agent-loop-v1` | An order goes wrong, and the agent repairs it step by step | plain Java | [02-agent-loop-v1](../ai-python/14-agents/02-agent-loop-v1) |
| `02-agent-loop-v2` | An order goes wrong, and the agent repairs it step by step | LangChain4j or another usual library | [02-agent-loop-v1](../ai-python/14-agents/02-agent-loop-v1) |
| `03-agent-memory` | An assistant that still knows you tomorrow | one form | [03-agent-memory-v1](../ai-python/14-agents/03-agent-memory-v1) |
| `04-tool-protocol-v1` | The library's catalogue, open to every assistant | plain Java | [05-tool-protocol-v1](../ai-python/14-agents/05-tool-protocol-v1) |
| `04-tool-protocol-v2` | The library's catalogue, open to every assistant | LangChain4j or another usual library | [05-tool-protocol-v1](../ai-python/14-agents/05-tool-protocol-v1) |
| `05-agent-workflows-v1` | A holiday request that waits for the boss | plain Java | [06-agent-workflows-v1](../ai-python/14-agents/06-agent-workflows-v1) |
| `05-agent-workflows-v2` | A holiday request that waits for the boss | LangChain4j or another usual library | [06-agent-workflows-v1](../ai-python/14-agents/06-agent-workflows-v1) |
| `06-several-agents` | A writer, a checker and one who decides | LangChain4j or another usual library | [07-several-agents](../ai-python/14-agents/07-several-agents) |
| `07-measuring-agents` | It says it is done. Is it? | one form | [11-measuring-agents-v1](../ai-python/14-agents/11-measuring-agents-v1) |

### In a real system

What changes when other people depend on it. Folder `05-production/`.

| Project | Worked example | Form | The theory, in Python |
| --- | --- | --- | --- |
| `01-ai-in-a-spring-service` | A help desk behind a web address | Spring AI | [03-serving-a-model](../ai-python/15-production/03-serving-a-model) |
| `02-slow-and-broken-models` | The model hangs, and the shop stays open | one form | [04-batching-and-streaming-v1](../ai-python/15-production/04-batching-and-streaming-v1) |
| `03-model-from-python-in-java` | Trained in Python, running inside Java | LangChain4j or another usual library | [10-small-devices](../ai-python/15-production/10-small-devices) |
| `04-tracing-and-cost` | Where did the time and the money go | LangChain4j or another usual library | [06-tracing-and-cost-v1](../ai-python/15-production/06-tracing-and-cost-v1) |
| `05-tests-for-ai` | A test that passes although the words differ | one form | [07-tests-for-ai](../ai-python/15-production/07-tests-for-ai) |
| `06-watching-a-model` | The customers change, and nobody has noticed | one form | [05-watching-a-model-v1](../ai-python/15-production/05-watching-a-model-v1) |

### Safety

What can go wrong, and what a Java program can do about it. Folder `06-safety/`.

| Project | Worked example | Form | The theory, in Python |
| --- | --- | --- | --- |
| `01-prompt-injection` | A letter that gives orders to the assistant | one form | [10-prompt-injection](../ai-python/14-agents/10-prompt-injection) |
| `02-invented-answers` | No source, no answer | one form | [05-invented-answers](../ai-python/16-trust/05-invented-answers) |
| `03-personal-data` | Names and numbers never leave the house | one form | [04-privacy-v1](../ai-python/16-trust/04-privacy-v1) |
| `04-red-teaming` | Attack your own assistant before others do | one form | [07-red-teaming](../ai-python/16-trust/07-red-teaming) |

### Putting it together

Larger projects that join the chapters. Folder `07-capstones/`.

| Project | Worked example | Form | The theory, in Python |
| --- | --- | --- | --- |
| `01-company-help-desk` | Documents, search, tools, tests and a service in one | one form | [02-company-help-desk](../ai-python/17-capstones/02-company-help-desk) |
| `02-research-agent` | Finds, reads, compares, and proves every sentence | one form | [03-research-agent](../ai-python/17-capstones/03-research-agent) |
## Left out, on purpose

- Python for AI, the mathematics, classic AI and machine learning: the ideas are the same in every language.
- Training vision, language and picture models, reinforcement learning, and fine-tuning: this work is done in Python.
- Computer use, coding agents and planning: the Python projects show the idea, and Java would add nothing to it.

## Order of work

The chapters are built in this order. Each project is finished completely, with tests, animation and voice, before it is committed.
