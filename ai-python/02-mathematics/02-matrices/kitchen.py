"""A matrix as a recipe book: rows of ingredients, columns of cakes, and orders that go in."""

Matrix = list[list[float]]


def times_vector(matrix: Matrix, vector: list[float]) -> list[float]:
    """Each row is multiplied place by place with the vector, and added up. O(rows * columns)."""
    if any(len(row) != len(vector) for row in matrix):
        raise ValueError(f"each row needs {len(vector)} numbers")
    return [sum(a * b for a, b in zip(row, vector, strict=True)) for row in matrix]


def times(a: Matrix, b: Matrix) -> Matrix:
    """The product of two matrices: a's rows meet b's columns. O(rows * middle * columns)."""
    if any(len(row) != len(b) for row in a):
        raise ValueError(f"the left one has {len(a[0])} columns, the right one {len(b)} rows")
    return [[sum(row[k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for row in a]


def turned(matrix: Matrix) -> Matrix:
    """The transpose: rows become columns."""
    return [list(column) for column in zip(*matrix, strict=True)]


def identity(n: int) -> Matrix:
    """The matrix that changes nothing: ones from the top left to the bottom right."""
    return [[float(i == j) for j in range(n)] for i in range(n)]


def undo_two_by_two(m: Matrix) -> Matrix:
    """The inverse of a matrix with two rows and two columns. There is none if both columns say the same."""
    (a, b), (c, d) = m
    size = a * d - b * c
    if size == 0:
        raise ValueError("cannot be undone: both columns say the same")
    return [[d / size, -b / size], [-c / size, a / size]]
