"""Follows the apples again, with the library that most people use for this."""

from exam import five_exams, learners, marks, pick_apples
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split


def main() -> None:
    X, y = pick_apples(200, 3)
    print("A table and a column of answers")
    print(f"  X has {X.shape[0]} rows and {X.shape[1]} columns, y has {len(y)} answers")
    for row, answer in zip(X[:3], y[:3], strict=True):
        print(f"  red {row[0]:>4}, soft {row[1]:>4}: {'good' if answer else 'bad'}")

    print("\nFit and predict")
    X_train, X_new, y_train, y_new = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
    model = LogisticRegression().fit(X_train, y_train)
    print(f"  learned from {len(X_train)} apples, {len(X_new)} are kept for the exam")
    print(f"  an apple with red 8 and soft 2: {'good' if model.predict([[8, 2]])[0] else 'bad'}, {model.predict_proba([[8, 2]])[0, 1]:.0%} sure")

    print("\nThree models, one exam")
    for name, (old, new) in marks(X, y).items():
        print(f"  {name:<16} known apples {old:.0%}, new apples {new:.0%}")

    print("\nOne exam can be lucky")
    scores = [marks(X, y, seed)["a straight line"][1] for seed in range(20)]
    print(f"  20 different splits of the same apples: marks from {min(scores):.0%} to {max(scores):.0%}")

    print("\nFive exams")
    for name, model in learners().items():
        scores = five_exams(model, X, y)
        print(f"  {name:<16} {' '.join(f'{s:.0%}' for s in scores)}   on average {scores.mean():.0%}")


if __name__ == "__main__":
    main()
