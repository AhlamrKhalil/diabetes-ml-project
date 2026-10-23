"""Diabetes Risk Prediction — Streamlit web UI."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from src.ml.constants import DEFAULT_MODEL_PATH, FEATURE_COLUMNS
from src.ml.predict import predict_patient_with_details
from streamlit_app.styles import APP_CSS
from streamlit_app.validation import (
    FIELD_HINTS,
    FIELD_LABELS,
    FIELD_RULES,
    WIZARD_STEPS,
    validate_all_fields,
    validate_field,
)

APP_DIR = Path(__file__).resolve().parent
HERO_PHOTO = APP_DIR / "assets" / "hero.jpg"

DISCLAIMER = (
    "Educational demonstration only — not a medical diagnosis or personal health advice."
)

STEP_NAV_LABELS = ("Background", "Measurements", "Review")


def init_session_state() -> None:
    defaults = {
        "screen": "landing",
        "wizard_step": 1,
        "form_values": {name: None for name in FEATURE_COLUMNS},
        "last_result": None,
        "last_error": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def render_disclaimer() -> None:
    st.markdown(f'<p class="disclaimer">{DISCLAIMER}</p>', unsafe_allow_html=True)


def render_step_nav(current_step: int) -> None:
    parts = []
    for index, name in enumerate(STEP_NAV_LABELS, start=1):
        if index == current_step:
            state = "active"
        elif index < current_step:
            state = "done"
        else:
            state = ""
        parts.append(
            f'<div class="step-nav-item {state}">'
            f'<span class="step-num">{index}</span>'
            f'<span class="step-name">{name}</span>'
            f"</div>"
        )
    st.markdown(f'<div class="step-nav">{"".join(parts)}</div>', unsafe_allow_html=True)


def render_hero_image() -> None:
    st.markdown('<div class="hero-photo-wrap">', unsafe_allow_html=True)
    if HERO_PHOTO.exists():
        st.image(str(HERO_PHOTO), use_container_width=True)
    else:
        st.markdown('<div class="hero-frame" aria-hidden="true"></div>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)


def probability_ring_html(probability: float) -> str:
    pct = max(0.0, min(100.0, probability * 100.0))
    return f"""
    <div class="probability-ring" style="
      background: radial-gradient(circle at center, #FAFAF8 58%, transparent 59%),
                  conic-gradient(#829B87 {pct}%, #E4E9E2 {pct}% 100%);
    ">
      {pct:.0f}%
    </div>
    """


def outcome_label(prediction: int) -> str:
    if prediction == 1:
        return "The model’s predicted class is positive (diabetes in the training labels)."
    return "The model’s predicted class is negative (no diabetes in the training labels)."


def default_for_field(name: str):
    defaults = {
        "Pregnancies": 1,
        "Glucose": 120,
        "BloodPressure": 70,
        "SkinThickness": 20,
        "Insulin": 80,
        "BMI": 25.0,
        "DiabetesPedigreeFunction": 0.35,
        "Age": 30,
    }
    return defaults[name]


def render_landing() -> None:
    copy_col, image_col = st.columns([1.2, 0.9], gap="large")

    with copy_col:
        st.title("Diabetes Risk Prediction")
        st.write(
            "Explore how a machine learning model uses health measurements to make predictions."
        )
        render_disclaimer()
        st.markdown('<div class="cta-wrap">', unsafe_allow_html=True)
        if st.button("Get started", type="primary"):
            st.session_state.screen = "wizard"
            st.session_state.wizard_step = 1
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    with image_col:
        render_hero_image()


def render_field_input(name: str) -> None:
    rules = FIELD_RULES[name]
    label = f"{FIELD_LABELS[name]} ({rules['unit']})"
    current = st.session_state.form_values.get(name)
    fallback = default_for_field(name)

    if rules["integer"]:
        value = st.number_input(
            label,
            min_value=int(rules["min"]),
            max_value=int(rules["max"]),
            value=int(current) if current is not None else int(fallback),
            step=1,
            key=f"input_{name}",
        )
        st.session_state.form_values[name] = int(value)
    else:
        value = st.number_input(
            label,
            min_value=float(rules["min"]),
            max_value=float(rules["max"]),
            value=float(current) if current is not None else float(fallback),
            step=0.01,
            format="%.2f",
            key=f"input_{name}",
        )
        st.session_state.form_values[name] = float(value)

    st.markdown(f'<p class="field-hint">{FIELD_HINTS[name]}</p>', unsafe_allow_html=True)


def render_nav_buttons(step_index: int, can_continue: bool, continue_label: str) -> None:
    col_back, col_next = st.columns(2)
    with col_back:
        if st.button("Back", use_container_width=True, key=f"back_{step_index}"):
            if step_index == 1:
                st.session_state.screen = "landing"
            else:
                st.session_state.wizard_step -= 1
            st.rerun()
    with col_next:
        if st.button(continue_label, type="primary", use_container_width=True, key=f"next_{step_index}"):
            if can_continue:
                st.session_state.wizard_step += 1
                st.rerun()


def render_wizard() -> None:
    step_index = st.session_state.wizard_step
    step = WIZARD_STEPS[step_index - 1]

    render_step_nav(step_index)
    st.subheader(step["title"])
    st.write(step["description"])

    if step_index in (1, 2):
        for field_name in step["fields"]:
            render_field_input(field_name)

        errors = [
            validate_field(name, st.session_state.form_values.get(name))
            for name in step["fields"]
        ]
        errors = [e for e in errors if e]
        for error in errors:
            st.error(error)

        render_nav_buttons(step_index, can_continue=not errors, continue_label="Continue")

    if step_index == 3:
        for name in FEATURE_COLUMNS:
            value = st.session_state.form_values.get(name)
            unit = FIELD_RULES[name]["unit"]
            st.markdown(
                f'<div class="review-row">'
                f'<span class="review-label">{FIELD_LABELS[name]}</span>'
                f"<span>{value} {unit}</span></div>",
                unsafe_allow_html=True,
            )

        review_errors = validate_all_fields(st.session_state.form_values)
        for error in review_errors:
            st.error(error)

        col_back, col_predict = st.columns(2)
        with col_back:
            if st.button("Back", use_container_width=True, key="back_review"):
                st.session_state.wizard_step = 2
                st.rerun()
        with col_predict:
            if st.button("Run prediction", type="primary", use_container_width=True, key="predict"):
                if review_errors:
                    st.session_state.last_error = review_errors[0]
                else:
                    try:
                        model_missing = not Path(DEFAULT_MODEL_PATH).exists()
                        if model_missing:
                            with st.spinner("Preparing the model. This can take a moment the first time."):
                                result = predict_patient_with_details(
                                    st.session_state.form_values
                                )
                        else:
                            result = predict_patient_with_details(
                                st.session_state.form_values
                            )
                        st.session_state.last_result = result
                        st.session_state.last_error = None
                        st.session_state.screen = "result"
                    except RuntimeError as exc:
                        st.session_state.last_error = str(exc)
                    except Exception:
                        st.session_state.last_error = (
                            "The prediction could not be completed. Please try again."
                        )
                st.rerun()

    if st.session_state.last_error and st.session_state.screen == "wizard":
        st.warning(st.session_state.last_error)

    render_disclaimer()


def render_result() -> None:
    result = st.session_state.last_result
    if not result:
        st.session_state.screen = "wizard"
        st.rerun()
        return

    render_step_nav(3)
    st.subheader("Your result")

    probability = result.get("positive_class_probability")
    if probability is not None:
        st.markdown(probability_ring_html(probability), unsafe_allow_html=True)
        st.write(
            "This circle shows the model-estimated probability of the positive class "
            "(Outcome = 1). It is not a clinically validated personal risk percentage."
        )
    else:
        st.info("This model does not provide class probabilities. Only the predicted class is shown.")

    st.markdown(
        f'<p class="result-class">{outcome_label(result["prediction"])}</p>',
        unsafe_allow_html=True,
    )
    render_disclaimer()

    st.markdown('<div class="cta-wrap">', unsafe_allow_html=True)
    if st.button("Start again", type="primary", key="start_over"):
        st.session_state.screen = "landing"
        st.session_state.wizard_step = 1
        st.session_state.last_result = None
        st.session_state.last_error = None
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)


def main() -> None:
    st.set_page_config(
        page_title="Diabetes Risk Prediction",
        layout="centered",
        initial_sidebar_state="collapsed",
    )
    st.markdown(APP_CSS, unsafe_allow_html=True)
    init_session_state()

    if st.session_state.screen == "landing":
        render_landing()
    elif st.session_state.screen == "wizard":
        render_wizard()
    else:
        render_result()


if __name__ == "__main__":
    main()
