# Specification: AI from beginner to advanced

What this repository teaches, in which order, and what every project in it has to be.

**The goal:** somebody who can program, but knows nothing about AI, works through the chapters and becomes an AI programmer: able
to explain how every important kind of model works, to build a small one from nothing, and to choose, adapt, connect, measure and run
the big ones. Whatever can run on a simple computer with 8 GB of memory does, and what cannot is
taught all the same.

## 1. The courses

| Folder | Language | State |
| --- | --- | --- |
| `ai-python/` | Python | everything, from the first neuron to agents: finished |
| `ai-java/` | Java, built with Gradle | smaller: AI for Java developers, see [its plan](ai-java/PLAN.md) |

- It is **one repository** for all of AI. Machine learning is not a separate one: it is a part of AI, it has the largest chapter here, and
  the chapters after it, from neural networks to agents, are built on it.
- Both courses share this specification and the tool that makes the animations. The Java course is not a copy: it teaches what Java programmers do with AI,
  which is putting models into real applications, and links to the Python animations for the theory.
- Models are built and trained in Python, so those topics are left out in Java, and the plan says which.

## 2. How AI went from zero to hero

The chapters follow this story, because each idea was an answer to something the one before it could not do.

| When | What happened | What was still missing | Chapter |
| --- | --- | --- | --- |
| 1943–1956 | The first model of a neuron, Turing's question whether machines can think, and the Dartmouth workshop that gives AI its name | Machines and methods | 3, 5 |
| 1956–1969 | Programs that search, prove and play; the perceptron learns from examples; ELIZA chats by rules; A* finds the shortest way | One layer of neurons cannot solve even simple puzzles | 3, 5 |
| 1970s–1980s | Expert systems put the knowledge of specialists into rules, between two "AI winters" with little money and hope | Nobody can write down all the rules | 3 |
| 1986 | Backpropagation becomes widely known: networks with several layers can learn | Data and computing power | 5 |
| 1990s–2000s | Statistics takes over: support vector machines, random forests, boosting. LeNet reads digits, the LSTM remembers, Deep Blue wins at chess | People still have to choose what the model looks at | 4, 6, 7 |
| 2012 | AlexNet wins the ImageNet contest by a wide margin: deep learning on graphics chips | Very deep networks are hard to train | 6 |
| 2013–2016 | Word embeddings, attention, adversarial networks, residual networks; networks learn games, and AlphaGo beats a world-class player | Text is read one word after another, which is slow | 6, 7, 8, 10 |
| 2017–2019 | The transformer reads all words at once. BERT and the first GPT models are trained on plain text and then adapted | Every task still needs its own training | 9 |
| 2020–2021 | GPT-3 learns a task from a few examples in the question; scaling laws; diffusion makes pictures; AlphaFold predicts proteins; retrieval, CLIP and low-rank adaptation appear | Models continue text, but do not follow instructions well | 10, 11, 12 |
| 2022–2023 | Learning from human preferences, then ChatGPT; open picture and language models; tool calling | They invent facts, and cannot act | 11, 13 |
| 2024–2025 | Models that reason before they answer, first closed, then open; models for text, pictures and sound together; a common protocol for tools; coding agents | Trust, cost and measuring | 11, 12, 14 |
| 2026 | Agents move into daily work, small open models run on a laptop, and attacks on agents become a real danger | This is where you come in | 14, 15, 16 |

A chapter begins with its part of this story in simple words. The last row is brought up to date when a chapter is written.

## 3. The way through

| | Chapter | Topics | Projects |
| ---: | --- | ---: | ---: |
| 1 | Python for AI | 4 | 5 |
| 2 | The mathematics | 8 | 9 |
| 3 | Classic AI | 12 | 12 |
| 4 | Machine learning | 20 | 39 |
| 5 | Neural networks | 10 | 16 |
| 6 | Seeing | 6 | 8 |
| 7 | Words and sequences | 7 | 12 |
| 8 | Learning by trying | 7 | 9 |
| 9 | Transformers | 10 | 18 |
| 10 | Making pictures | 6 | 8 |
| 11 | Large language models | 17 | 28 |
| 12 | Hearing, seeing and speaking | 5 | 5 |
| 13 | Building with models | 13 | 20 |
| 14 | Agents | 11 | 18 |
| 15 | Running AI for real | 10 | 16 |
| 16 | Trust and safety | 8 | 13 |
| 17 | Putting it together | 5 | 5 |
| | **All** | **159** | **241** |

