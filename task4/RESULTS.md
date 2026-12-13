# Task 4 Results — Titanic Decision Tree Classifier

**Goal:** Predict whether a passenger survived (`survived`, 0 or 1) using `pclass`, `sex` (female=1, male=0), `age`, and `fare`.

## Setup
- Dataset: `sns.load_dataset("titanic")`, dropped 177 rows missing `age` so **714 rows** left.
- Split: 80/20 stratified (`random_state=42`) -> **571 train**, **143 test** (40.6% survived in both).
- Model: `DecisionTreeClassifier(max_depth=4, random_state=42)` fit on the training set only.

## Numbers on the test set (143 rows)
| Metric | Result |
| --- | --- |
| Baseline (always guess majority) | **59.4%** (0.594) |
| Train accuracy (`max_depth=4`) | **84.8%** (0.848) |
| Test accuracy (`max_depth=4`) | **79.7%** (0.797) |
| Improvement over baseline | **+20.3 percentage points** |
| Probability MSE (Brier score) | **0.1519** |

Confusion matrix:
- **TN = 72** (did not survive, predicted no)
- **FP = 13** (did not survive, predicted yes)
- **FN = 16** (survived, predicted no)
- **TP = 42** (survived, predicted yes)

Feature importances:
- `sex`: **0.545**
- `pclass`: **0.235**
- `age`: **0.138**
- `fare`: **0.082**

## Overfitting check (`max_depth` 1 to 12)
Test accuracy actually peaked at `max_depth=3` (**81.1%**, train **81.8%**) and was **79.7%** at `max_depth=4`. After depth 4, training accuracy kept rising up to **96.8%** (`max_depth=12`) while test accuracy slipped to **76.2%–77.6%** — basically the tree started memorizing training noise.

## Limitations
- **Small test set:** Only 143 passengers in the test split, so one wrong prediction changes accuracy by ~0.7%.
- **Dropped rows:** Dropping missing ages removed 177 passengers (~20% of the data).
- **Only 4 features:** Left out family size, embarkation port, and cabin/deck.
- **Just a learning model:** Built on historical data for practice, not real-world use.
