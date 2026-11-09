"""Diabetes Risk Prediction — Streamlit web UI."""

from __future__ import annotations

from html import escape
from pathlib import Path

import streamlit as st

from src.ml.constants import DEFAULT_MODEL_PATH, FEATURE_COLUMNS
from src.ml.predict import predict_patient_with_details
from streamlit_app.styles import APP_CSS
from streamlit_app.validation import (
    FIELD_HINTS,
    FIELD_LABELS,
    FIELD_RULES,
    REVIEW_GROUPS,
    WIZARD_STEPS,
    validate_all_fields,
    validate_field,
)

DISCLAIMER = (
    "Educational demonstration only — not a medical diagnosis or personal health advice."
)

STEP_NAV_LABELS = ("Background", "Measurements", "Review")
RESULT_NAV_LABELS = ("Background", "Measurements", "Result")

STEP_COPY = {
    1: (
        "Background",
        "Age, pregnancies, and the family-history score.",
    ),
    2: (
        "Measurements",
        "The clinical measurements used by the saved model.",
    ),
    3: (
        "Review",
        "Check the information below before running the saved model.",
    ),
}

GROUP_TITLES = {
    "Background": "Background",
    "Measurements": "Clinical measurements",
}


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


def show(body: str) -> None:
    st.html(body)


def glyph(kind: str) -> str:
    return f'<span class="glyph glyph-{kind}" aria-hidden="true"></span>'


def brand_html() -> str:
    return """
    <div class="brand">
      <span class="mark" aria-hidden="true"><i></i><i></i><i></i></span>
      <p class="brand-name">Diabetes risk prediction</p>
    </div>
    """


def render_step_nav(current_step: int, labels: tuple[str, ...] = STEP_NAV_LABELS) -> None:
    parts = []
    for index, name in enumerate(labels, start=1):
        if index == current_step:
            state = "active"
        elif index < current_step:
            state = "done"
        else:
            state = ""
        parts.append(
            f'<div class="step-nav-item {state}">'
            f'<span class="step-num">{index}</span>'
            f'<span class="step-name">{escape(name)}</span>'
            f"</div>"
        )
    show(f'<nav class="step-nav" aria-label="Progress">{"".join(parts)}</nav>')


def pipeline_label(model_name: str | None) -> str:
    if not model_name or model_name == "unknown":
        return "Saved pipeline"
    return model_name.replace("_", " ").title()


def predicted_class_title(prediction: int) -> str:
    if prediction == 1:
        return "Diabetes"
    return "No diabetes"


def predicted_class_detail(prediction: int) -> str:
    if prediction == 1:
        return "The model predicted the positive class based on the values entered."
    return "The model predicted the negative class based on the values entered."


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


def format_review_value(name: str, value) -> str:
    unit = FIELD_RULES[name]["unit"]
    if value is None:
        return f"— {unit}"
    if FIELD_RULES[name]["integer"]:
        display = str(int(value))
    else:
        display = f"{float(value):.2f}".rstrip("0").rstrip(".")
    return f"{display} {unit}"


