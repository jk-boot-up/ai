"""An exam for real little language models, with PyTorch and SciPy: choosing the likelier sentence, and writing freely."""

import random

import torch
from scipy import stats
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


def exam(n: int, seed: int = 1) -> list[tuple[str, str, str]]:
    """Two sentences each time, of which only one is right. The third value says what is being tested."""
    r, out = random.Random(seed), []
    for _ in range(n):
        kind = r.choice(["animals", "she or he", "things", "memory"])
        p, a, place = r.choice(list(PEOPLE)), r.choice(list(ANIMALS)), r.choice(PLACES)
        other = r.choice([x for x in ANIMALS if x != a])
        if kind == "animals":
            start = f"one day {p} went to the {place} . in the {place} {PEOPLE[p]} met a {a} . the {a}"
            good, bad = ANIMALS[a], ANIMALS[other]
        elif kind == "she or he":
            start = f"one day {p} went to the {place} . in the {place}"
            good, bad = PEOPLE[p], "he" if PEOPLE[p] == "she" else "she"
        elif kind == "things":
            t = r.choice(list(THINGS))
            wrong = r.choice([x for x in THINGS if THINGS[x] != THINGS[t]])
            start = f"one day {p} went to the {place} . in the {place} {PEOPLE[p]} met a {a} . the {a} {ANIMALS[a]} loudly . {PEOPLE[p]} {THINGS[t]} a"
            good, bad = t, wrong
        else:
            start = f"a {a} lived in the {place} . it {ANIMALS[a]} every night . {p} could not sleep . {PEOPLE[p]} brought the {a} a book . from then on the"
            good, bad = a, other
        out.append((f"{start} {good}", f"{start} {bad}", kind))
    return out


@torch.no_grad()
def surprises(net: Writer, texts: list[str]) -> torch.Tensor:
    """The total surprise at each text."""
    rows = [[NUMBER[w] for w in t.split()] for t in texts]
    long = max(map(len, rows))
    x = torch.tensor([r + [0] * (long - len(r)) for r in rows])
    y = torch.tensor([r[1:] + [-100] * (long - len(r)) for r in rows])
    return nn.functional.cross_entropy(net(x[:, :-1]).transpose(1, 2), y, ignore_index=-100, reduction="none").sum(1)


def take(net: Writer, questions: list[tuple[str, str, str]]) -> torch.Tensor:
    """Which of the two sentences surprises it less? Right, if it is the right one."""
    return surprises(net, [q[0] for q in questions]) < surprises(net, [q[1] for q in questions])


def by_kind(right: torch.Tensor, questions: list[tuple[str, str, str]]) -> dict[str, float]:
    out = {}
    for kind in sorted({q[2] for q in questions}):
        who = torch.tensor([q[2] == kind for q in questions])
        out[kind] = right[who].float().mean().item()
    return out


@torch.no_grad()
def free_writing(net: Writer, many: int = 150, seed: int = 0) -> float:
    """Lets it write stories, and has them marked by the strict teacher."""
    r, g = random.Random(seed), torch.Generator().manual_seed(seed)
    x = torch.tensor([[NUMBER[tale(r).split()[0]]] for _ in range(many)])
    while x.shape[1] < net.longest and not (x == NUMBER["<end>"]).any(1).all():
        x = torch.cat([x, torch.multinomial(net(x)[:, -1].softmax(1), 1, generator=g)], 1)
    return sum(not mistakes(" ".join(WORDS[i] for i in row).split(" <end>")[0]) for row in x.tolist()) / many


def chance_of_luck(a: torch.Tensor, b: torch.Tensor) -> float:
    """McNemar's test: only questions count in which exactly one of them is right. How likely would such a difference be by pure luck?"""
    only_a, only_b = int((a & ~b).sum()), int((b & ~a).sum())
    return float(stats.binomtest(only_b, only_a + only_b).pvalue) if only_a + only_b else 1.0


def average_surprise(net: Writer, texts: list[str]) -> float:
    return (surprises(net, texts).sum() / sum(len(t.split()) - 1 for t in texts)).item()
