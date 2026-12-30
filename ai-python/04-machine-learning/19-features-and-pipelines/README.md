# Features and Pipelines

**Holes, three spellings of the same city, dates as text. One recipe turns the mess into a model that you can trust.**

![every row goes through the same kitchen](docs/images/one-recipe-for-everything.svg)

In films, people train models. In real life, they clean tables. Real data have holes, typing mistakes and columns that say nothing in the form they are in.

A pipeline puts all of this work into one recipe: fill, tidy, change, learn. It is learned as a whole, tested as a whole and stored as a whole. So the kitchen for the exam is the same as the kitchen for real life.

- **[The story, step by step](docs/explained.md)**, with a picture for each step
- **[The animation](docs/animation.html)**, spoken, with a switch for the audio and a light, a medium and a dark theme. Open it from a copy of the repository on your computer.
- **How to run it, step by step:** [Markdown](docs/how-to-run.md), [HTML](docs/how-to-run.html), [PDF](docs/how-to-run.pdf)

## Run it

```bash
./run.sh     # the demo
./test.sh    # the tests, which also check what the demo prints
```

The demo took about 4 seconds and about 170 MB of memory on a computer with 8 GB.

## New words

| Word | What it means |
| --- | --- |
| **feature** | a column that the model gets to see |
| **imputing** | filling a hole, for example with the median |
| **one-hot** | a word becomes several columns, one for each possible value |
| **pipeline** | all steps in a fixed order, as one object |
| **leakage** | something from the exam slips into the learning |
| **feature engineering** | making columns that say what matters |

## Best, average and worst case

|  | Best | Average | Worst |
| --- | --- | --- | --- |
| Time to prepare, n rows, k columns | O(n · k) | O(n · k) | O(n · k · log n) for the medians |
| Time for one new row | O(k) | O(k) | O(k) |
| Space | O(k) | O(n · values) while learning, without the zeros | a word column in which every value is different: one new column for each row |

How good the result is depends more on the columns than on the model.

## The code

From [recipe.py](recipe.py):

```python
def tidy_words(table: pd.DataFrame) -> pd.DataFrame:
    """The same city always gets the same spelling."""
    return table.apply(lambda column: column.astype("str").str.strip().str.lower().where(column.notna()))
```

```python
def years_since(table: pd.DataFrame) -> pd.DataFrame:
    """A date as text says nothing to a model. The years since then do."""
    return table.apply(lambda column: (pd.Timestamp("2024-01-01") - pd.to_datetime(column)).dt.days / 365.25)
```

```python
def recipe() -> Pipeline:
    """All steps in one object. Everything that must be learned, such as averages, is learned from the training data only."""
    even = FunctionTransformer(np.log1p, feature_names_out="one-to-one")
    tidy = FunctionTransformer(tidy_words, feature_names_out="one-to-one")
    years = FunctionTransformer(years_since, feature_names_out="one-to-one")
    unknown = SimpleImputer(strategy="constant", fill_value="unknown", missing_values=np.nan)
    numbers = make_pipeline(SimpleImputer(strategy="median", add_indicator=True), even, StandardScaler())
    words = make_pipeline(tidy, unknown, OneHotEncoder(handle_unknown="ignore"))
    dates = make_pipeline(years, even, StandardScaler())
    parts = [("numbers", numbers, NUMBERS), ("words", words, WORDS), ("dates", dates, DATES)]
    prepare = ColumnTransformer(parts, verbose_feature_names_out=False)
    return Pipeline([("prepare", prepare), ("model", LogisticRegression(max_iter=500))])
```

```python
def careless(table: pd.DataFrame, stays: pd.Series) -> tuple[float, int]:
    """What many people do first: throw away every row with a hole, and use only the numbers. Returns the mark and how many rows are left."""
    whole = table.dropna()
    model = make_pipeline(StandardScaler(), LogisticRegression())
    return float(cross_val_score(model, whole[NUMBERS], stays[whole.index], cv=5).mean()), len(whole)
```

```python
def mark(model: Pipeline, table: pd.DataFrame, stays: pd.Series) -> float:
    return float(cross_val_score(model, table, stays, cv=5).mean())
```

| File | What is in it |
| --- | --- |
| [recipe.py](recipe.py) | From a messy table to a model that can be trusted: one recipe that prepares, learns and guesses. |
| [demo.py](demo.py) | Follows the treasurer of a sports club, who wants to know who will stay, and only has a messy table. |
| [test_demo.py](test_demo.py) | The demo has to print exactly what the documents and the animation quote. |
| [test_recipe.py](test_recipe.py) | Tests of every step of the recipe. |

## Common mistakes

| The mistake | What to do |
| --- | --- |
| Filling holes before splitting | The median then knows the exam. Inside the recipe, it cannot happen. |
| Throwing away rows with holes | Here, a third of all members would be lost, and perhaps a special third |
| Preparing by hand, once for learning and once for later | Sooner or later, the two will differ. Store the recipe and not only the model. |

## When to use it, and when not

- **Yes:** Always, as soon as a table comes from real life
- **No:** Clever columns that nobody understands, for a gain that nobody notices

## Try it yourself

1. Why is "the age is missing" a column of its own?

   <details><summary>Answer</summary>

   Whoever does not tell their age may be different from the others. So the hole itself can be useful.

   </details>

2. Why does the city become three columns, and not the numbers 1, 2 and 3?

   <details><summary>Answer</summary>

   Zurich is not three times Bern. Numbers would claim an order that does not exist.

   </details>

3. What happens with a member from Geneva?

   <details><summary>Answer</summary>

   All city columns are zero, and the rest decides.

   </details>

## Sources

- The members are made up.

---

Machine learning. [All projects](../../index.md)
