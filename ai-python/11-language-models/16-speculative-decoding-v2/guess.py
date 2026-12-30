"""A quick helper guesses, and the big model checks, with PyTorch: two story writers of different sizes."""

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


class Counter:
    """Counts how often a model is asked, and for how many places it has to work."""

    def __init__(self, net: Writer) -> None:
        self.net, self.calls = net, 0

    @torch.no_grad()
    def __call__(self, x: list[int], warmth: float) -> torch.Tensor:
        self.calls += 1
        points = self.net(torch.tensor([x]))[0]
        return (points / warmth).softmax(1) if warmth else nn.functional.one_hot(points.argmax(1), len(WORDS)).float()


def alone(big: Counter, start: list[int], g: torch.Generator, warmth: float = 1.0, most: int = 46) -> list[int]:
    """Word by word until the end."""
    x = list(start)
    while len(x) < most and x[-1] != NUMBER["<end>"]:
        x.append(int(torch.multinomial(big(x, warmth)[-1], 1, generator=g)))
    return x


def together(big: Counter, small: Counter, start: list[int], g: torch.Generator, warmth: float = 1.0,
             ahead: int = 4, most: int = 46) -> tuple[list[int], int, int]:
    """The helper runs ahead, and the big model checks everything at once. Returns the story, how many guesses there were, and how many of them counted."""
    x, tried, counted = list(start), 0, 0
    while len(x) < most and x[-1] != NUMBER["<end>"]:
        n, y, qs = len(x), list(x), []
        for _ in range(min(ahead, most - len(x))):
            q = small(y, warmth)[-1]
            qs.append(q)
            y.append(int(torch.multinomial(q, 1, generator=g)))
        ps = big(y, warmth)[n - 1 :]
        tried += len(qs)
        for i, q in enumerate(qs):
            w, p = y[n + i], ps[i]
            if torch.rand((), generator=g) < p[w] / q[w]:
                x.append(w)
                counted += 1
            else:
                x.append(int(torch.multinomial((p - q).clamp_min(0), 1, generator=g)))
                break
            if w == NUMBER["<end>"]:
                break
        else:
            if len(x) < most:
                x.append(int(torch.multinomial(ps[-1], 1, generator=g)))
    return x, tried, counted


def copied(big: Counter, start: list[int], warmth: float = 0.0, ahead: int = 4, most: int = 46) -> tuple[list[int], int]:
    """A helper without any network: if the last word already occurred, it guesses that the story goes on as it did there."""
    x, counted = list(start), 0
    while len(x) < most and x[-1] != NUMBER["<end>"]:
        n = len(x)
        at = next((i for i in range(n - 2, -1, -1) if x[i] == x[-1]), None)
        guess = x[at + 1 : at + 1 + min(ahead, most - n)] if at is not None else []
        best = big(x + guess, warmth)[n - 1 :].argmax(1).tolist()
        k = 0
        while k < len(guess) and guess[k] == best[k]:
            k += 1
        new = best[: k + 1]
        if NUMBER["<end>"] in new:
            new = new[: new.index(NUMBER["<end>"]) + 1]
        counted += k
        x += new
    return x[:most], counted
