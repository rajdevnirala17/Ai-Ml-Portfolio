# Gaps (things I forgot or got wrong)

## Pandas
- Load a CSV: `data = pd.read_csv("titanic.csv")`
  (I wrote `csv.load`, which doesn't exist. Call it on `pd`, and the name starts with `read_`.)
- `shape` is an attribute, so no parentheses: `data.shape` gives `(rows, columns)`
  (I wrote `data.shape(2,4)`, which crashes with "tuple is not callable".)
- Methods need parentheses: `data.describe()`, not `data.describe`
  (Without `()` it prints the method itself, not the statistics.)
- Attributes (no parentheses): `shape`, `columns`, `dtypes`
- Methods (parentheses): `head()`, `info()`, `describe()`

## First look at any dataset
- `head()`: first 5 rows
- `shape`: `(rows, columns)`
- `info()`: column types and non-null counts, so I can spot missing data (it prints by itself, no `print()` needed)
- `describe()`: count, mean, std, min, quartiles, max for numeric columns