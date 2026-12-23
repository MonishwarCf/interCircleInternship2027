# Task 5 — Titanic Survival Predictor (Streamlit App)

InternCircle Project 05. Wraps the Decision Tree model from Task 4 (trained on the Seaborn `titanic` dataset) into an interactive Streamlit app with sliders and live survival probability output.

**Live App:** https://interncircletask5.streamlit.app/

## Files
- [app.py](app.py) — Streamlit app (`@st.cache_resource`, input checks, friendly error messages)
- [model.joblib](model.joblib) — trained `DecisionTreeClassifier(max_depth=4, random_state=42)` from Task 4
- [requirements.txt](requirements.txt) — pinned package versions

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deployment (Streamlit Community Cloud)
- **Repository:** `MonishwarCf/interCircleInternship2027`
- **Branch:** `main`
- **Main file path:** `task5/app.py`
- **Live URL:** https://interncircletask5.streamlit.app/

## Prediction Screenshot
![Prediction screenshot](Screenshot%202026-12-23%20194808.png)