- **Zero:** chapters 1 to 3. **Beginner:** 4 and 5. **Intermediate:** 6 to 10. **Advanced:** 11 and 12. **AI programmer:** 13 to 16.
  **Hero:** 17.
- Whoever wants to build something soon can take 1, 2, 4, 5, 9, 13 and 14 first, and the others afterwards.
- The number of projects is a plan. A topic may get a form more or less when it is written.

## 4. Folders and names

- `ai-python/04-machine-learning/02-linear-regression-v1/`: chapters are numbered, and topics are numbered inside their chapter, in
  the order that makes sense to a learner.
- A topic with several forms gets a suffix, in this order. A topic has only the forms that make sense, they are counted without gaps,
  and one with a single form has no suffix.

| Form | What it shows |
| --- | --- |
| by hand | every step written out, so it can be read and counted: plain Python, with NumPy only where lists would be too slow |
| library | the same with the tool used at work, checked against the form before it |

- There are never more than these two forms, to keep the course simple.
- Every project stands alone. It shares no code with another one. Only the installed libraries are shared.

## 5. One connected story

- Each project follows one example from the real world, from start to finish. Each solution leads to the next problem.
- **Nothing is numbered.** There is no "1st demo", "2nd demo", "3rd demo", no "demo one", and no acts or parts: not in code or
  comments, printed output, documents, diagrams, animations, narration, slides, video chapters or file names. A section has a title that
  says what happens in it.
- No version numbers in anything printed, shown or spoken: neither of a tool or language, nor a project's own `-v1`. The name of a
  model that has a number in it is a name, and may be used where the model itself is the subject.
- The wording is simple. A beginner understands it the first time. A new word, and every formula, is explained where it first
  appears: first the picture, then the numbers, then the words, and the formula last.

## 6. Best, average and worst case

Every project discusses the best, average and worst case, and says when each one happens. The numbers are counted or measured by the demo.

- **Time and space:** for learning and for answering, with the size of the data, the number of weights and the length of the text.
  For models: how much memory the weights need, and what an answer costs.
- **Quality:** good data, usual data and bad data. Every model is compared with something very simple, such as always giving the most
  common answer, and is measured on data it has never seen.
- **Limits:** when it fails, and when something simpler is the better choice.

## 7. Code

- Python with type hints. Names are the ones used in textbooks and papers. The important paper or book is named in the README.
- Every project has the model or method, a demo that tells the story, and tests for all behaviour and edge cases. What the demo prints
  is tested too. A file has one task, and is short enough to read in one go.
- **The same result every time:** random numbers start from a fixed seed. Where a graphics chip or a language model may differ a little,
  the test checks a range or a property, never exact words.
- **Tests need no internet, no key and no money.** A language model is replaced by a small stand-in that answers from a list. A separate,
  optional run uses the real one.
- **Models:** every project works with a free, open model on this computer. Paid services are optional, behind the same small interface.
  Keys come from environment variables, and are never written into a file of the repository.
- **Data:** small, made by the project itself or free to use, with source and licence in the README. No personal data.
- Weights, downloads and data sets above one megabyte are not committed. A script fetches them, with a fixed version and a checksum.
- Security is part of the subject: text from outside is never trusted, and a tool of an agent may do only what it needs.

### Versions

Stable releases close to the latest, looked up when a chapter is started and pinned in a lock file. No betas. Looked up on 29 December 2026:

| For | Library | Release |
| --- | --- | --- |
| Language | Python | 3.14 |
| Numbers, tables, charts | NumPy, pandas, Matplotlib | 2.6.0, 3.1.2, 3.11.2 |
| Machine learning | scikit-learn, XGBoost | 1.10.0, 3.5.0 |
| Deep learning | PyTorch | 2.16.0 |
| Models | Transformers, Tokenizers, PEFT, TRL, Diffusers | 5.27.1, 1.0.1, 0.22.0, 1.21.0, 0.44.0 |
| Learning by trying | Gymnasium | 1.4.0 |
| Search by meaning | sentence-transformers, Faiss | 6.3.0, 1.16.1 |
| Agents | MCP SDK, LangGraph | 2.4.1, 1.3.6 |
| Serving | FastAPI, ONNX Runtime | 0.170.3, 1.32.0 |
| Local models | Ollama | 0.40.25 |
| Tests and checks | pytest, Ruff, mypy, uv | 9.2.0, 0.17.8, 2.5.0, 0.14.0 |
| Java, later | LangChain4j, Spring AI, Deep Java Library, ONNX Runtime, MCP SDK | 1.25.1, 2.1.1, 0.42.0, 1.32.0, 2.2.1 |

