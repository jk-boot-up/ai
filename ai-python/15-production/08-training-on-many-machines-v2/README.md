# Training on Many Machines

**Two real programs learn together, as if they were one. Then one of them disappears without a word. What now?**

> **Needs a bigger machine.** With several graphics chips, only one word changes: the library then talks over another channel, called NCCL. For large models, the machines need very fast connections between them.

![different examples, and the same step](docs/images/train-together.svg)

By hand, we only played at being several workers. Now two real programs are running side by side. They cannot look into each other's memory, and only a library connects them. It is the same library that is used with thousands of graphics chips.

You see that two halves give exactly the same result as one whole. And you make one of the programs disappear in the middle of the work, because with many machines, that happens every day.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 47 seconds and about 300 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **process** | a running program with its own memory |
| **rank** | the number of a program in the crew |
| **all-reduce** | everybody brings something, and in the end, everybody knows the sum |
| **distributed data parallel** | everybody has the whole model, and a part of the examples |
| **checkpoint** | a saved state from which you can go on |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time for one round with n examples and k programs | O(n / k) | O(n / k), and the talking | as slow as the slowest one |
| Numbers that travel in each round, with w weights | O(w) | O(w) | O(w) for each program |
| Lost work after a fall | nothing | half of the rounds between two saves | all the rounds since the last save |

Two programs on one computer are not faster here, because the network is tiny. The point is that the way of working is the same as with many machines.

## The code

From [crew.py](crew.py):

```python
def alone(rounds: int = 60) -> nn.Module:
    """One program does everything."""
    torch.set_num_threads(1)
    net = network()
    step, (x, y) = torch.optim.SGD(net.parameters(), lr=0.05), lesson()
    for _ in range(rounds):
        step.zero_grad()
        ((net(x) - y) ** 2).mean().backward()
        step.step()
    return net
```

```python
def join(me: int, crew: int, door: int) -> None:
    """Everybody goes to the meeting point, says their number, and waits until all of them are there."""
    os.environ |= {"MASTER_ADDR": "127.0.0.1", "MASTER_PORT": str(door), "GLOO_SOCKET_IFNAME": "lo0" if sys.platform == "darwin" else "lo"}
    torch.set_num_threads(1)
    dist.init_process_group("gloo", rank=me, world_size=crew, timeout=timedelta(seconds=15))
```

```python
def count_off(me: int, crew: int, door: int, folder: str) -> None:
    """The smallest example: everybody brings a number, and in the end, everybody knows the sum."""
    join(me, crew, door)
    t = torch.tensor([10.0 * (me + 1)])
    brought = t.item()
    dist.all_reduce(t)
    Path(folder, f"count{me}").write_text(f"{brought:.0f} {t.item():.0f}")
    dist.destroy_process_group()
```

```python
def train(me: int, crew: int, door: int, folder: str, rounds: int, falls_at: int | None) -> None:
    """Each program has the whole model, and its own part of the examples. The library adds up what they have learned, after each round."""
    join(me, crew, door)
    x, y = lesson()
    x, y = x[me::crew], y[me::crew]  # like dealing cards: one for you, one for me
    plain, file = network(), Path(folder, "saved.pt")
    begin = 0
    if file.exists():
        state = torch.load(file, weights_only=True)
        plain.load_state_dict(state["net"])
        begin = state["round"]
    net = DistributedDataParallel(plain)
    step = torch.optim.SGD(net.parameters(), lr=0.05)
    for r in range(begin, rounds):
        if me == 1 and r == falls_at:
            os._exit(1)  # this program simply disappears, without saying goodbye
        step.zero_grad()
        ((net(x) - y) ** 2).mean().backward()  # here, the library talks to the others
        step.step()
        if me == 0 and (r + 1) % 20 == 0:
            torch.save({"net": plain.state_dict(), "round": r + 1}, file)
    torch.save(plain.state_dict(), Path(folder, f"net{me}.pt"))
    Path(folder, f"began{me}").write_text(str(begin))
    dist.destroy_process_group()
```

```python
def start(work, crew: int, *more) -> bool:
    """Starts the programs, and waits for them. Did all of them get through?"""
    try:
        start_processes(work, (crew, free_door(), *more), nprocs=crew, start_method="spawn")
        return True
    except Exception:
        return False
```

```python
def result(folder: str, me: int = 0) -> nn.Module:
    net = network()
    net.load_state_dict(torch.load(Path(folder, f"net{me}.pt"), weights_only=True))
    return net
```

```python
def apart(a: nn.Module, b: nn.Module) -> float:
    """The largest difference between two networks, over all their weights."""
    return max(float((p - q).detach().abs().max()) for p, q in zip(a.parameters(), b.parameters(), strict=True))
```

| File | What is in it |
| --- | --- |
| [crew.py](crew.py) | Real programs side by side, and a library that does the talking for them: training with several processes on one computer. |
| [demo.py](demo.py) | Follows two real programs that train one network together, and one of them disappears. |
| [test_crew.py](test_crew.py) | Tests of the crew. They really start several programs. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Giving everybody the same examples | Then they all learn the same thing, and nothing is gained. Deal them out like cards. |
| Saving only at the end | If one of a hundred machines fails after three days, everything is gone |
| Letting every program save | They would all write into the same file at the same time. One of them is enough. |

## When to use it, and when not

- **Yes:** If training on one machine takes too long, or if the examples no longer fit
- **No:** If one machine is fast enough. Everything becomes more complicated with several.

## Try it yourself

1. A brings 10, and B brings 20. What does each of them know afterwards?

   <details><summary>Answer</summary>

   The sum, 30.

   </details>

2. There are saves after every 20 rounds, and B disappears in round 50. How many rounds are lost?

   <details><summary>Answer</summary>

   Ten. Both begin again after round 40.

   </details>

3. Why do both programs have exactly the same weights in the end?

   <details><summary>Answer</summary>

   They began with the same ones, and in each round, both took the same step.

   </details>

## Sources

- Li and others, *PyTorch Distributed: Experiences on Accelerating Data Parallel Training*, 2020; Goyal and others, *Accurate, Large Minibatch SGD*, 2017.

## The same, written in another way

- [08-training-on-many-machines-v1](../08-training-on-many-machines-v1): by hand

---

Running AI for real. [All projects](../../index.md)
