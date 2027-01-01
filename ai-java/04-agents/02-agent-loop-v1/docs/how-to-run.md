# How to run: Agent Loop

**A parcel is lost, and the lamp is sold out. Nobody has written down what to do in this case. The agent finds its way, makes two mistakes, and learns from both.**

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
cd ai-java/04-agents/02-agent-loop-v1
```

## 4. Optional: use the real model

Everything runs with recorded answers. If you want to give the agent another task, install Ollama from ollama.com, and fetch the model once. The download has 1.4 GB. Each step takes about 20 seconds on a computer with 8 GB.

```bash
ollama pull qwen3:1.7b
LIVE=1 ./run.sh
```

## 5. Run the demo

```bash
./run.sh
```

The very first time, Gradle fetches itself and the libraries. That can take a few minutes. Then it begins like this. The whole output is in the file `expected-output.txt`.

```text
Step by step
  Ida writes: my order 812 has not arrived. Please repair this.
  order (812)
    -> order 812: one red lamp for Ida, parcel P55
  send (red lamp)
    -> error: red lamp is not in stock
  ask_customer (red lamp)
    -> error: red lamp is not in stock, offer something that is
  ask_customer (blue lamp)
    -> Ida says: yes, the blue lamp is fine, please send it
  send (blue lamp)
    -> blue lamp is on its way to Ida, parcel P71
  parcel (The blue lamp has been sent to Ida via parcel P55. Thank you for your patience!)
    -> parcel P55: lost by the carrier, it will not arrive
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

Open `src/main/java/course/agentloop/Demo.java`, change a number, and run the demo again. The test of the demo now fails, and that is right: the output is no longer the one from the documents. This brings the original back:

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
| `This question is not on the tape` | You changed the task, the rules or a tool. Start Ollama, and run it with `LIVE=1`. |

## On Windows without WSL

In PowerShell, from the folder `ai`. The course itself was tested on macOS only.

```bash
cd ai-java\04-agents\02-agent-loop-v1
..\..\gradlew.bat -q run
..\..\gradlew.bat test
```

The same page as [HTML](how-to-run.html) and as [PDF](how-to-run.pdf). [Back to the project](../README.md)