## 8. Simple to run, on 8 GB of memory

**Whatever can run on an ordinary computer with 8 GB of memory does**, on the normal processor, without a graphics chip. A topic that does
not fit is made smaller, if the small one still shows the real effect. If not, it is a project for a bigger machine, described below. No
topic is left out because of its size.

| Limit | At most |
| --- | --- |
| Memory of a project while it runs | 1 GB in most chapters, 2.5 GB where a language, picture or speech model runs |
| Time of a demo | about one minute |
| Time of a project's tests | about thirty seconds |
| A ready-made model | about 1.5 GB as a file: small, compressed, up to about 2 billion weights |
| Data for a project | 50 MB |

- **One setup for the whole course**, `./setup.sh`. The big libraries are only installed when a chapter needs them, from chapter 5 on.
- **Two commands for every project**, always the same: `./run.sh` and `./test.sh`.
- No containers, no cloud, no account and no database server. What needs a store uses a file.
- One project and one model at a time. The model is taken out of memory at the end.
- A test in the tools measures the memory and time of every demo, and fails above the limits. The README of a project shows both.
- Longer training is a separate command. Its small result is saved, so that the demo is quick.
- Our own models are tiny, and still show the real effect.
- As few libraries as possible: what is easy to write in a few lines is written, not installed.

### Projects for a bigger machine

Some things cannot run on one ordinary computer, such as a very big open model, or training on many graphics chips. They are **complete
projects like all others**: the concept, the code, the story, the narrated animation with its audio switch and themes, best, average and worst
case, and the documents. In addition:

- The README begins with a box, **"Needs a bigger machine"**. It names the memory, the graphics chips and their memory, the disk space, the
  time and roughly the cost, says why 8 GB is not enough with the numbers worked out, and gives the date on which they were looked up.
- The real code is there, with the command to run it on such a machine. `./run.sh` checks the computer first. If it is too small, it says
  kindly what is missing, starts nothing heavy, and downloads nothing.
- On a small computer `./run.sh` still shows what it can: the calculation of memory, time and cost, and where possible the same steps with
  tiny numbers.
- `./test.sh` runs everywhere, and tests those parts.
- What has not been run is never shown as if it had been. Numbers from others carry their source, and the README says plainly:
  "not run on our machine".
- The index marks these projects.

Expected so far: `running-a-very-big-model`, `training-on-many-machines` and `serving-on-many-graphics-chips`. Others may turn out to belong
here when they are written, for example in the chapters on pictures and video.

## 9. The models to know

Chapter 11 compares these families: who makes them, whether the weights are open, the licence, the sizes, what they are good at and what
they cost. Names and numbers change every few months, so they are looked up when the chapter is written, and each table carries its date.

| Kind | Families |
| --- | --- |
| Closed, used as a service | GPT, Claude, Gemini, Grok |
| Open weights | Llama, Qwen, Gemma, Mistral, DeepSeek, Phi, gpt-oss, GLM, Kimi |
| Text in, numbers out | BERT and its relatives, sentence embeddings, rerankers |
| Pictures and video | Stable Diffusion, FLUX, vision transformers, YOLO, Segment Anything |
| Sound | Whisper, Piper |
| Text and pictures together | CLIP, open vision-language models |

Choosing one is a skill of its own: task, quality on your own test, speed, price, memory, privacy and licence, in a table with reasons.

## 10. Animations

- Every project has a narrated animation, `docs/animation.html`, that draws the real numbers step by step: a line that moves towards the
  points, weights that change, words that look at each other.
- **Every** animation has a switch that turns the audio on and off.
- **Amy speaks every narration, unless the listener chooses another voice.** A list on the page also offers the voices of the listener's own
  device, and remembers the choice.
