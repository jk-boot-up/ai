"""Cuts text into useful pieces, by hand: begin with letters, and glue together what often stands side by side."""

from collections import Counter

TEXT = """the old baker baked bread. the baker's bread was the best bread in town. the younger baker baked cakes, and the cakes were sweeter.
the oldest baker was the slowest, and the youngest was the fastest. they walked to the lake, they talked at the lake, and they baked again.
a walker talked to the baker, and the baker smiled. the longest walk was the best walk. the sweetest cake was baked by the slower baker."""
SPACE = "_"                                         # a space is shown as a line, and belongs to the word after it


def split_words(text: str) -> list[str]:
    """Words with their space in front. Full stops and commas stand alone."""
    out, word = [], ""
    for c in text.replace("\n", " "):
        if c == " ":
            if word:
                out.append(word)
            word = SPACE
        elif c.isalpha():
            word += c
        else:
            if word:
                out.append(word)
            out.append(c)
            word = ""
    return out + [word] if word else out


def glue(pieces: tuple[str, ...], pair: tuple[str, str]) -> tuple[str, ...]:
    """Glues this pair together wherever it occurs in a word."""
    out: list[str] = []
    for p in pieces:
        if out and (out[-1], p) == pair:
            out[-1] += p
        else:
            out.append(p)
    return tuple(out)


class Tokeniser:
    """Byte-pair encoding. Learns `steps` rules, and each rule makes one new piece."""

    def __init__(self, text: str, steps: int) -> None:
        words = Counter(tuple(w) for w in split_words(text))
        self.letters = sorted({c for w in words for c in w})
        self.rules: list[tuple[str, str]] = []
        self.often: list[int] = []
        for _ in range(steps):
            pairs: Counter[tuple[str, str]] = Counter()
            for w, n in words.items():
                for pair in zip(w, w[1:], strict=False):
                    pairs[pair] += n
            if not pairs:
                break
            best = min(pairs, key=lambda p: (-pairs[p], p))
            self.rules.append(best)
            self.often.append(pairs[best])
            merged: Counter[tuple[str, ...]] = Counter()
            for w, n in words.items():
                merged[glue(w, best)] += n
            words = merged
        self.pieces = ["?", *self.letters, *("".join(r) for r in self.rules)]
        self.number = {p: i for i, p in enumerate(self.pieces)}

    def cut(self, text: str) -> list[str]:
        """Uses the rules in the order in which they were learned."""
        out: list[str] = []
        for w in split_words(text):
            pieces = tuple(w)
            for rule in self.rules:
                if len(pieces) == 1:
                    break
                pieces = glue(pieces, rule)
            out += pieces
        return out

    def encode(self, text: str) -> list[int]:
        return [self.number.get(p, 0) for p in self.cut(text)]

    def decode(self, numbers: list[int]) -> str:
        return "".join(self.pieces[i] for i in numbers).replace(SPACE, " ")
