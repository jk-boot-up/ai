"""Noughts and crosses that never loses: minimax, and alpha-beta, which skips what cannot matter."""

from dataclasses import dataclass, field

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def winner(board: str) -> str | None:
    """X or O if one of them has three in a row, "draw" if the board is full, None while the game goes on."""
    for a, b, c in LINES:
        if board[a] != "." and board[a] == board[b] == board[c]:
            return board[a]
    return None if "." in board else "draw"


def put(board: str, place: int, player: str) -> str:
    if board[place] != ".":
        raise ValueError(f"place {place} is taken")
    return board[:place] + player + board[place + 1:]


def free(board: str) -> list[int]:
    return [i for i, cell in enumerate(board) if cell == "."]


@dataclass
class Thinker:
    """Plays by thinking every game through to its end. X wants a high value, O a low one."""

    skip: bool = True
    seen: int = field(default=0)

    def value(self, board: str, player: str, low: int = -2, high: int = 2) -> int:
        """1 if X will win, -1 if O will win, 0 for a draw, when both play as well as possible."""
        self.seen += 1
        end = winner(board)
        if end:
            return {"X": 1, "O": -1, "draw": 0}[end]
        best = -2 if player == "X" else 2
        for place in free(board):
            value = self.value(put(board, place, player), "O" if player == "X" else "X", low, high)
            if player == "X":
                best = max(best, value)
                low = max(low, best)
            else:
                best = min(best, value)
                high = min(high, best)
            if self.skip and low >= high:
                break                      # the other player will never let it come to this
        return best

    def values(self, board: str, player: str) -> dict[int, int]:
        other = "O" if player == "X" else "X"
        return {place: self.value(put(board, place, player), other) for place in free(board)}

    def move(self, board: str, player: str) -> int:
        """The best free place; the first one of several equally good ones."""
        values = self.values(board, player)
        return (max if player == "X" else min)(values, key=values.get)
