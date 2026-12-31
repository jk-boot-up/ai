# How to run: Better Retrieval

**One search knows every article number, and the other one understands what is meant. Joined together, they find 15 of 16 pages. And an expensive judge does not help at all.**

This page leads you from an empty computer to the finished result. If you have run another Java project of this course before, go straight to the step "Go to the project".

## 1. What you need

- A computer with macOS or Linux. On Windows, use WSL, or the commands at the end of this page.
- 8 GB of memory, and about 1 GB of free disk space for Java, Gradle and the libraries.
- Git, and any Java from 17 on to start Gradle. If it is not the release that the course uses, Gradle fetches that one by itself. Check both like this:

```bash
java -version
git --version
```

## 2. Get the course

```bash
git clone https://github.com/jk-boot-up/ai.git
cd ai
```

## 3. Go to the project

```bash
cd ai-java/03-your-own-documents/06-better-retrieval
```

## 4. Optional: use the real models

Everything runs with recorded answers. If you want to ask questions of your own, install Ollama from ollama.com, and fetch both models once. The downloads have 1.4 GB and 45 MB.

```bash
ollama pull qwen3:1.7b
ollama pull all-minilm
LIVE=1 ./run.sh
```

## 5. Run the demo

```bash
./run.sh
```

The very first time, Gradle fetches itself and the libraries. That can take a few minutes. Then it begins like this. The whole output is in the file `expected-output.txt`.

```text
Each has a weakness
  How long does the BX-200 have to charge?                 words: right  meaning: wrong
  How long does the BX-210 have to charge?                 words: right  meaning: wrong
  How long does the BX-220 have to charge?                 words: right  meaning: right
  How long does the BX-230 have to charge?                 words: right  meaning: right
  When does the KR-7 need a new blade?                     words: right  meaning: wrong
  When does the KR-8 need a new blade?                     words: right  meaning: right
  What does E17 mean?                                      words: right  meaning: right
  What does E18 mean?                                      words: right  meaning: right
  What does E71 mean?                                      words: right  meaning: right
  What does E81 mean?                                      words: right  meaning: right
  I do not like it, can I get my money back?               words: right  meaning: right
  It is broken, who can fix it?                            words: wrong  meaning: right
  I only need a big machine once                           words: wrong  meaning: right
```

## 6. Run the tests

```bash
./test.sh
```

The last line has to say `0 failed`. The tests also check that the demo prints exactly what the documents say.

## 7. Watch and listen

Open the file `docs/animation.html` in your browser. Press Play. One switch turns the audio on and off, and two lists choose the voice and a light, a medium or a dark theme.

```bash
open docs/animation.html        # macOS
xdg-open docs/animation.html    # Linux
```

## 8. Change something

Open `src/main/java/course/betterretrieval/Demo.java`, change a number, and run the demo again. The test of the demo now fails, and that is right: the output is no longer the one from the documents. This brings the original back:

```bash
git restore .
```

To work in IntelliJ IDEA or Eclipse, open the folder `ai-java` as a Gradle project. More ideas, with answers, are in `README.md` under "Try it yourself".

## If something goes wrong

| What you see | What to do |
| --- | --- |
| `Unable to locate a Java Runtime` | Java is missing. Install a current one, for example from adoptium.net. |
| `Permission denied` | Type `bash run.sh`, or allow it once with `chmod +x run.sh test.sh ../../gradlew`. |
| `Could not resolve` a library | The first run needs the internet. After that, the project also runs without it. |
| The computer becomes very slow | Close other programs, and stop the helper of Gradle with `../../gradlew --stop`. |
| `This question is not on the tape` | You changed a question or a page. Start Ollama, and run it with `LIVE=1`. |

## On Windows without WSL

In PowerShell, from the folder `ai`. The course itself was tested on macOS only.

```bash
cd ai-java\03-your-own-documents\06-better-retrieval
..\..\gradlew.bat -q run
..\..\gradlew.bat test
```

The same page as [HTML](how-to-run.html) and as [PDF](how-to-run.pdf). [Back to the project](../README.md)