- Every animation has at least the themes light, medium and dark.
- The narration tells the same connected story as the demo, and what it shows is what the demo really prints.
- The recorded clips are not in this repository, so that it stays small. `tools/voices.py` makes them, and the page fetches them from the website.
  Only Amy is recorded, and in one format, to save storage. The format plays on every usual system: Windows, macOS, Linux, Android and iOS.
  Only when they cannot be reached does the voice of the browser speak, and the page says so.
- One tool in `tools/` makes all pages for both languages from one story for each topic, and checks every page for the switch, the
  themes and a voice for every step. The voice is a free one that runs on this computer.

### Clear with the ears alone

The aim is the easiest course there is. **Somebody who only listens, without looking at anything, understands everything.** The picture adds to
it, and is never needed. This holds for every animation, and for every video made from it later.

- Each story begins with a situation that everybody knows, and a question. The new idea is the answer to it.
- The narration says what the picture shows: the names, the numbers and what changes. It never says "as you can see", "here", or "the red
  one", and never points at the screen.
- One idea in a sentence, and one new idea in a step. Short sentences, everyday words, and no sentence with more than thirty words.
- A new word is explained in the sentence in which it first appears, first by the everyday picture and then by its name.
- Small, round numbers that can be followed in the head. The result is said again before it is used.
- Formulas and code are spoken as words: "the error, multiplied by itself", not signs. No signs, no brackets, no abbreviations that were not
  explained.
- Each step takes up where the last one ended, and says why the next one is needed. A question is asked before its answer is given.
- Common misunderstandings are named and put right.
- The last step sums up the whole idea in a few sentences that can be remembered.
- **No version of any software is spoken or shown** in an animation or video. Versions are only in the code base.
- The tool checks what can be checked: signs, pointing words, versions, numbered parts, the length of sentences and the summing up.

## 11. Documents and videos

- `README.md`: what it is, the example, how to run it, best, average and worst case, the code, common mistakes, when to use it and when not.
- `docs/<name>-explained.md`: the story with a picture for each step. Also exercises with answers.
- `docs/how-to-run.md`, `docs/how-to-run.html` and `docs/how-to-run.pdf`: **how to run this project, step by step**, for every project and every form of
  it. All three say the same: what you need, getting the course, the setup, going to the folder, the demo and what it prints, the tests, the
  animation, changing something, what to do when something goes wrong, and the commands for Windows. If a project needs more, such as a
  model to download or a program to start, its own steps stand there too, with the size of the download. A project for a bigger machine says
  what that machine needs, and what runs on a small one. One tool writes all three from one source, and the README links to them.
- A video is made only when it is asked for. It uses the same story and follows the same rules for the ears. It lives in `video/`, next to `docs/` and not inside it.
- Each course has an `index.md` with every project, in order, and what is ready.

## 12. Way of working

- One project after another is finished completely, in learning order: code, tests, animation, voice and documents. Each has its own commit,
  on the branch `draft`.
- All tests pass before anything is committed. Rendered audio and video are not committed.
- Commits and pushes carry no co-author line, and do not mention that a tool helped to write them.
- `README.md` at the top stays short.

## 13. When a project is finished

1. Its code, demo and tests exist and pass, without warnings, on this computer and without the internet. For a bigger machine, this holds for the
   parts that can run here.
2. The demo tells one connected story, with nothing numbered and no version numbers.
3. It stays inside the limits for memory and time of section 8, measured, or it is marked as a project for a bigger machine and says what it
   needs.
4. Its narration is clear with the ears alone.
5. Best, average and worst case are there: time, space and quality, against a very simple rival.
6. Its animation has a voice for every step, the audio switch, the list of voices and the three themes.
7. Its page about running it exists as Markdown, HTML and PDF, and its commands work.
8. Its documents are written, sources and licences are named, the index links to it, and no link is broken.

## 14. All topics, in order

### 1. Python for AI

The tools, as far as this course needs them. Nothing is assumed except that you have programmed before. Folder `01-python-for-ai/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-python-basics` | A small shop's sales, read, added up and printed | one form |
| `02-arrays-with-numpy` | A photo as a grid of numbers, made brighter and cropped | by hand |
| `03-tables-with-pandas` | A year of weather records, cleaned and grouped by month | by hand · library |
| `04-charts` | The same weather, as pictures that tell the truth and as ones that mislead | one form |

### 2. The mathematics

