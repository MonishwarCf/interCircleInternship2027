# Task 5 — Titanic Survival Predictor (Streamlit App)

InternCircle Project 05. Wraps the Decision Tree model from Task 4 into a small interactive Streamlit app with sliders and live probability output.

## Files
- [app.py](app.py) — Streamlit app (`@st.cache_resource`, input checks, friendly error messages)
- [model.joblib](model.joblib) — trained `DecisionTreeClassifier(max_depth=4, random_state=42)` from Task 4
- [requirements.txt](requirements.txt) — pinned package versions

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Push this `task5/` folder to a public GitHub repo.
2. Open [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **New app**, pick the repo, branch, and `app.py`, then hit **Deploy**.
4. Open the live link (check it on your phone too) and grab a screenshot of a prediction for submission.
