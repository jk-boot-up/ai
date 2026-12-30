# How to run: Decoder Model with PyTorch

**Children, animals, moods and places. Everything has to fit together. A strict teacher reads four hundred stories.**

This page leads you from an empty computer to the finished result. If you have run another project of this course before, go straight to the step "Go to the project".

> **Needs a bigger machine.** This model has about a hundred thousand weights. The large ones have more than a hundred billion, and are trained for months on thousands of graphics chips. A later project deals with how that works. On a small computer, the commands below still work and show the part that fits.

## 1. What you need

- A computer with macOS or Linux. On Windows, use WSL, or the commands at the end of this page.
- 8 GB of memory, and about 6 GB of free disk space for the libraries.
- Python, best the release named in `SPEC.md`, and Git. Check both like this:

```bash
python3 --version
git --version
```

## 2. Get the course

```bash
git clone --branch draft https://github.com/jk-boot-up/ai.git
cd ai
```

## 3. Set it up, once for all projects

```bash
./setup.sh deep
```

It makes a folder `.venv` with Python and the libraries, and changes nothing else on your computer. The word `deep` adds the large libraries for neural networks. This download takes a while.

## 4. Go to the project

```bash
cd ai-python/09-transformers/07-decoder-model-v2
```

## 5. Run the demo

```bash
./run.sh
```

It begins like this. The whole output is in the file `expected-output.txt`.

```text
Three kinds of stories
  one day tom went to the forest . in the forest he met a frog . the frog croaked loudly . he sang a song and the frog went home with tom .
  tom was tired . he yawned all day . then a duck came along and quacked . tom gave the duck a song and he was not tired any more .
```

## 6. Run the tests

```bash
./test.sh
```

The last line has to end with `passed`, and must not mention `failed`. The tests also check that the demo prints exactly what the documents say.

## 7. Watch and listen

Open the file `docs/animation.html` in your browser. Press Play. One switch turns the audio on and off, another one chooses a light, a medium or a dark theme.

```bash
open docs/animation.html        # macOS
xdg-open docs/animation.html    # Linux
```

## 8. Change something

Open `demo.py`, change a number, and run the demo again. The test of the demo now fails, and that is right: the output is no longer the one from the documents. This brings the original back:

```bash
git restore .
```

More ideas, with answers, are in `README.md` under "Try it yourself".

## If something goes wrong

| What you see | What to do |
| --- | --- |
| `.venv/bin/python: No such file or directory` | The setup is missing. Go to the top folder `ai`, and run `./setup.sh deep`. |
| `ModuleNotFoundError` | The libraries are missing or old. Run the setup again; it only adds what is missing. |
| `Permission denied` | Type `bash run.sh`, or allow it once with `chmod +x run.sh test.sh`. |
| The numbers differ a little | Another processor or another release of a library can round differently. Compare the releases in the folder `requirements`. |
| The computer becomes very slow | Close other programs, above all browsers with many tabs, and run one project at a time. |

## On Windows without WSL

In PowerShell, from the folder `ai`. These commands are the same steps written out; the course itself was tested on macOS only.

```bash
python -m venv .venv
.venv\Scripts\pip install -r requirements\base.txt
.venv\Scripts\pip install -r requirements\deep.txt
cd ai-python\09-transformers\07-decoder-model-v2
..\..\..\.venv\Scripts\python demo.py
..\..\..\.venv\Scripts\python -m pytest -q
```

The same page as [HTML](how-to-run.html) and as [PDF](how-to-run.pdf). [Back to the project](../README.md)
