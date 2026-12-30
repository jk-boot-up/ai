"""Asking questions about a receipt: a network sees a picture, hears a question, and answers."""

import torch
from torch import nn

LETTERS = {"A": "010101111101101", "B": "110101110101110", "C": "011100100100011", "E": "111100110100111",
           "F": "111100110100100", "G": "011100101101011", "H": "101101111101101",
           "I": "111010010010111", "J": "001001001101010",
           "L": "100100100100111", "M": "101111111101101", "N": "110101101101101", "O": "010101101101010", "P": "110101110100100",
           "R": "110101110101101",
           "S": "011100010001110", "T": "111010010010010", "U": "101101101101111", "W": "101101111111101", "X": "101101010101101", " ": "0" * 15,
           "0": "111101101101111", "1": "010110010010111", "2": "110001010100111", "3": "110001010001110",
           "4": "101101111001001", "5": "111100110001110", "6": "011100111101111",
           "7": "111001010010010",
           "8": "111101111101111", "9": "111101111001110"}
GOODS = ["TEA", "EGG", "HAM", "PIE", "JAM", "FIG", "NUT", "RUM"]
ASKS = [*(f"what does the {g.lower()} cost" for g in GOODS), "what is the total", "how many things are there"]
NOT_THERE = 40                                       # answers: the numbers 0 to 39, or "it is not on it"
LINES, WIDE = 6, 6


def write(rows: list[str]) -> torch.Tensor:
    """Writes six lines with six characters each, in letters of 3 by 5 dots."""
    paper = torch.zeros(LINES * 6, WIDE * 4)
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            paper[r * 6 : r * 6 + 5, c * 4 : c * 4 + 3] = torch.tensor([float(b) for b in LETTERS[ch]]).view(5, 3)
    return paper


def receipts(n: int, seed: int = 0, noise: float = 0.25) -> tuple[torch.Tensor, torch.Tensor, list[list[str]]]:
    """Pictures of receipts, the right answers to all ten questions, and what is really written on them."""
    g = torch.Generator().manual_seed(seed)
    pictures, answers, texts = [], torch.full((n, len(ASKS)), NOT_THERE), []
    for i in range(n):
        many = int(torch.randint(2, 6, (), generator=g))
        what, cost = torch.randperm(len(GOODS), generator=g)[:many], torch.randint(1, 8, (many,), generator=g)
        answers[i, what], answers[i, 8], answers[i, 9] = cost, cost.sum(), many
        texts.append([f"{GOODS[w]}  {c}" for w, c in zip(what.tolist(), cost.tolist(), strict=True)] + [f"SUM {int(cost.sum()):>2}"])
        pictures.append(write(texts[-1]))
    x = torch.stack(pictures)
    return x + noise * torch.randn(x.shape, generator=g), answers, texts


class Reader(nn.Module):
    """Cuts the picture into 36 little pieces. They stand in one row with the question, and everybody can look at everybody."""

    def __init__(self, size: int = 64, floors: int = 3, seed: int = 0) -> None:
        super().__init__()
        torch.manual_seed(seed)
        self.piece = nn.Sequential(nn.Linear(24, size), nn.GELU(), nn.Linear(size, size))
        self.line, self.column, self.ask = nn.Embedding(LINES, size), nn.Embedding(WIDE, size), nn.Embedding(len(ASKS), size)
        floor = nn.TransformerEncoderLayer(size, 4, 2 * size, 0.0, "gelu", batch_first=True, norm_first=True)
        self.floors = nn.TransformerEncoder(floor, floors, enable_nested_tensor=False)
        self.answer = nn.Sequential(nn.LayerNorm(size), nn.Linear(size, NOT_THERE + 1))

    def forward(self, pictures: torch.Tensor, asks: torch.Tensor) -> torch.Tensor:
        """Several questions about each picture can be asked at the same time. They are not allowed to copy from each other."""
        pieces = pictures.view(-1, LINES, 6, WIDE, 4).transpose(2, 3).flatten(3)
        h = (self.piece(pieces) + self.line.weight[:, None] + self.column.weight).flatten(1, 2)
        many, n = asks.shape[1], asks.shape[1] + h.shape[1]
        cover = torch.zeros(n, n, dtype=torch.bool)
        cover[:, :many] = ~torch.eye(n, dtype=torch.bool)[:, :many]
        return self.answer(self.floors(torch.cat([self.ask(asks), h], 1), mask=cover)[:, :many])


def learn(m: Reader, steps: int = 600, tricks: bool = True, rate: float = 0.003, seed: int = 0) -> None:
    """Without `tricks`, it is only asked about things that are really on the receipt."""
    x, a, _ = receipts(5000, 1000 + seed)
    a = a if tricks else a.masked_fill(a == NOT_THERE, -100)
    g, way, asks = torch.Generator().manual_seed(seed), torch.optim.AdamW(m.parameters(), rate), torch.arange(len(ASKS))
    plan = torch.optim.lr_scheduler.OneCycleLR(way, rate, total_steps=steps)
    for _ in range(steps):
        i = torch.randint(len(x), (48,), generator=g)
        way.zero_grad()
        nn.functional.cross_entropy(m(x[i], asks.expand(48, -1)).flatten(0, 1), a[i].flatten(), ignore_index=-100).backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1.0)
        way.step()
        plan.step()


@torch.no_grad()
def right(m: Reader, noise: float = 0.25, n: int = 400) -> dict[str, float]:
    """The share of right answers for each kind of question."""
    x, a, _ = receipts(n, 1, noise)
    ok = m(x, torch.arange(len(ASKS)).expand(n, -1)).argmax(2) == a
    there = a[:, :8] != NOT_THERE
    return {"price": ok[:, :8][there].float().mean().item(), "total": ok[:, 8].float().mean().item(),
            "how many": ok[:, 9].float().mean().item(), "not on it": ok[:, :8][~there].float().mean().item()}


@torch.no_grad()
def reply(m: Reader, picture: torch.Tensor, ask: str) -> str:
    v = int(m(picture[None], torch.tensor([[ASKS.index(ask)]])).argmax())
    return "it is not on it" if v == NOT_THERE else str(v)
