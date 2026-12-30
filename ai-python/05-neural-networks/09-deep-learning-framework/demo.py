"""Follows a photo album through the library: shapes, shared memory, precision, building blocks and the graphics chip."""

import torch
from tensors import Network, best_device, learn, memory, same_box, sizes


def main() -> None:
    torch.set_num_threads(2)
    print("An album of photos")
    album = torch.arange(2 * 3 * 4 * 5).reshape(2, 3, 4, 5)
    print(f"  {album.shape[0]} photos, {album.shape[1]} colours, {album.shape[2]} rows, {album.shape[3]} columns: {album.numel()} numbers")
    print(f"  the first photo: {list(album[0].shape)}; the average of each colour: {list(album.float().mean(dim=(2, 3)).shape)}")

    print("\nLook at it differently")
    rows = album.reshape(2, 60)
    rows[0, 0] = 99
    print(f"  as two long rows: {list(rows.shape)}; change one number there, and the album says {album[0, 0, 0, 0].item()}")
    print(f"  the same numbers in memory: {same_box(album, rows)}; after a copy: {same_box(album, rows.clone())}")

    print("\nTables that stretch")
    prices, days = torch.tensor([[2.0], [3.0], [5.0]]), torch.tensor([1.0, 0.5])
    print(f"  3 prices times 2 kinds of days: {(prices * days).tolist()}")

    print("\nHow exactly do you write")
    million = torch.ones(1_000_000)
    for kind, name in ((torch.float64, "very exact"), (torch.float32, "normal"), (torch.float16, "half"), (torch.int8, "a quarter")):
        print(f"  {name:<11} {memory(million.to(kind)) / 1e6:.0f} MB for a million weights")
    third = torch.tensor(1 / 3)
    print(f"  one third, normal: {third.item():.7f}; half: {third.half().item():.7f}")

    print("\nBuilding blocks")
    net = Network(8, 16, 2, 2)
    print("  " + ", ".join(f"{name}: {n:,}" for name, n in sizes(net)))
    print(f"  {len(list(net.parameters()))} tables of weights, {sum(p.numel() for p in net.parameters()):,} weights")

    print("\nThe same training on another chip")
    here, there = learn(torch.device("cpu")), learn(best_device())
    print(f"  on the processor:  surprise {here[0]:.2f} at first, {here[-1]:.2f} at the end")
    print(f"  on the best chip:  surprise {there[0]:.2f} at first, {there[-1]:.2f} at the end")


if __name__ == "__main__":
    main()
