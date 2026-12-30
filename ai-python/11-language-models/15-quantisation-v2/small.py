"""A language model with 8, 4 and fewer bits, with PyTorch: every small group of weights gets a ladder of its own."""

import copy
import random

import torch
from torch import nn

PEOPLE = {"mia": "she", "lea": "she", "ida": "she", "tom": "he", "ben": "he", "max": "he"}
ANIMALS = {"dog": "barked", "cat": "purred", "duck": "quacked", "frog": "croaked", "bear": "growled"}
THINGS = {"cake": "ate", "pear": "ate", "song": "sang", "book": "read", "letter": "read"}
PLACES = ["forest", "garden", "town", "park", "field"]
MOODS = {"sad": "cried", "happy": "laughed", "tired": "yawned"}


def tale(r: random.Random) -> str:
    """Three kinds of stories. Whoever wants to write them has to remember who is there, whether it is she or he, and what fits together."""
    n, a, p = r.choice(list(PEOPLE)), r.choice(list(ANIMALS)), r.choice(PLACES)
    (thing, did), (mood, showed) = r.choice(list(THINGS.items())), r.choice(list(MOODS.items()))
    he, sound = PEOPLE[n], ANIMALS[a]
    return r.choice([
        f"{n} was {mood} . {he} {showed} all day . then a {a} came along and {sound} . {n} gave the {a} a {thing} and {he} was not {mood} any more .",
        f"one day {n} went to the {p} . in the {p} {he} met a {a} . the {a} {sound} loudly . {he} {did} a {thing} and the {a} went home with {n} .",
        f"a {a} lived in the {p} . it {sound} every night . {n} could not sleep . {he} brought the {a} a {thing} . from then on the {a} never {sound} again .",
    ]) + " <end>"


def mistakes(story: str) -> list[str]:
    """Reads a story like a strict teacher: who changes their name, who is a she and suddenly a he, and which animal makes the wrong sound?"""
    w, out = story.split(), []
    who, animals = {x for x in w if x in PEOPLE}, {x for x in w if x in ANIMALS}
    if len(who) != 1 or len(animals) != 1:
        return ["the people or the animals change"]
    if {x for x in w if x in ("he", "she")} - {PEOPLE[next(iter(who))]}:
        out.append("she and he are mixed up")
    if {x for x in w if x in ANIMALS.values()} != {ANIMALS[next(iter(animals))]}:
        out.append("the wrong sound")
    if len({x for x in w if x in PLACES}) > 1:
        out.append("the place changes")
    moods = {x for x in w if x in MOODS}
    if len(moods) > 1 or {x for x in w if x in MOODS.values()} - {MOODS[m] for m in moods}:
        out.append("the mood does not fit")
    if any(v in THINGS.values() and w[i + 2 : i + 3] and THINGS.get(w[i + 2]) != v for i, v in enumerate(w)):
        out.append("nobody can do that with it")
    if w[-1] != ".":
        out.append("it has no end")
    return out


WORDS = sorted({w for i in range(400) for w in tale(random.Random(i)).split()})
NUMBER = {w: i for i, w in enumerate(WORDS)}


class Block(nn.Module):
    def __init__(self, size: int, heads: int) -> None:
        super().__init__()
        self.heads = heads
        self.tidy1, self.tidy2 = nn.LayerNorm(size), nn.LayerNorm(size)
        self.qkv, self.mix = nn.Linear(size, 3 * size, bias=False), nn.Linear(size, size, bias=False)
        self.think = nn.Sequential(nn.Linear(size, 4 * size), nn.GELU(), nn.Linear(4 * size, size))

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        n, t, size = x.shape
        q, k, v = self.qkv(self.tidy1(x)).view(n, t, 3, self.heads, -1).permute(2, 0, 3, 1, 4)
        x = x + self.mix(nn.functional.scaled_dot_product_attention(q, k, v, is_causal=True).transpose(1, 2).reshape(n, t, size))
        return x + self.think(self.tidy2(x))