Only what the later chapters use, always counted on a small example first. Folder `02-mathematics/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-vectors-and-similarity` | Which two friends like the same films | by hand |
| `02-matrices` | A recipe book: ingredients for any number of guests | by hand |
| `03-slopes-and-gradients` | Walking down a foggy hill to the valley | by hand |
| `04-gradient-descent` | Finding the best price for lemonade | by hand |
| `05-probability` | A doctor's test: how sure is a positive result | by hand |
| `06-distributions-and-sampling` | How long will the bus take | by hand |
| `07-statistics` | Is the new web page better, or was it luck | by hand · library |
| `08-information-and-entropy` | Guessing an animal with as few questions as possible | by hand |

### 3. Classic AI

Before machines learned, people wrote the rules and let the machine search. Folder `03-classic-ai/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-state-space-search` | The way out of a maze | by hand |
| `02-a-star-search` | The shortest drive between two towns | by hand |
| `03-game-playing` | Noughts and crosses that never loses | by hand |
| `04-local-search` | A timetable with as few clashes as possible | by hand |
| `05-constraint-satisfaction` | Colouring a map, and solving a sudoku | by hand |
| `06-logic-and-inference` | A detective who draws conclusions | by hand |
| `07-expert-system` | A mechanic's rules for a car that will not start | by hand |
| `08-planning` | A robot that packs a suitcase | by hand |
| `09-knowledge-graph` | Who is related to whom in a big family | by hand |
| `10-rule-based-chatbot` | A listener that turns your words into questions | by hand |
| `11-genetic-algorithm` | Packing a rucksack by evolution | by hand |
| `12-uncertain-reasoning` | Did it rain, or was the sprinkler on | by hand |

### 4. Machine learning

The rules are no longer written; they are found in examples. Folder `04-machine-learning/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-learning-from-examples` | Training, validation and test data: an exam with unseen questions | by hand · library |
| `02-linear-regression` | The price of a flat from its size | by hand · library |
| `03-overfitting-and-regularisation` | A student who learns the answers by heart | by hand · library |
| `04-logistic-regression` | Will this customer leave | by hand · library |
| `05-measuring-a-classifier` | A smoke alarm: missed fires against false alarms | by hand · library |
| `06-nearest-neighbours` | Which fruit is this | by hand · library |
| `07-naive-bayes` | Sorting out spam mail | by hand · library |
| `08-decision-tree` | Should we play tennis today | by hand · library |
| `09-random-forest` | Asking a crowd of advisers | by hand · library |
| `10-gradient-boosting` | Each helper corrects the one before | by hand · library |
| `11-support-vector-machine` | The widest street between two villages | by hand · library |
| `12-k-means-clustering` | Where to put three stalls in a town | by hand · library |
| `13-other-clustering` | Counting villages by their lights at night | by hand · library |
| `14-mixture-models` | Two kinds of feet behind one curve | by hand · library |
| `15-principal-components` | A shadow that shows the most | by hand · library |
| `16-anomaly-detection` | The odd payment on a card | by hand · library |
| `17-recommender` | Films for people like you | by hand · library |
| `18-time-series-forecast` | Ice cream sales next week | by hand · library |
| `19-features-and-pipelines` | From a messy table to a model that can be trusted | library |
| `20-model-selection` | Choosing fairly between many models | by hand · library |

### 5. Neural networks

Many small, simple units that learn together. Folder `05-neural-networks/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-perceptron` | One neuron that says yes or no | by hand |
| `02-multilayer-network` | The puzzle one neuron cannot solve | by hand |
| `03-backpropagation` | Who is to blame for the mistake | by hand |
| `04-automatic-gradients` | A small engine that works out every slope by itself | by hand · library |
| `05-activations-and-starting-values` | Why some networks never begin to learn | by hand · library |
| `06-optimisers` | Different ways down the same hill | by hand · library |
| `07-training-loop` | Reading handwritten digits | by hand · library |
| `08-dropout-and-normalisation` | A team that does not depend on one player | by hand · library |
| `09-deep-learning-framework` | The same network with tensors on the graphics chip | library |
| `10-graph-network` | Guessing interests from friendships | by hand · library |

### 6. Seeing

Networks that look at pictures. Folder `06-vision/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-convolution` | A small window that slides over a photo | by hand · library |
| `02-convolutional-network` | Handwritten digits, much better | by hand · library |
| `03-residual-network` | A shortcut that makes very deep networks work | library |
| `04-transfer-learning` | A model that already knows pictures learns your pets | library |
| `05-object-detection` | Where are the cars in the street | library |
| `06-segmentation` | Which pixels are road | library |

