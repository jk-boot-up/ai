# Transfer Learning

**A model has already seen thousands of faces. To know your two pets, it needs only ten photos.**

> **Needs a bigger machine.** With real photos, you would take a network that was trained on a million pictures, such as ResNet-18 from torchvision (a download of 45 MB). The steps are exactly the same: new head, frozen body, a few photos. It also runs on 8 GB.

![faces from the large collection](docs/images/somebody-has-already-practised.svg)

Hardly anybody trains a network from zero. You take one that has already learned something similar, exchange its last layer, and show it a few examples of your own.

That is the most useful trick in this whole chapter, for almost nobody has thousands of labelled photos. Here everything is drawn by the program itself, so it runs in seconds and without a download.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 42 seconds and about 490 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **pretrained** | has already learned on a large collection |
| **body, or backbone** | the front part, which finds features |
| **head** | the last layer, which decides |
| **freezing** | the weights of the body stay as they are |
| **fine-tuning** | the body goes on learning, with very small steps |
| **catastrophic forgetting** | new knowledge overwrites the old |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Weights to learn, body b, head h | O(h): only the head | O(h) first, then all | O(b + h): from zero |
| Photos needed | ten or so | some dozens | hundreds or thousands from zero |
| Time | seconds | minutes | days, for a large model from zero |

## The code

From [pets.py](pets.py):

```python
def model(answers: int, seed: int = 0) -> nn.Sequential:
    """The body finds features, and the head decides."""
    torch.manual_seed(seed)
    body = nn.Sequential(
        nn.Conv2d(1, 16, 3, padding=1), nn.BatchNorm2d(16), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(16, 32, 3, padding=1), nn.BatchNorm2d(32), nn.ReLU(), nn.MaxPool2d(2),
        nn.Conv2d(32, 32, 3, padding=1), nn.BatchNorm2d(32), nn.ReLU(), nn.MaxPool2d(2), nn.Flatten())
    return nn.Sequential(body, nn.Linear(32 * 9, answers))
```

```python
def adapt(old: nn.Sequential, answers: int, seed: int = 0) -> nn.Sequential:
    """Takes over the body, and gives it a new head."""
    torch.manual_seed(seed)
    new = copy.deepcopy(old)
    new[1] = nn.Linear(old[1].in_features, answers)
    return new
```

```python
def learn(net: nn.Sequential, X: torch.Tensor, y: torch.Tensor, rounds: int, head: float = 0.003, body: float = 0.003, seed: int = 0) -> None:
    """`head` and `body` are the step sizes. With body = 0, the body is frozen: its weights and its averages stay as they are."""
    for p in net[0].parameters():
        p.requires_grad = body > 0
    groups = [{"params": net[1].parameters(), "lr": head}] + ([{"params": net[0].parameters(), "lr": body}] if body else [])
    way, g = torch.optim.AdamW(groups, weight_decay=0.01), torch.Generator().manual_seed(seed)
    for _ in range(rounds):
        net.train()
        if not body:
            net[0].eval()
        for part in torch.randperm(len(y), generator=g).split(32):
            way.zero_grad()
            nn.functional.cross_entropy(net(X[part]), y[part]).backward()
            way.step()
```

```python
def your_pets(n: int, seed: int) -> tuple[torch.Tensor, torch.Tensor]:
    """Your two pets, on bad photos. Both have a white beard. Mimi has pointed ears, and Momo has round ones.
    Nothing like them was in the collection."""
    g = torch.Generator().manual_seed(seed)
    y = torch.arange(n) % 2
    return draw(y + 1, g, also=6, noise=0.35), y
```

| File | What is in it |
| --- | --- |
| [pets.py](pets.py) | A model that already knows pictures learns to tell your two pets apart, from only a few photos. |
| [demo.py](demo.py) | Follows a model that has seen thousands of faces, and now gets to know two pets. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_pets.py](test_pets.py) | Tests of taking over a body. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Too large steps for the body | It forgets what it knew. Take steps that are ten times smaller than usual. |
| The frozen body still changes its averages | Switch its norm layers to `eval()` as well |
| The large collection has nothing to do with your task | Features for faces do not help with X-rays as much. Measure it. |

## When to use it, and when not

- **Yes:** Whenever you have few examples of your own, and somebody has already trained on similar ones
- **No:** Training from zero, before you have tried this

## Try it yourself

1. How many weights does the new head have, with 288 inputs and 2 answers?

   <details><summary>Answer</summary>

   288·2 + 2 = 578.

   </details>

2. You have 20 photos. What do you do?

   <details><summary>Answer</summary>

   Freeze the body, and train only the head.

   </details>

3. And with 2,000?

   <details><summary>Answer</summary>

   First the head, then everything with very small steps.

   </details>

## Sources

- Yosinski and others, *How Transferable are Features in Deep Neural Networks?*, 2014.

---

Seeing. [All projects](../../index.md)
