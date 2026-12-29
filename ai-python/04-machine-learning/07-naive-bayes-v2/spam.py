"""Sorting texts with scikit-learn: count the words, weigh them, and let naive Bayes choose a drawer."""

import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline, make_pipeline

TOPICS = {
    "bill": [
        "invoice amount too high", "please correct my invoice", "charged twice this month", "refund the wrong amount",
        "payment did not arrive", "question about the bill", "the amount on the bill is wrong", "when is the payment due",
    ],
    "delivery": [
        "parcel has not arrived", "where is my parcel", "delivery was too late", "the box arrived broken", "driver did not ring",
        "change the delivery address", "parcel went to a neighbour", "tracking shows nothing",
    ],
    "password": [
        "forgot my password", "cannot log in", "account is locked", "reset link does not work", "log in fails every time",
        "change my password please", "new phone and cannot log in", "code for log in never comes",
    ],
}
FILLER = ["hello", "please help", "thank you", "this is urgent", "i am very unhappy", "good morning", "best wishes", "again", "as i said last week"]


def letters(n: int, seed: int, mixed: float = 0.15) -> tuple[list[str], list[str]]:
    """Letters to a company: two sentences on the topic and some politeness; now and then one sentence belongs to another topic."""
    rng = np.random.default_rng(seed)
    texts, topics = [], []
    for _ in range(n):
        topic = str(rng.choice(list(TOPICS)))
        other = str(rng.choice(list(TOPICS))) if rng.random() < mixed else topic
        parts = [rng.choice(TOPICS[topic]), rng.choice(TOPICS[other]), *rng.choice(FILLER, 2, replace=False)]
        texts.append(" ".join(parts[i] for i in rng.permutation(4)))
        topics.append(topic)
    return texts, topics


def sorter(weighed: bool = False, pairs: bool = False) -> Pipeline:
    """Words become columns with counts. `weighed` makes words small that appear everywhere, `pairs` counts pairs of words too."""
    vectorizer = (TfidfVectorizer if weighed else CountVectorizer)(ngram_range=(1, 2) if pairs else (1, 1))
    return make_pipeline(vectorizer, MultinomialNB())


def rival() -> Pipeline:
    return make_pipeline(CountVectorizer(), LogisticRegression(max_iter=1000))


def strongest(model: Pipeline, topic: str, n: int = 4) -> list[str]:
    """The words that speak most clearly for a topic, compared with the average of the others."""
    names, bayes = model[0].get_feature_names_out(), model[1]
    row = list(bayes.classes_).index(topic)
    others = np.delete(bayes.feature_log_prob_, row, axis=0).mean(axis=0)
    return [str(w) for w in names[np.argsort(others - bayes.feature_log_prob_[row])[:n]]]