### 7. Words and sequences

Language and other things that come in order, before the transformer. Folder `07-sequences/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-text-to-numbers` | Which news article is about what | by hand · library |
| `02-n-gram-language-model` | A phone that guesses the next word | by hand |
| `03-word-embeddings` | Words that are used alike lie close together | by hand · library |
| `04-recurrent-network` | Reading a sentence with a memory | by hand · library |
| `05-long-short-term-memory` | A memory that decides what to keep | by hand · library |
| `06-sequence-to-sequence` | Translating dates into one format | library |
| `07-attention` | Looking back at the right word | by hand · library |

### 8. Learning by trying

No examples, only rewards. Folder `08-reinforcement-learning/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-bandits` | Which of three cafes is best | by hand |
| `02-value-iteration` | A robot on a small grid with a hole | by hand |
| `03-q-learning` | A taxi that learns its town | by hand |
| `04-deep-q-network` | Balancing a pole | library |
| `05-policy-gradients` | Learning the habit directly | by hand · library |
| `06-actor-critic` | A player and a coach | library |
| `07-tree-search-and-self-play` | A game learned only by playing against itself | by hand · library |

### 9. Transformers

The design behind today's models, built piece by piece. Folder `09-transformers/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-tokeniser` | Cutting text into useful pieces | by hand · library |
| `02-self-attention` | Every word looks at every other word | by hand · library |
| `03-many-heads` | Several readers, each looking for something else | by hand · library |
| `04-positions` | The same words in another order | by hand · library |
| `05-transformer-block` | The brick that is stacked | by hand · library |
| `06-encoder-model` | Filling in the missing word | library |
| `07-decoder-model` | A tiny model that writes short stories | by hand · library |
| `08-choosing-the-next-word` | Careful or adventurous writing | by hand · library |
| `09-remembering-earlier-work` | Why the second word comes faster than the first | by hand · library |
| `10-vision-transformer` | A picture read as a row of tiles | library |

### 10. Making pictures

Models that create something new. Folder `10-generative-models/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-autoencoder` | Squeezing a digit through a narrow door | by hand · library |
| `02-variational-autoencoder` | Digits that nobody ever wrote | library |
| `03-adversarial-network` | A forger against an expert | library |
| `04-diffusion` | Taking noise away, a little at a time | by hand · library |
| `05-flow-matching` | The straight way from noise to a picture | library |
| `06-pictures-from-words` | Telling the model what to draw | library |

### 11. Large language models

How a big model is made, from raw text to one that reasons. Folder `11-language-models/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-training-data` | Cleaning a pile of web pages | by hand · library |
| `02-pretraining` | A small model trained from nothing on this computer | library |
| `03-scaling-laws` | Bigger model or more text | by hand · library |
| `04-mixture-of-experts` | Only the right specialists answer | by hand · library |
| `05-long-texts` | Reading a whole book at once | by hand · library |
| `06-state-space-models` | A reader that needs no looking back | by hand · library |
| `07-running-an-open-model` | A real model on this computer, without the internet | library |
| `08-running-a-very-big-model` | The same questions for a model that fills several graphics chips | library |
| `09-instruction-tuning` | From finishing sentences to answering questions | library |
| `10-low-rank-adaptation` | A small add-on instead of a new model | by hand · library |
| `11-learning-from-preferences` | Which of two answers do people like better | library |
| `12-direct-preference-training` | The same without a separate judge | by hand · library |
| `13-reasoning-models` | Thinking before answering, and rewards for right answers | library |
| `14-distillation` | A big teacher and a small pupil | by hand · library |
| `15-quantisation` | The same model in a quarter of the memory | by hand · library |
| `16-speculative-decoding` | A quick helper guesses, the big model checks | by hand · library |
| `17-measuring-language-models` | A fair exam for a model | by hand · library |

### 12. Hearing, seeing and speaking

One model for text, pictures, sound and video. Folder `12-multimodal/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-pictures-and-words-together` | Searching photos with a sentence | library |
| `02-vision-language-model` | Asking questions about a receipt | library |
| `03-speech-recognition` | Writing down a voice message | library |
| `04-speech-synthesis` | Reading a story aloud | library |
| `05-video-and-world-models` | Guessing what happens next in a small world | library |

