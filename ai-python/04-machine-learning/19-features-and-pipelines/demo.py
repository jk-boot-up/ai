"""Follows the treasurer of a sports club, who wants to know who will stay, and only has a messy table."""


import io

import joblib
import pandas as pd
from recipe import DATES, NUMBERS, WORDS, careless, mark, members, recipe


def main() -> None:
    table, stays = members()
    print("A messy table")
    print("  " + table.head(4).to_string(index=False).replace("\n", "\n  "))
    print(f"  holes: {', '.join(f'{c} {table[c].isna().mean():.0%}' for c in table if table[c].isna().any())}; spellings of the city: {table['city'].nunique()}")

    print("\nThrow it all away?")
    score, left = careless(table, stays)
    print(f"  {stays.mean():.0%} stay, so always saying the same is right in {max(stays.mean(), 1 - stays.mean()):.0%}")
    print(f"  only whole rows and only numbers: {left:,} of {len(table):,} rows are left, {score:.0%} right")

    model = recipe().fit(table, stays)
    names = model[0].get_feature_names_out()
    print("\nThe recipe")
    print(f"  {table.shape[1]} messy columns become {len(names)} clean ones")
    print(f"  {', '.join(names)}")
    print(f"  {mark(recipe(), table, stays):.0%} right with all rows")

    print("\nWhat each part is worth")
    for name, gone in (("numbers", NUMBERS), ("words", WORDS), ("dates", DATES)):
        smaller = recipe()
        smaller[0].transformers = [t for t in smaller[0].transformers if t[0] != name]
        print(f"  without the {name:<8} {mark(smaller, table.drop(columns=gone), stays):.0%}")

    print("\nWhat speaks for staying")
    weights = sorted(zip(model[-1].coef_[0], names, strict=True))
    for w, n in [*weights[::-1][:3], *weights[:3]]:
        print(f"  {n:<18} {w:+.2f}")

    print("\nA new member, never seen before")
    new = pd.DataFrame([{"age": None, "income": 6000, "city": "GENEVA", "pet": "dog", "since": "2020-06-01"}])
    print(f"  no age, and an unknown city: stays with {model.predict_proba(new)[0, 1]:.0%}")

    print("\nTake the recipe along")
    box = io.BytesIO()
    joblib.dump(model, box)
    box.seek(0)
    print(f"  stored in {len(box.getvalue()) / 1000:.0f} kB; the same answer after loading: {joblib.load(box).predict_proba(new)[0, 1] == model.predict_proba(new)[0, 1]}")


if __name__ == "__main__":
    main()