def render_landing() -> None:
    show(
        f"""
        <section class="hero">
          <div class="hero-head">
            <div>
              {brand_html()}
              <h1 class="page-title page-title-lg">Diabetes Risk Prediction</h1>
              <p class="lede">
                This app uses a saved machine learning model to make a prediction based on the information entered by the user.
              </p>
            </div>
            <div class="node-field" aria-hidden="true">
              <span class="node-orbit"></span>
              <span class="node-rail"></span>
              <span class="node node-a"></span>
              <span class="node node-b"></span>
              <span class="node node-c"></span>
              <span class="node node-d"></span>
            </div>
          </div>
          <div class="flow" aria-label="How a prediction is made">
            <div class="flow-item">
              {glyph("data")}
              <div>
                <p class="flow-label">Patient data</p>
                <p class="flow-note">Enter the required information.</p>
              </div>
            </div>
            <span class="flow-arrow" aria-hidden="true"></span>
            <div class="flow-item">
              {glyph("prep")}
              <div>
                <p class="flow-label">Preparation</p>
                <p class="flow-note">The data is prepared in the same way as the training data.</p>
              </div>
            </div>
            <span class="flow-arrow" aria-hidden="true"></span>
            <div class="flow-item">
              {glyph("model")}
              <div>
                <p class="flow-label">ML model</p>
                <p class="flow-note">The saved model processes the values.</p>
              </div>
            </div>
            <span class="flow-arrow" aria-hidden="true"></span>
            <div class="flow-item">
              {glyph("pred")}
              <div>
                <p class="flow-label">Prediction</p>
                <p class="flow-note">The app shows the predicted class and probability.</p>
              </div>
            </div>
          </div>
        </section>
        <section class="does">
          <p class="kicker">What this app does</p>
          <p class="lede">It takes the entered measurements, prepares them for the model, and returns a prediction using the trained pipeline.</p>
        </section>
        """
    )
    if st.button("Get started", type="primary", key="get_started"):
        st.session_state.screen = "wizard"
        st.session_state.wizard_step = 1
        st.rerun()
    show(f'<p class="disclaimer-band">{escape(DISCLAIMER)}</p>')


def render_field_input(name: str, show_hint: bool = True) -> None:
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

    if show_hint:
        show(f'<p class="field-hint">{escape(FIELD_HINTS[name])}</p>')


def render_field_grid(field_names: list[str]) -> None:
    if len(field_names) == 3:
        left, right = st.columns(2, gap="medium")
        with left:
            render_field_input(field_names[0])
        with right:
            render_field_input(field_names[1])
        render_field_input(field_names[2])
        return

    left, right = st.columns(2, gap="medium")
    for index, name in enumerate(field_names):
        with left if index % 2 == 0 else right:
            render_field_input(name, show_hint=False)
    with right:
        show(
            """
            <div class="inline-note">
              <p>Use 0 if a measurement was not recorded.</p>
            </div>
            """
        )


def render_nav_buttons(step_index: int, can_continue: bool, continue_label: str) -> None:
    col_back, col_next = st.columns([1, 1.35], gap="small")
    with col_back:
        if st.button("Back", type="secondary", width="stretch", key=f"back_{step_index}"):
            if step_index == 1:
                st.session_state.screen = "landing"
            else:
                st.session_state.wizard_step -= 1
            st.rerun()
    with col_next:
        if st.button(
            continue_label,
            type="primary",
            width="stretch",
            key=f"next_{step_index}",
        ):
            if can_continue:
                st.session_state.wizard_step += 1
                st.rerun()


def render_review_card() -> None:
    groups_html = []
    for group in REVIEW_GROUPS:
        title = GROUP_TITLES.get(group["title"], group["title"])
        icon = "data" if group["title"] == "Background" else "prep"
        rows = []
        for name in group["fields"]:
            value = st.session_state.form_values.get(name)
            rows.append(
                "<div class='review-row'>"
                f"<span class='review-label'>{escape(FIELD_LABELS[name])}</span>"
                f"<span class='review-value'>{escape(format_review_value(name, value))}</span>"
                "</div>"
            )
        groups_html.append(
            "<div class='summary-col'>"
            f"<p class='summary-title'>{glyph(icon)}{escape(title)}</p>"
            f"{''.join(rows)}"
            "</div>"
        )
    show(f"<div class='summary'>{''.join(groups_html)}</div>")


