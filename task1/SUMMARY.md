# Task 1 Summary — Titanic EDA

Quick recap of what I did and found on the Titanic dataset (`sns.load_dataset("titanic")`, 891 rows, 15 columns). Overall survival rate in the dataset is **38.4%** (342 out of 891).

## How I cleaned the data
- **Age (177 missing, 19.87%):** Instead of dropping almost 20% of the passengers, I filled missing ages with the median age of people in the same ticket class and sex. Median seemed safer than mean since ages skew a bit.
- **Deck (688 missing, 77.22%):** Dropped the whole column. Most of it is empty, so guessing values would just add noise.
- **Embarked / embark_town (2 missing each):** Filled with the most common value (`S` / `Southampton`). It's only two rows so it barely changes anything.
- **Duplicates (118 rows, 13.2%):** Left them in. Seaborn's version of Titanic doesn't include names, ticket numbers, or cabin IDs, so different people with the same class, age, sex, and fare look like duplicates. I checked survival rates with and without them and the gap was pretty much the same.

## Answers to my 3 questions
1. **Did women survive more than men?** Yes — **74.2%** of women survived (233 of 314), compared to **18.9%** of men (109 of 577).
2. **Did ticket class matter?** Yes — 1st class had a **63.0%** survival rate (136 of 216), 2nd class **47.3%** (87 of 184), and 3rd class **24.2%** (119 of 491).
3. **Was age related to survival?** Partly — kids aged 0–12 did best at **58.0%** (40 of 69), teens 13–18 were **42.9%** (30 of 70), middle-aged 41–60 were **39.1%** (50 of 128), adults 19–40 were **36.0%** (217 of 602), and seniors 61+ were **22.7%** (5 of 22).

## Extra stuff I checked
- Combining class and sex made the gap even clearer: 1st-class women survived at **96.8%** and 2nd-class women at **92.1%**, while 3rd-class women were **50.0%**. For men it was **36.9%** (1st), **15.7%** (2nd), and **13.5%** (3rd).
- By port: Cherbourg **55.4%**, Queenstown **39.0%**, Southampton **33.9%**.

One caveat: these are just patterns in the data, not proof that age or class alone caused someone to survive. Lifeboat access, evacuation rules, and cabin location obviously mattered too.