class Writer(nn.Module):
    """The same building plan as a large language model, only much smaller."""

    def __init__(self, size: int = 64, floors: int = 2, heads: int = 4, longest: int = 48, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.longest = longest
        self.words, self.places = nn.Embedding(len(WORDS), size), nn.Embedding(longest, size)
        self.blocks = nn.Sequential(*(Block(size, heads) for _ in range(floors)))
        self.tidy, self.out = nn.LayerNorm(size), nn.Linear(size, len(WORDS), bias=False)
        self.out.weight = self.words.weight              # the same table for reading and for writing
        nn.init.normal_(self.words.weight, 0, 0.05)
        nn.init.normal_(self.places.weight, 0, 0.05)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.out(self.tidy(self.blocks(self.words(x) + self.places(torch.arange(x.shape[1])))))


def learn(net: Writer, texts: list[str], steps: int = 700, handful: int = 32, rate: float = 0.004, seed: int = 0) -> list[float]:
    """Many stories at once. Shorter ones are filled up at the end, and nobody is asked about the filling."""
    rows = [[NUMBER[w] for w in t.split()] for t in texts]
    long = max(map(len, rows))
    x = torch.tensor([row + [NUMBER["<end>"]] * (long - len(row)) for row in rows])
    y = torch.tensor([row[1:] + [-100] * (long - len(row)) for row in rows])
    g = torch.Generator().manual_seed(seed)
    way, history = torch.optim.AdamW(net.parameters(), rate, weight_decay=0.01), []
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for _ in range(steps):
        i = torch.randint(len(rows), (handful,), generator=g)
        way.zero_grad()
        loss = nn.functional.cross_entropy(net(x[i, :-1]).flatten(0, 1), y[i].flatten(), ignore_index=-100)
        loss.backward()
        nn.utils.clip_grad_norm_(net.parameters(), 1.0)
        way.step()
        plan.step()
        history.append(loss.item())
    return history


def ladder(w: torch.Tensor, bits: int, group: int = 32) -> tuple[torch.Tensor, torch.Tensor]:
    """Rounds the weights in groups of 32. Each group has its own distance between the rungs. The number of columns must be divisible by the group."""
    top = 2 ** (bits - 1) - 1
    g = w.view(w.shape[0], -1, group)
    step = g.abs().amax(2, keepdim=True).clamp_min(1e-8) / top
    return (g / step).round().clamp(-top, top).to(torch.int8), step


class Coarse(nn.Module):
    """A linear layer that only keeps the rungs. With 4 bits, two of them share a byte."""

    def __init__(self, old: nn.Linear, bits: int, group: int = 32) -> None:
        super().__init__()
        q, step = ladder(old.weight.data, bits, group)
        self.bits, self.form = bits, q.shape
        if bits <= 4:
            flat = (q.flatten() + 8).to(torch.uint8)
            q = flat[::2] << 4 | flat[1::2]
        self.register_buffer("rungs", q)
        self.register_buffer("step", step.half())
        self.bias = old.bias

    def weight(self) -> torch.Tensor:
        q = torch.stack([self.rungs >> 4, self.rungs & 15], 1).flatten().to(torch.int8) - 8 if self.bits <= 4 else self.rungs
        return (q.view(self.form) * self.step.float()).flatten(1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return nn.functional.linear(x, self.weight(), self.bias)


def shrink(net: Writer, bits: int, group: int = 32) -> Writer:
    """A copy, in which all linear layers in the blocks stand on the ladder."""
    net = copy.deepcopy(net)
    for block in net.blocks:
        block.qkv, block.mix = Coarse(block.qkv, bits, group), Coarse(block.mix, bits, group)
        block.think[0], block.think[2] = Coarse(block.think[0], bits, group), Coarse(block.think[2], bits, group)
    return net


def room(net: Writer) -> int:
    """The bytes for the blocks."""
    return sum(t.numel() * t.element_size() for t in [*net.blocks.parameters(), *net.blocks.buffers()])


@torch.no_grad()
def surprise(net: Writer, texts: list[str]) -> float:
    total = count = 0
    for t in texts:
        x = torch.tensor([[NUMBER[w] for w in t.split()]])
        total += nn.functional.cross_entropy(net(x[:, :-1])[0], x[0, 1:], reduction="sum").item()
        count += x.shape[1] - 1
    return total / count


@torch.no_grad()
def good(net: Writer, many: int = 200, seed: int = 0) -> float:
    """The share of stories without a mistake."""
    r, g = random.Random(seed), torch.Generator().manual_seed(seed)
    x = torch.tensor([[NUMBER[tale(r).split()[0]]] for _ in range(many)])
    while x.shape[1] < net.longest and not (x == NUMBER["<end>"]).any(1).all():
        x = torch.cat([x, torch.multinomial(net(x)[:, -1].softmax(1), 1, generator=g)], 1)
    return sum(not mistakes(" ".join(WORDS[i] for i in row).split(" <end>")[0]) for row in x.tolist()) / many


class Rounded(torch.autograd.Function):
    """Rounds on the way there, and pretends on the way back that nothing has been rounded."""

    @staticmethod
    def forward(ctx, w: torch.Tensor, bits: int, group: int) -> torch.Tensor:
        q, step = ladder(w, bits, group)
        return (q * step).view_as(w)

    @staticmethod
    def backward(ctx, g: torch.Tensor) -> tuple[torch.Tensor, None, None]:
        return g, None, None


class Practising(nn.Linear):
    bits, group = 2, 32

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return nn.functional.linear(x, Rounded.apply(self.weight, self.bits, self.group), self.bias)


def practise(net: Writer, texts: list[str], bits: int, steps: int = 150) -> Writer:
    """Trains a little more, while the weights are already rounded. So the model gets used to the ladder."""
    net = copy.deepcopy(net)
    layers = [m for b in net.blocks for m in (b.qkv, b.mix, b.think[0], b.think[2])]
    for m in layers:
        m.__class__, m.bits = Practising, bits
    learn(net, texts, steps, rate=0.001)
    for m in layers:
        m.__class__ = nn.Linear
    return net
