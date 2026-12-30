"""Puts the same places on four kinds of shelves, and asks each of them the same questions."""

import tempfile
from pathlib import Path

import faiss
from shelves import all_of_them, drawers, found, look_again, many, megabytes, paths, short_notes


def main() -> None:
    x, questions = many(60_000), many(200, seed=1)
    exact = all_of_them(x)
    truth = exact.search(questions, 10)[1]
    print("The honest shelf")
    print(f"  {len(x):,} places with {x.shape[1]} numbers each")
    print(f"  look at all of them: {found(exact, questions, truth):.0%} found, {megabytes(exact):.0f} MB")

    few = drawers(x)
    print("\nDrawers from the shop")
    print(f"  {few.nlist} drawers, {few.nprobe} of them opened: {found(few, questions, truth):.0%} found, {megabytes(few):.0f} MB")

    net = paths(x)
    print("\nA net of paths")
    for patience in (16, 64, 256):
        net.hnsw.efSearch = patience
        print(f"  keeps {patience:>3} candidates in mind: {found(net, questions, truth):.0%} found")
    print(f"  it needs {megabytes(net):.0f} MB")

    rough = short_notes(x)
    print("\nOnly short notes")
    print(f"  {rough.pq.M} small numbers for each place: {megabytes(rough):.0f} MB, {found(rough, questions, truth):.0%} found")
    print(f"  fetch 50, and compare those exactly: {look_again(rough, x, questions, truth):.0%} found")

    print("\nSave it and open it again")
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "shelf.faiss"
        faiss.write_index(rough, str(file))
        again = faiss.read_index(str(file))
    same = (again.search(questions, 10)[1] == rough.search(questions, 10)[1]).all()
    print(f"  {again.ntotal:,} places are back, the same answers as before: {'yes' if same else 'no'}")


if __name__ == "__main__":
    main()
