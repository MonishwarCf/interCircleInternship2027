"""Streamlit app for predicting Titanic survival probability (Task 5)."""

from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Titanic Survival Predictor",
    page_icon="🚢",
    layout="centered",
)

# Same feature order used when training in task4/titanic_classifier.ipynb
FEATURES = ["pclass", "sex", "age", "fare"]
MODEL_PATH = Path(__file__).parent / "model.joblib"


@st.cache_resource
def load_model(path: Path):
    if not path.exists():
        raise FileNotFoundError(f"Model file not found at {path}")
    return joblib.load(path)


st.title("Would this passenger have survived?")
st.write(
    "A small practice app using a Decision Tree (`max_depth=4`) "
    "trained on the historical Titanic passenger dataset."
)

st.divider()

col1, col2 = st.columns(2)

with col1:
    pclass = st.selectbox(
        "Ticket class",
        options=[1, 2, 3],
        index=1,
        format_func=lambda x: {1: "1st Class", 2: "2nd Class", 3: "3rd Class"}[x],
    )
    sex = st.radio(
        "Sex",
        options=["female", "male"],
        index=0,
        horizontal=True,
    )

with col2:
    age = st.slider("Age", min_value=1, max_value=80, value=30, step=1)
    fare = st.slider("Fare paid (USD)", min_value=0.0, max_value=520.0, value=32.0, step=1.0)

st.divider()

if st.button("Predict", type="primary", use_container_width=True):
    try:
        model = load_model(MODEL_PATH)
    except FileNotFoundError:
        st.error("Missing `model.joblib`. Run `task4/titanic_classifier.ipynb` first to generate it.")
        st.stop()
    except Exception as exc:
        st.error(f"Could not load the model: {exc}")
        st.stop()

    try:
        sex_num = 1 if sex == "female" else 0
        if not (1 <= age <= 80) or not (0.0 <= fare <= 520.0) or pclass not in (1, 2, 3):
            st.warning("One of the inputs is out of range.")
            st.stop()

        row = pd.DataFrame([[pclass, sex_num, float(age), float(fare)]], columns=FEATURES)
        chance = float(model.predict_proba(row)[0][1])
        label = "Likely to survive" if chance >= 0.5 else "Unlikely to survive"
    except Exception as exc:
        st.error(f"Couldn't run prediction: {exc}")
        st.stop()

    m1, m2 = st.columns(2)
    m1.metric("Estimated survival chance", f"{chance:.1%}")
    m2.metric("Prediction", label)

    st.progress(chance)
    with st.expander("See raw input row"):
        st.dataframe(row, hide_index=True, use_container_width=True)

st.caption(
    "Model: scikit-learn DecisionTreeClassifier (max_depth=4) trained on 714 Titanic rows "
    "(pclass, sex, age, fare). Just a learning project on old historical data — not advice. "
    "Nothing you enter here is saved."
)
