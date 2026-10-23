"""Streamlit custom CSS for the diabetes demo app."""

APP_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,500;8..60,600&family=Source+Sans+3:wght@400;500;600&display=swap');

:root {
  --bg: #FAFAF8;
  --sage: #829B87;
  --pale-sage: #E4E9E2;
  --dark-green: #405749;
  --text: #2A332E;
  --hint: #405749;
}

/* Avoid [class*="css"] — it hides Streamlit labels. */

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
  background-color: var(--bg);
  color: var(--text);
}

header[data-testid="stHeader"] {
  background: transparent;
}

#MainMenu, footer, [data-testid="stStatusWidget"] {
  visibility: hidden;
}

.main .block-container {
  padding-top: 1.5rem;
  padding-bottom: 2.5rem;
  max-width: 52rem;
}

h1, h2, h3,
[data-testid="stHeading"] h1,
[data-testid="stHeading"] h2,
[data-testid="stHeading"] h3 {
  font-family: "Source Serif 4", Georgia, serif !important;
  color: var(--dark-green) !important;
  font-weight: 600 !important;
  letter-spacing: -0.01em;
}

[data-testid="stHeading"] h1 {
  font-size: 2rem !important;
  margin-bottom: 0.35rem !important;
}

[data-testid="stHeading"] h2,
[data-testid="stHeading"] h3 {
  font-size: 1.25rem !important;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
  color: var(--text);
  line-height: 1.55;
  font-size: 1.02rem;
}

label[data-testid="stWidgetLabel"],
label[data-testid="stWidgetLabel"] p,
label[data-testid="stWidgetLabel"] span {
  color: var(--dark-green) !important;
  font-weight: 600 !important;
  font-size: 0.95rem !important;
}

.disclaimer {
  color: var(--dark-green);
  font-size: 0.82rem;
  line-height: 1.45;
  opacity: 0.88;
  margin: 0.75rem 0 1.1rem 0;
}

.hero-frame {
  width: 100%;
  max-width: 16rem;
  height: 20rem;
  margin: 0 auto;
  border-radius: 16px;
  border: 1px solid #D5DDD3;
  background:
    radial-gradient(circle at 18% 80%, #D7E0D4 0%, transparent 42%),
    radial-gradient(circle at 86% 18%, #C9D6C8 0%, transparent 38%),
    linear-gradient(180deg, #EEF2EC 0%, #E4E9E2 100%);
}

div[data-testid="stHorizontalBlock"] {
  align-items: center;
}

div[data-testid="stHorizontalBlock"] [data-testid="stImage"] {
  display: flex;
  justify-content: center;
}

div[data-testid="stHorizontalBlock"] [data-testid="stImage"] img {
  display: block;
  width: auto !important;
  max-width: 100% !important;
  max-height: min(22rem, 62vh) !important;
  height: auto !important;
  object-fit: contain;
  border-radius: 16px;
}

.hero-credit {
  font-size: 0.75rem;
  color: var(--dark-green);
  opacity: 0.75;
  margin: 0.35rem 0 0.9rem 0;
}

.cta-wrap {
  display: flex;
  justify-content: flex-start;
  margin-top: 0.35rem;
}

.cta-wrap .stButton {
  width: auto;
}

.cta-wrap .stButton > button {
  min-width: 10.5rem;
  padding: 0.5rem 1.6rem !important;
}

.step-nav {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 0.4rem;
  margin: 0 0 1.15rem 0;
}

.step-nav-item {
  flex: 1;
  text-align: center;
  color: #5D6E64;
  font-size: 0.8rem;
}

.step-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 2.05rem;
  height: 2.05rem;
  border-radius: 999px;
  border: 2px solid #C9D4C7;
  background: #FFFFFF;
  color: #5D6E64;
  font-weight: 700;
  margin-bottom: 0.3rem;
}

.step-nav-item.active {
  color: var(--dark-green);
  font-weight: 600;
}

.step-nav-item.active .step-num {
  background: var(--sage);
  border-color: var(--sage);
  color: #FFFFFF;
}

.step-nav-item.done .step-num {
  background: var(--pale-sage);
  border-color: var(--sage);
  color: var(--dark-green);
}

.step-name {
  display: block;
  line-height: 1.25;
}

.field-hint {
  color: var(--dark-green);
  font-size: 0.84rem;
  line-height: 1.4;
  opacity: 0.9;
  margin: 0.1rem 0 0.85rem 0;
}

.review-row {
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  padding: 0.55rem 0;
  border-bottom: 1px solid var(--pale-sage);
  font-size: 0.95rem;
  color: var(--text);
}

.review-label {
  color: var(--dark-green);
  font-weight: 500;
}

.probability-ring {
  width: 140px;
  height: 140px;
  border-radius: 50%;
  margin: 0.4rem auto 0.9rem auto;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: "Source Serif 4", Georgia, serif;
  font-size: 1.35rem;
  font-weight: 600;
  color: var(--dark-green);
}

.result-class {
  font-size: 1.08rem;
  color: var(--dark-green);
  font-weight: 600;
  text-align: center;
  margin: 0.35rem 0 0.65rem 0;
}

.stButton > button {
  background-color: var(--sage) !important;
  color: #FFFFFF !important;
  border: none !important;
  border-radius: 999px !important;
  padding: 0.48rem 1.1rem !important;
  font-weight: 600 !important;
  min-height: 2.55rem !important;
}

.stButton > button:hover {
  background-color: var(--dark-green) !important;
  color: #FFFFFF !important;
}

div[data-testid="stNumberInput"] {
  margin-bottom: 0;
}

div[data-testid="stNumberInput"] > div {
  background-color: var(--pale-sage) !important;
  border: 1px solid #C5D0C3 !important;
  border-radius: 12px !important;
}

div[data-testid="stNumberInput"] input {
  background-color: var(--pale-sage) !important;
  color: var(--dark-green) !important;
  font-size: 0.98rem !important;
  padding: 0.4rem 0.65rem !important;
  min-height: 2.4rem !important;
  height: 2.4rem !important;
}

div[data-testid="stNumberInput"] button {
  background-color: #F4F7F3 !important;
  color: var(--dark-green) !important;
  border-left: 1px solid #C5D0C3 !important;
  min-height: 2.4rem !important;
  max-height: 2.4rem !important;
  width: 2.15rem !important;
}

div[data-testid="stNumberInput"] button:hover {
  background-color: var(--pale-sage) !important;
}

@media (max-width: 640px) {
  .main .block-container {
    padding-left: 1rem;
    padding-right: 1rem;
    padding-top: 1rem;
  }
  [data-testid="stHeading"] h1 {
    font-size: 1.65rem !important;
  }
  .hero-frame {
    height: 14rem;
    max-width: 12rem;
    margin-top: 1.1rem;
  }
  div[data-testid="stHorizontalBlock"] [data-testid="stImage"] img {
    max-height: 16rem !important;
    margin-top: 0.75rem;
  }
  .step-name {
    font-size: 0.72rem;
  }
  .cta-wrap {
    justify-content: stretch;
  }
  .cta-wrap .stButton, .cta-wrap .stButton > button {
    width: 100%;
  }
}
</style>
"""
