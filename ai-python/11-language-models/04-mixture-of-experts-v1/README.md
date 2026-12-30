# Mixture of Experts

**In a hospital, nobody sees all the doctors at once. At the door, somebody decides who is the right one.**

![a compromise that is wrong everywhere](docs/images/one-for-everything.svg)

A larger model knows more, but each answer costs more, because all the weights have to work. Do they really all have to?

A mixture of experts has many specialists, and a doorman who sends each question only to the right ones. Many of today's largest models are built like this. Here, you see it by hand.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 4 seconds and about 40 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **mixture of experts** | many small networks, and only a few are asked |
| **router** | the doorman: decides who is asked |
| **sparse** | most of it rests |
| **load balancing** | making sure that everybody has something to do |
| **top-k routing** | asking the k most suitable ones |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one answer, e experts of size w, k asked | O(e + k · w) | O(e + k · w) | O(e + k · w) |
| Space | O(e · w) | O(e · w) | O(e · w): all of them have to be there |
| Quality | everybody has their own topic | some topics are shared | a few do everything, and the rest are idle |

## The code

From [experts.py](experts.py):

```python
def questions(n: int, topics: int = 8, seed: int = 0) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Questions from eight topics. In each topic, another rule holds. Returns the questions, the right answers, and the topics."""
    fixed, r = np.random.default_rng(42), np.random.default_rng(seed + 1)
    middle, rules = fixed.normal(0, 3, (topics, 6)), fixed.normal(0, 1, (topics, 6))
    t = r.integers(0, topics, n)
    x = middle[t] + r.normal(0, 0.7, (n, 6))
    return x, ((x - middle[t]) * rules[t]).sum(1) + 2 * np.sin(5 * t), t
```

```python
class House:
    """A doorman (one table) and many experts, each with a simple rule of its own."""

    def __init__(self, experts: int = 8, asked: int = 2, inputs: int = 6, seed: int = 0) -> None:
        r = np.random.default_rng(seed)
        self.asked = asked
        self.door = r.normal(0, 0.1, (inputs + 1, experts))
        self.rules = r.normal(0, 0.1, (experts, inputs + 1))

    def answer(self, x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Returns the answers, how much each expert counted (0 for those who were not asked), and what each would have said."""
        z = np.c_[x, np.ones(len(x))]
        points = z @ self.door
        limit = np.sort(points, axis=1)[:, -self.asked, None]
        share = softmax(np.where(points >= limit, points, -np.inf))
        said = z @ self.rules.T
        return (share * said).sum(1), share, said

    def learn(self, x: np.ndarray, y: np.ndarray, rounds: int = 60, rate: float = 0.05, fair: float = 0.0, seed: int = 0) -> list[float]:
        """Only the experts that were asked learn something. With `fair`, the doorman is told off if he always sends people to the same ones."""
        r, history = np.random.default_rng(seed), []
        for _ in range(rounds):
            total = 0.0
            for part in np.array_split(r.permutation(len(x)), len(x) // 32):
                z = np.c_[x[part], np.ones(len(part))]
                out, share, said = self.answer(x[part])
                off = out - y[part]
                blame = off[:, None] * share * (said - out[:, None])       # was this expert better or worse than the mixture?
                if fair:
                    all_ = softmax(z @ self.door)
                    crowd = all_.mean(0) * len(self.rules) - 1
                    blame = blame + fair * all_ * (crowd - (all_ * crowd).sum(1, keepdims=True))
                self.rules -= rate * (off[:, None] * share).T @ z / len(part)
                self.door -= rate * z.T @ blame / len(part)
                total += float((off**2).sum())
            history.append(total / len(x))
        return history

    def error(self, x: np.ndarray, y: np.ndarray) -> float:
        return float(((self.answer(x)[0] - y) ** 2).mean())
```

```python
def answer(self, x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Returns the answers, how much each expert counted (0 for those who were not asked), and what each would have said."""
    z = np.c_[x, np.ones(len(x))]
    points = z @ self.door
    limit = np.sort(points, axis=1)[:, -self.asked, None]
    share = softmax(np.where(points >= limit, points, -np.inf))
    said = z @ self.rules.T
    return (share * said).sum(1), share, said
```

```python
def learn(self, x: np.ndarray, y: np.ndarray, rounds: int = 60, rate: float = 0.05, fair: float = 0.0, seed: int = 0) -> list[float]:
    """Only the experts that were asked learn something. With `fair`, the doorman is told off if he always sends people to the same ones."""
    r, history = np.random.default_rng(seed), []
    for _ in range(rounds):
        total = 0.0
        for part in np.array_split(r.permutation(len(x)), len(x) // 32):
            z = np.c_[x[part], np.ones(len(part))]
            out, share, said = self.answer(x[part])
            off = out - y[part]
            blame = off[:, None] * share * (said - out[:, None])       # was this expert better or worse than the mixture?
            if fair:
                all_ = softmax(z @ self.door)
                crowd = all_.mean(0) * len(self.rules) - 1
                blame = blame + fair * all_ * (crowd - (all_ * crowd).sum(1, keepdims=True))
            self.rules -= rate * (off[:, None] * share).T @ z / len(part)
            self.door -= rate * z.T @ blame / len(part)
            total += float((off**2).sum())
        history.append(total / len(x))
    return history
```

```python
def error(self, x: np.ndarray, y: np.ndarray) -> float:
    return float(((self.answer(x)[0] - y) ** 2).mean())
```

| File | What is in it |
| --- | --- |
| [experts.py](experts.py) | Only the right specialists answer: a doorman sends every question to two of eight experts. By hand. |
| [demo.py](demo.py) | Follows questions through a house with eight experts and one doorman. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_experts.py](test_experts.py) | Tests of the house. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| A doorman without supervision | He always sends people to those who are already good, and the others never learn anything |
| Asking only one | Then the doorman does not find out whether another one would have been better |
| Thinking that it saves memory | It saves work, but all the experts have to be kept ready |

## When to use it, and when not

- **Yes:** For very large models that are to answer quickly
- **No:** Small models, and computers with little memory

## Try it yourself

1. There are 8 experts with 7 weights each, and 2 are asked. How many expert weights work for one question?

   <details><summary>Answer</summary>

   14 of 56.

   </details>

2. Why is one single expert so bad here?

   <details><summary>Answer</summary>

   It has only one straight rule, but in each topic, another rule holds.

   </details>

3. The shares of the two who are asked are 90% and 10%, and they say 5 and 15. What is the answer?

   <details><summary>Answer</summary>

   0.9 · 5 + 0.1 · 15 = 6.

   </details>

## Sources

- Jacobs, Jordan, Nowlan and Hinton, *Adaptive Mixtures of Local Experts*, 1991; Shazeer and others, *Outrageously Large Neural Networks*, 2017.

## The same, written in another way

- [04-mixture-of-experts-v2](../04-mixture-of-experts-v2): with the usual library

---

Large language models. [All projects](../../index.md)