def render_wizard() -> None:
    step_index = st.session_state.wizard_step
    step = WIZARD_STEPS[step_index - 1]
    title, description = STEP_COPY[step_index]

    show(brand_html())
    render_step_nav(step_index)
    show(
        f"""
        <h2 class="page-title page-title-md">{escape(title)}</h2>
        <p class="page-lead">{escape(description)}</p>
        """
    )

    if step_index in (1, 2):
        with st.container(border=True, key="entry_panel"):
            render_field_grid(step["fields"])

        errors = [
            validate_field(name, st.session_state.form_values.get(name))
            for name in step["fields"]
        ]
        errors = [error for error in errors if error]
        for error in errors:
            st.error(error)

        render_nav_buttons(step_index, can_continue=not errors, continue_label="Continue")

    if step_index == 3:
        render_review_card()

        review_errors = validate_all_fields(st.session_state.form_values)
        for error in review_errors:
            st.error(error)

        col_back, col_predict = st.columns([1, 1.35], gap="small")
        with col_back:
            if st.button("Back", type="secondary", width="stretch", key="back_review"):
                st.session_state.wizard_step = 2
                st.rerun()
        with col_predict:
            if st.button("Run prediction", type="primary", width="stretch", key="predict"):
                if review_errors:
                    st.session_state.last_error = review_errors[0]
                else:
                    try:
                        model_missing = not Path(DEFAULT_MODEL_PATH).exists()
                        if model_missing:
                            with st.spinner(
                                "Preparing the model. This can take a moment the first time."
                            ):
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

    show(f'<p class="disclaimer-band">{escape(DISCLAIMER)}</p>')


def render_result() -> None:
    result = st.session_state.last_result
    if not result:
        st.session_state.screen = "wizard"
        st.rerun()
        return

    prediction = result["prediction"]
    probability = result.get("positive_class_probability")
    tone = "tone-positive" if prediction == 1 else "tone-negative"
    if prediction == 1:
        ring_color, track_color, hole_color = "#C4A484", "#F0E4D8", "#FBF6F2"
    else:
        ring_color, track_color, hole_color = "#6F8F86", "#E3EBE4", "#F8FBF9"

    if probability is None:
        ring_html = "<p class='meter-label'>Probability not available</p>"
        probability_text = "Not available"
    else:
        pct = max(0.0, min(100.0, probability * 100.0))
        ring_html = (
            f"<div class='probability-ring' style=\""
            f"background: radial-gradient(circle at center, {hole_color} 58%, transparent 59%), "
            f"conic-gradient({ring_color} {pct:.4f}%, {track_color} {pct:.4f}% 100%);\">"
            f"{pct:.0f}%</div>"
            "<p class='meter-label'>Estimated probability</p>"
            "<p class='meter-note'>This is the probability produced by the model, not a clinical risk score.</p>"
        )
        probability_text = f"{pct:.0f}%"

    show(brand_html())
    render_step_nav(3, RESULT_NAV_LABELS)
    show(
        f"""
        <section class="result-shell {tone}">
          <div>
            <p class="kicker">Your result</p>
            <p class="result-class">{escape(predicted_class_title(prediction))}</p>
            <p class="result-detail">{escape(predicted_class_detail(prediction))}</p>
          </div>
          <div class="result-meter">
            {ring_html}
          </div>
        </section>
        """
    )
    show(
        f"""
        <section class="tech">
          <div class="tech-head">
            <p class="kicker">Model output</p>
            <p class="tech-status">Saved pipeline used</p>
          </div>
          <div class="tech-grid">
            <div><span>Predicted class</span><strong>{escape(predicted_class_title(prediction))}</strong></div>
            <div><span>Estimated probability</span><strong>{escape(probability_text)}</strong></div>
            <div><span>Model</span><strong>{escape(pipeline_label(result.get("model_name")))}</strong></div>
          </div>
        </section>
        """
    )
    if probability is None:
        st.info("This model does not provide class probabilities. Only the predicted class is shown.")

    show(f'<p class="disclaimer-band">{escape(DISCLAIMER)}</p>')
    if st.button("Start again", type="primary", key="start_over"):
        st.session_state.screen = "landing"
        st.session_state.wizard_step = 1
        st.session_state.last_result = None
        st.session_state.last_error = None
        st.rerun()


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