### 13. Building with models

What an AI programmer does every day. Folder `13-ai-engineering/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-calling-a-model` | One program for local models and for paid services | library |
| `02-prompts` | The same question, asked badly and well | library |
| `03-structured-answers` | An invoice turned into clean data | library |
| `04-embedding-search` | Finding a recipe by meaning | by hand · library |
| `05-vector-index` | Finding it among a million, without looking at all | by hand · library |
| `06-splitting-documents` | Cutting a manual into pieces that make sense | by hand · library |
| `07-answers-from-documents` | A help desk that quotes its source | by hand · library |
| `08-better-retrieval` | Two kinds of search, and a second look at the results | by hand · library |
| `09-graph-retrieval` | Questions that need several documents | library |
| `10-context-engineering` | What to put in front of the model, and what to leave out | library |
| `11-evaluation` | Knowing whether a change made it better | by hand · library |
| `12-saving-calls` | Not paying twice for the same question | by hand · library |
| `13-fine-tune-or-retrieve` | The same task, solved three ways and compared | library |

### 14. Agents

Models that use tools and work towards a goal. Folder `14-agents/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-tool-use` | A model that can use a calculator and a calendar | by hand · library |
| `02-agent-loop` | Think, act, look at the result | by hand · library |
| `03-agent-memory` | An assistant that remembers last week | by hand · library |
| `04-agent-planning` | Planning a trip, and changing the plan | library |
| `05-tool-protocol` | Tools that any assistant can plug in: a server and a client of the Model Context Protocol | by hand · library |
| `06-agent-workflows` | A process with fixed steps and a person who approves | by hand · library |
| `07-several-agents` | A writer, a checker and a coordinator | library |
| `08-coding-agent` | Repairing a small program until its tests pass | by hand · library |
| `09-computer-use` | Filling in a form on a test page | library |
| `10-prompt-injection` | A letter with hidden orders, and how to stay safe | library |
| `11-measuring-agents` | Did it reach the goal, and what did it cost | by hand · library |

### 15. Running AI for real

From a notebook to a service that people rely on. Folder `15-production/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-experiment-tracking` | Which settings gave that good result | by hand · library |
| `02-data-versions-and-checks` | The day the data changed | by hand · library |
| `03-serving-a-model` | A model behind a web address | library |
| `04-batching-and-streaming` | Many visitors at the same time | by hand · library |
| `05-watching-a-model` | Noticing that the world has changed | by hand · library |
| `06-tracing-and-cost` | What did this answer cost | by hand · library |
| `07-tests-for-ai` | A change that may not make things worse | library |
| `08-training-on-many-machines` | How work is shared, shown on one computer | by hand · library |
| `09-serving-on-many-graphics-chips` | A thousand visitors and one very big model | library |
| `10-small-devices` | The same model on a phone-sized budget | library |

### 16. Trust and safety

What can go wrong, how to measure it, and what to do. Folder `16-trust/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-fairness` | A loan model that treats two groups differently | by hand · library |
| `02-explaining-a-decision` | Why was I turned down | by hand · library |
| `03-fooled-models` | A panda that becomes something else | by hand · library |
| `04-privacy` | Learning from data without giving it away | by hand · library |
| `05-invented-answers` | Noticing when a model makes things up | library |
| `06-looking-inside` | What a single unit has learned | by hand · library |
| `07-red-teaming` | Attacking your own assistant before others do | library |
| `08-rules-and-licences` | What may be built, with whose data and models | one form |

### 17. Putting it together

Larger projects that join the chapters. Folder `17-capstones/`.

| Topic | Worked example | Forms |
| --- | --- | --- |
| `01-tiny-assistant-from-nothing` | Tokeniser, training, tuning and chat, all your own | one form |
| `02-company-help-desk` | Documents, retrieval, evaluation and service | one form |
| `03-research-agent` | Finds, reads, compares and cites | one form |
| `04-voice-assistant` | Hears, thinks, uses tools and speaks, all on this computer | one form |
| `05-game-master` | Self-play, a language model and a picture maker in one game | one form |

## 15. Where things stand

| | Python | Java |
| --- | --- | --- |
| Specification | ready | ready |
| Topics finished | 159 of 159 | 18 of 36 |
