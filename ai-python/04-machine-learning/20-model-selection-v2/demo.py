"""Follows the owner of a restaurant who has four consultants and no idea whom to believe."""

from choose import around, candidates, guests, marks, searches, work


def main() -> None:
    X, y = guests(3000)
    X_old, y_old, X_new, y_new = X[:600], y[:600], X[600:], y[600:]
    print("Four consultants")
    for name, model in candidates().items():
        average, varies = marks(model, X_old, y_old)
        print(f"  {name:<20} {average:.0%}, give or take {varies * 100:.0f} points")

    print("\nThree ways to search")
    found = {}
    for name, search in searches().items():
        found[name] = search.fit(X_old, y_old)
        s = found[name].best_params_
        print(f"  {name:<15} {work(found[name], len(y_old)):>4.0f} full tries: {found[name].best_score_:.1%} with C {s['svc__C']:.2g}, gamma {s['svc__gamma']:.2g}")

    print("\nThe final exam")
    plain = candidates()["support vectors"].fit(X_old, y_old).score(X_new, y_new)
    print(f"  without any search: {plain:.1%}")
    for name, search in found.items():
        print(f"  {name:<15} {search.score(X_new, y_new):.1%}")

    print("\nHow honest was the promise")
    darts = searches()["random darts"]
    print(f"  the search says {found['random darts'].best_score_:.1%}")
    print(f"  an exam around the search says {around(darts, X_old, y_old):.1%}")

    print("\nWould more examples help")
    for n in (75, 150, 300, 600):
        print(f"  {n:>3} guests: {found['random darts'].best_estimator_.fit(X_old[:n], y_old[:n]).score(X_new, y_new):.0%} on new ones")


if __name__ == "__main__":
    main()
