# How to run: Saving Calls

**A swimming pool gets the same questions every day. Remembering the answers saves money, until somebody is sent to a closed door on Sunday.**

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
cd ai-java/02-talking-to-models/05-saving-calls
```

## 4. Optional: use the real model

Everything runs with recorded answers. If you want to ask the real model yourself, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB.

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
Always asking
  What does a ticket cost?         A ticket costs 6 euros for adults and 3 euros for children.
  When do you open on Saturday?    You open on Saturday from 9 to 20.
  what does a ticket cost          A ticket costs 6 euros for adults and 3 euros for children.
  Are dogs allowed?                Dogs are not allowed.
  10 questions, 10 calls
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

Open `src/main/java/course/savingcalls/Demo.java`, change a number, and run the demo again. The test of the demo now fails, and that is right: the output is no longer the one from the documents. This brings the original back:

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
| `This question is not on the tape` | You changed a question. Start Ollama, and run it with `LIVE=1`. |

## On Windows without WSL

In PowerShell, from the folder `ai`. The course itself was tested on macOS only.

```bash
cd ai-java\02-talking-to-models\05-saving-calls
..\..\gradlew.bat -q run
..\..\gradlew.bat test
```

The same page as [HTML](how-to-run.html) and as [PDF](how-to-run.pdf). [Back to the project](../README.md)
