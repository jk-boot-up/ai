"""A small engine for slopes: every number remembers how it was made, and can send its blame back."""

import math
from collections.abc import Callable


class Number:
    """A number with a memory. `slope` says how much the end result changes if this number grows by a little."""

    def __init__(self, value: float, made_from: tuple[Number, ...] = (), how: str = "") -> None:
        self.value, self.made_from, self.how = float(value), made_from, how
        self.slope = 0.0
        self.send_back: Callable[[], None] = lambda: None

    def __add__(self, other: Number | float) -> Number:
        other = other if isinstance(other, Number) else Number(other)
        out = Number(self.value + other.value, (self, other), "+")

        def send_back() -> None:
            self.slope += out.slope
            other.slope += out.slope
        out.send_back = send_back
        return out

    def __mul__(self, other: Number | float) -> Number:
        other = other if isinstance(other, Number) else Number(other)
        out = Number(self.value * other.value, (self, other), "*")

        def send_back() -> None:
            self.slope += other.value * out.slope
            other.slope += self.value * out.slope
        out.send_back = send_back
        return out

    def __pow__(self, power: float) -> Number:
        out = Number(self.value**power, (self,), f"^{power:g}")

        def send_back() -> None:
            self.slope += power * self.value ** (power - 1) * out.slope
        out.send_back = send_back
        return out

    def tanh(self) -> Number:
        """Bends the number into the space between -1 and 1."""
        out = Number(math.tanh(self.value), (self,), "tanh")

        def send_back() -> None:
            self.slope += (1 - out.value**2) * out.slope
        out.send_back = send_back
        return out

    __radd__, __rmul__ = __add__, __mul__

    def __neg__(self) -> Number:
        return self * -1

    def __sub__(self, other: Number | float) -> Number:
        return self + (-other)

    def __rsub__(self, other: float) -> Number:
        return -self + other

    def __truediv__(self, other: Number | float) -> Number:
        return self * (other**-1 if isinstance(other, Number) else 1 / other)

    def history(self) -> list[Number]:
        """All numbers that this one is made from, each one after its own parts. O(numbers)."""
        order, seen, waiting = [], set(), [(self, False)]
        while waiting:
            n, ready = waiting.pop()
            if ready:
                order.append(n)
            elif id(n) not in seen:
                seen.add(id(n))
                waiting.append((n, True))
                waiting.extend((part, False) for part in n.made_from)
        return order

    def backward(self) -> None:
        """Works out all slopes in one walk back. Each number waits until everybody who used it has sent its share."""
        order = self.history()
        for n in order:
            n.slope = 0.0
        self.slope = 1.0
        for n in reversed(order):
            n.send_back()


def neuron(weights: list[Number], inputs: list[float]) -> Number:
    """The last weight is the bias."""
    return (sum((w * x for w, x in zip(weights[:-1], inputs, strict=True)), Number(0)) + weights[-1]).tanh()
