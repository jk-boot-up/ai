"""A real model on this computer: does it fit, how fast can it be, and how is it spoken to?

Nothing is downloaded and no model is started here. Everything is worked out from the size of a model and the numbers of a computer.
"""

from dataclasses import dataclass

GB = 1e9


@dataclass(frozen=True)
class Model:
    """The build of a model. The numbers are typical of open models of this size."""

    name: str
    weights: float             # in billions
    layers: int
    memory_width: int = 1024   # how many numbers each layer remembers for a word, once for finding and once for passing on

    def file(self, bits: float) -> float:
        """Bytes of the file, if each weight is kept with so many bits."""
        return self.weights * 1e9 * bits / 8

    def talk(self, words: int) -> float:
        """Bytes for remembering a conversation: two rows for each layer and word piece, and two bytes for each number."""
        return 2 * self.layers * self.memory_width * 2 * words


@dataclass(frozen=True)
class Computer:
    name: str
    memory: float              # in GB
    pace: float                # how many GB can be read from memory in a second
    busy: float                # GB that the system and other programs need
    disk: float = 2.0          # how many GB can be read from the disk in a second

    @property
    def free(self) -> float:
        return max(0.0, self.memory - self.busy)


MODELS = [Model("tiny", 0.6, 28), Model("small", 1.7, 28), Model("middle", 8, 32), Model("large", 32, 64), Model("very large", 70, 80)]
COMPUTERS = [Computer("laptop, 8 GB", 8, 100, 5), Computer("laptop, 16 GB", 16, 100, 5), Computer("graphics card, 24 GB", 24, 900, 1),
             Computer("workstation, 64 GB", 64, 400, 8)]


def needs(m: Model, bits: float = 4.5, words: int = 4000) -> float:
    """GB for the weights, the conversation, and a little extra for working."""
    return (m.file(bits) + m.talk(words)) / GB + 0.3


def fits(m: Model, c: Computer, bits: float = 4.5, words: int = 4000) -> bool:
    return needs(m, bits, words) <= c.free


def at_most(m: Model, c: Computer, bits: float = 4.5, words: int = 4000) -> float:
    """Word pieces a second, at the very best: for each one, all the weights have to be read once. What does not fit comes from the slow disk."""
    size, too_much = m.file(bits) / GB, max(0.0, needs(m, bits, words) - c.free)
    outside = min(size, too_much)
    return 1 / ((size - outside) / c.pace + outside / c.disk)


def largest(c: Computer, **more) -> str:
    """The largest model that still fits."""
    return next((m.name for m in reversed(MODELS) if fits(m, c, **more)), "none")


def as_text(talk: list[tuple[str, str]]) -> str:
    """A model only continues a text. So the conversation is written as one, with a sign for whose turn it is."""
    return "".join(f"<{who}>{what}</{who}>" for who, what in talk) + "<assistant>"
