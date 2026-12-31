# How to run: Answers from Documents with LangChain4j

**One more line, and the assistant looks up the handbook by itself. But half of its answers are wrong, until we change the order of two paragraphs.**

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
cd ai-java/03-your-own-documents/05-answers-from-documents-v2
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
One more line
  right How many days of holiday do I get? [3, 8]
        Everybody has 27 days of holiday a year.
  right Can I bring my dog? [20]
        Yes, you can bring your dog if all colleagues in the room agree.
  right I feel terrible today. What do I have to do? [5]
        Call the office before nine o'clock. A note from the doctor is needed from the third day on.
  wrong How much may a hotel cost? [11, 17]
        The handbook says nothing about that.
  wrong My phone is gone! [14]
        The handbook says nothing about that.
  wrong Does the company pay for my gym? [17, 11]
        The company pays half of the price of a bicycle, up to 600 euros, once in three years.
  3 of 6 right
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

Open `src/main/java/course/answersfromdocuments/Demo.java`, change a number, and run the demo again. The test of the demo now fails, and that is right: the output is no longer the one from the documents. This brings the original back:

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
cd ai-java\03-your-own-documents\05-answers-from-documents-v2
..\..\gradlew.bat -q run
..\..\gradlew.bat test
```

The same page as [HTML](how-to-run.html) and as [PDF](how-to-run.pdf). [Back to the project](../README.md)
