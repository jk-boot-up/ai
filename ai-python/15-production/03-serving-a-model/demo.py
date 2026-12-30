"""Follows questions about the rent to a model that lives behind a web address."""

import json
import tempfile
import threading
from pathlib import Path

from service import train
from visitor import Running, complaint

FLAT = {"size": 60, "floor": 2, "street": "quiet"}


def main() -> None:
    with tempfile.TemporaryDirectory() as folder:
        file = Path(folder) / "model.json"
        file.write_text(json.dumps(train("simple", 1)))
        with Running(file) as shop:
            print("A model behind an address")
            print(f"  is anybody there: {shop.ask('/health')[1]}")
            print(f"  the question: {json.dumps(FLAT)}")
            print(f"  the answer: {json.dumps(shop.ask('/rent', FLAT)[1])}")

            print("\nCheck what comes in")
            for wrong in ({"size": "large", "floor": 2, "street": "quiet"}, {"size": 60, "floor": 2}, {"size": 60000, "floor": 2, "street": "quiet"}):
                state, a = shop.ask("/rent", wrong)
                print(f"  {json.dumps(wrong)}")
                print(f"    refused with {state}: {complaint(a)}")

            got: list[int] = []
            crowd = [threading.Thread(target=lambda: got.append(shop.ask("/rent", FLAT)[0])) for _ in range(50)]
            for t in crowd:
                t.start()
            for t in crowd:
                t.join()
            print("\nFifty at once")
            c = shop.ask("/count")[1]
            print(f"  answered: {got.count(200)} of {len(crowd)}")
            print(f"  answers so far: {c['answers']}, and the model was loaded {c['loads']} time")

            print("\nA new model, and nobody notices")
            file.write_text(json.dumps(train("with floor and street")))
            print(f"  the file is there, and still the old one answers: {shop.ask('/rent', FLAT)[1]['model']}")
            shop.ask("/reload", {})
            print(f"  after the exchange: {json.dumps(shop.ask('/rent', FLAT)[1])}")

            print("\nA broken model stays outside")
            file.write_text(json.dumps({"name": "broken", "weights": [-9999, 0, 0, 0]}))
            state, a = shop.ask("/reload", {})
            print(f"  refused with {state}: {complaint(a)}")
            print(f"  still answering: {shop.ask('/rent', FLAT)[1]['model']}")


if __name__ == "__main__":
    main()
