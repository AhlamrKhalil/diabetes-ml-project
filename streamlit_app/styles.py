"""Streamlit custom CSS for the diabetes demo app."""

APP_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,500;8..60,600&family=Source+Sans+3:wght@400;500;600&display=swap');

:root {
  --bg: #F3F0EA;
  --card: #FBF9F6;
  --sage: #6F8F86;
  --sage-deep: #3F5C54;
  --pale-sage: #E5EEE8;
  --teal: #5F8A8B;
  --navy: #243038;
  --muted: #5C6B70;
  --line: #E0D9CF;
  --warm: #C4A484;
  --warm-deep: #8C6248;
  --shadow: 0 14px 34px rgba(36, 48, 56, 0.06);
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
  background-color: var(--bg);
  color: var(--navy);
  font-family: "Source Sans 3", "Segoe UI", sans-serif;
}

.stApp {
  background-image:
    radial-gradient(circle at 8% 0%, rgba(111, 143, 134, 0.16), transparent 32%),
    radial-gradient(circle at 96% 8%, rgba(95, 138, 139, 0.12), transparent 28%),
    radial-gradient(circle at 80% 100%, rgba(196, 164, 132, 0.1), transparent 26%);
}

header[data-testid="stHeader"] {
  background: transparent;
  height: 0;
}

#MainMenu, footer,
[data-testid="stStatusWidget"],
[data-testid="stToolbar"],
[data-testid="stDecoration"] {
  display: none !important;
  visibility: hidden;
}

.main .block-container,
[data-testid="stMainBlockContainer"] {
  padding-top: 1.7rem;
  padding-bottom: 2.6rem;
  max-width: 54rem;
}

[data-testid="stVerticalBlock"] {
  gap: 0.72rem;
}

h1, h2, h3, p, li, label, span {
  font-family: "Source Sans 3", "Segoe UI", sans-serif;
}

.brand {
  display: flex;
  align-items: center;
  gap: 0.7rem;
  margin: 0 0 0.85rem 0;
}

.brand-name {
  margin: 0;
  color: var(--sage-deep);
  font-size: 0.82rem;
  font-weight: 600;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}

.mark {
  width: 54px;
  height: 14px;
  position: relative;
  flex: 0 0 auto;
}

.mark::before {
  content: "";
  position: absolute;
  left: 4px;
  right: 4px;
  top: 6px;
  height: 1.5px;
  background: #C9D5D0;
}

.mark i {
  position: absolute;
  top: 3px;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--teal);
  box-shadow: 0 0 0 3px rgba(243, 240, 234, 0.9);
}

.mark i:nth-child(1) { left: 0; background: var(--sage); }
.mark i:nth-child(2) { left: 23px; top: 0; background: var(--teal); }
.mark i:nth-child(3) { right: 0; background: var(--warm); }

.page-title {
  font-family: "Source Serif 4", Georgia, serif !important;
  color: var(--navy);
  font-weight: 600;
  letter-spacing: -0.02em;
  line-height: 1.15;
  margin: 0 0 0.45rem 0;
}

.page-title-lg {
  font-size: 2.45rem;
}

.page-title-md {
  font-size: 1.7rem;
  margin-bottom: 0.3rem;
}

.lede,
.page-lead {
  color: var(--muted);
  font-size: 1.05rem;
  line-height: 1.55;
  margin: 0 0 0.2rem 0;
  max-width: 40rem;
}

.kicker {
  margin: 0 0 0.28rem 0;
  color: var(--teal);
  font-size: 0.75rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.flow,
.about,
.summary,
.result-shell,
.tech,
.disclaimer-band {
  background: linear-gradient(180deg, rgba(255, 252, 248, 0.96), rgba(251, 249, 246, 0.94));
  border: 1px solid var(--line);
  border-radius: 18px;
  box-shadow: var(--shadow);
}

.flow {
  display: grid;
  grid-template-columns: 1fr auto 1fr auto 1fr auto 1fr;
  align-items: center;
  gap: 0.35rem;
  margin: 1rem 0 0.9rem 0;
  padding: 0.95rem 1rem;
}

.flow-item {
  display: flex;
  align-items: center;
  gap: 0.65rem;
  min-width: 0;
  padding: 0.35rem 0.2rem;
  border-radius: 12px;
  transition: transform 0.18s ease, background 0.18s ease;
}

.flow-item:hover {
  transform: translateY(-2px);
  background: rgba(229, 238, 232, 0.65);
}

.flow-label,
.flow-note,
.about-list span,
.summary-title,
.tech-status,
.meter-label,
.meter-note,
.result-detail {
  margin: 0;
}

.flow-label {
  color: var(--navy);
  font-weight: 600;
  font-size: 0.92rem;
  line-height: 1.25;
}

.flow-note {
  color: var(--muted);
  font-size: 0.78rem;
  line-height: 1.3;
  margin-top: 0.12rem;
}

.flow-arrow {
  width: 18px;
  height: 1.5px;
  background: #C5D0C8;
  position: relative;
}

.flow-arrow::after {
  content: "";
  position: absolute;
  right: 0;
  top: -3px;
  border-top: 4px solid transparent;
  border-bottom: 4px solid transparent;
  border-left: 6px solid #8EAAA4;
}

.glyph {
  width: 34px;
  height: 34px;
  border-radius: 11px;
  flex: 0 0 auto;
  background-color: #E7F1EE;
  box-shadow: inset 0 0 0 1px rgba(95, 138, 139, 0.16);
}

.glyph-data {
  background:
    linear-gradient(#3E6F6E, #3E6F6E) center 9px / 14px 2px no-repeat,
    linear-gradient(#3E6F6E, #3E6F6E) center 16px / 14px 2px no-repeat,
    linear-gradient(#3E6F6E, #3E6F6E) center 23px / 9px 2px no-repeat,
    #E7F1EE;
}

.glyph-prep {
  background:
    linear-gradient(#3E6F6E, #3E6F6E) 9px 10px / 8px 2px no-repeat,
    linear-gradient(#3E6F6E, #3E6F6E) 16px 21px / 9px 2px no-repeat,
    radial-gradient(circle at 19px 11px, #3E6F6E 2.2px, transparent 2.4px),
    radial-gradient(circle at 13px 22px, #3E6F6E 2.2px, transparent 2.4px),
    #E7F1EE;
}

.glyph-model {
  background:
    linear-gradient(#3E6F6E, #3E6F6E) 10px 16px / 14px 1.5px no-repeat,
    radial-gradient(circle at 10px 16px, #3E6F6E 3px, transparent 3.3px),
    radial-gradient(circle at 24px 16px, #5F8A8B 3px, transparent 3.3px),
    #E7F1EE;
}

.glyph-pred {
  background:
    radial-gradient(circle at center, transparent 6px, #3E6F6E 7px, #3E6F6E 8.5px, transparent 9px),
    #E7F1EE;
}

.hero {
  position: relative;
  overflow: hidden;
  margin: 0 0 0.9rem 0;
  padding: 1.2rem 1.3rem 1.05rem;
  background:
    radial-gradient(circle at 92% 18%, rgba(95, 138, 139, 0.14), transparent 28%),
    linear-gradient(165deg, #F8FBF9 0%, #FBF9F6 58%, #F6F3EE 100%);
  border: 1px solid var(--line);
  border-left: 5px solid var(--sage);
  border-radius: 18px;
  box-shadow: var(--shadow);
}

.hero-head {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 168px;
  gap: 0.8rem 1.2rem;
  align-items: center;
}

.hero .brand {
  margin-bottom: 0.75rem;
}

.hero .page-title-lg {
  max-width: 16ch;
}

.hero .lede {
  max-width: 38rem;
  margin-bottom: 0;
}

.node-field {
  position: relative;
  width: 150px;
  height: 150px;
  justify-self: end;
}

.node-orbit {
  position: absolute;
  inset: 6px;
  border-radius: 50%;
  border: 1px solid rgba(111, 143, 134, 0.28);
  background: radial-gradient(circle at 50% 46%, rgba(111, 143, 134, 0.1), transparent 68%);
}

.node-rail {
  position: absolute;
  left: 24px;
  right: 22px;
  top: 73px;
  height: 1.5px;
  background: linear-gradient(90deg, var(--sage), var(--teal) 58%, var(--warm));
}

.node {
  position: absolute;
  width: 14px;
  height: 14px;
  border-radius: 50%;
  background: #FFFcf8;
  border: 2px solid var(--sage);
  box-shadow: 0 0 0 5px rgba(111, 143, 134, 0.12);
}

.node-a { left: 16px; top: 66px; }
.node-b {
  left: 54px;
  top: 30px;
  width: 11px;
  height: 11px;
  border-color: var(--teal);
  box-shadow: 0 0 0 4px rgba(95, 138, 139, 0.12);
}
.node-c { left: 86px; top: 66px; border-color: var(--teal); }
.node-d {
  right: 14px;
  top: 64px;
  width: 16px;
  height: 16px;
  border-color: var(--warm);
  box-shadow: 0 0 0 6px rgba(196, 164, 132, 0.14);
}

.hero .flow {
  position: relative;
  align-items: start;
  margin: 1.05rem 0 0;
  padding: 0.9rem 0.7rem 0.8rem;
  background: rgba(255, 252, 248, 0.72);
  box-shadow: none;
  border-color: #E3EBE6;
}

.hero .flow::before {
  content: "";
  position: absolute;
  top: 36px;
  left: 12%;
  right: 12%;
  height: 1.5px;
  background: linear-gradient(90deg, var(--sage), #D7E0DA 72%, #E4DDD4);
}

.hero .flow-item {
  position: relative;
  z-index: 1;
  flex-direction: column;
  align-items: center;
  text-align: center;
  gap: 0.45rem;
}

.hero .flow-arrow {
  margin-top: 28px;
}

.hero .glyph {
  background-color: #F7FBFA;
  box-shadow: 0 0 0 7px #F7FBFA, inset 0 0 0 1px rgba(95, 138, 139, 0.16);
}

.does {
  margin: 0 0 0.85rem 0;
}

.does-track {
  display: grid;
  grid-template-columns: 1fr 22px 1fr 22px 1fr;
  align-items: stretch;
  gap: 0.35rem;
  margin-top: 0.65rem;
}

.does-step {
  background: linear-gradient(180deg, #FFFcf8 0%, #F7F4EF 100%);
  border: 1px solid var(--line);
  border-radius: 16px;
  box-shadow: var(--shadow);
  padding: 0.9rem 0.95rem 1rem;
}

.does-index {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  margin-bottom: 0.7rem;
  border-radius: 999px;
  background: var(--sage);
  color: #FFFFFF;
  font-size: 0.82rem;
  font-weight: 700;
  box-shadow: 0 0 0 4px rgba(111, 143, 134, 0.16);
}

.does-step .glyph {
  margin-top: 0.1rem;
}

.does-step p {
  margin: 0.7rem 0 0;
  color: var(--navy);
  font-size: 0.95rem;
  line-height: 1.45;
}

.does-join {
  align-self: center;
  height: 1.5px;
  background: linear-gradient(90deg, var(--sage), #D5E0D8);
  position: relative;
}

.does-join::after {
  content: "";
  position: absolute;
  right: 0;
  top: -3px;
  border-top: 4px solid transparent;
  border-bottom: 4px solid transparent;
  border-left: 5px solid #8EAAA4;
}

.about {
  padding: 1rem 1.15rem 1.05rem;
  margin: 0.15rem 0 0.35rem 0;
}

.about-list {
  list-style: none;
  margin: 0.35rem 0 0 0;
  padding: 0;
  display: grid;
  gap: 0.7rem;
}

.about-list li {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  color: var(--navy);
  font-size: 0.98rem;
  line-height: 1.4;
}

.step-nav {
  position: relative;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  margin: 0.15rem 0 1.05rem 0;
}

.step-nav::before {
  content: "";
  position: absolute;
  top: 15px;
  left: 16%;
  right: 16%;
  height: 2px;
  background: linear-gradient(90deg, var(--sage), #D7E0DA 70%, #E4DDD4);
  z-index: 0;
}

.step-nav-item {
  text-align: center;
  color: var(--muted);
  font-size: 0.8rem;
  position: relative;
  z-index: 1;
}

.step-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  border-radius: 999px;
  border: 1.5px solid #D5DDD6;
  background: #FFFcf8;
  color: #6D7C78;
  font-weight: 700;
  box-shadow: 0 4px 10px rgba(36, 48, 56, 0.04);
}

.step-name {
  display: block;
  margin-top: 0.38rem;
  line-height: 1.2;
}

.step-nav-item.active {
  color: var(--navy);
  font-weight: 600;
}

.step-nav-item.active .step-num {
  background: var(--sage);
  border-color: var(--sage);
  color: #FFFFFF;
  box-shadow: 0 0 0 4px rgba(111, 143, 134, 0.18);
}

.step-nav-item.done .step-num {
  background: var(--pale-sage);
  border-color: var(--sage);
  color: var(--sage-deep);
}

.st-key-entry_panel,
.st-key-review_panel {
  background: linear-gradient(180deg, #FFFcf8 0%, #F7F4EF 100%) !important;
  border: 1px solid var(--line) !important;
  border-radius: 18px !important;
  box-shadow: var(--shadow) !important;
  padding: 0.85rem 1rem 0.35rem 1rem !important;
}

.st-key-entry_panel {
  border-top: 3px solid var(--sage) !important;
}

label[data-testid="stWidgetLabel"],
label[data-testid="stWidgetLabel"] p,
label[data-testid="stWidgetLabel"] span {
  color: var(--navy) !important;
  font-weight: 600 !important;
  font-size: 0.92rem !important;
}

.field-hint {
  color: var(--muted);
  font-size: 0.78rem;
  line-height: 1.35;
  margin: 0.05rem 0 0.15rem 0;
}

.inline-note {
  margin-top: 1.85rem;
  background: rgba(243, 247, 244, 0.9);
  border: 1px solid #D5E0D8;
  border-radius: 14px;
  padding: 0.85rem 0.9rem;
}

.inline-note p {
  margin: 0;
  color: var(--sage-deep);
  font-size: 0.88rem;
  line-height: 1.4;
}

.summary {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0.8rem 1.4rem;
  padding: 1rem 1.15rem 0.7rem;
  margin-top: 0.2rem;
}

.summary-title {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: var(--sage-deep);
  font-family: "Source Serif 4", Georgia, serif;
  font-size: 1.05rem;
  font-weight: 600;
  margin-bottom: 0.25rem;
}

.glyph-sm {
  width: 26px;
  height: 26px;
  border-radius: 8px;
  background-size: 26px 26px;
}

.review-row {
  display: flex;
  justify-content: space-between;
  gap: 0.8rem;
  padding: 0.48rem 0;
  border-top: 1px solid #E7EFEA;
  font-size: 0.92rem;
}

.review-label {
  color: var(--muted);
}

.review-value {
  color: var(--navy);
  font-weight: 600;
  font-variant-numeric: tabular-nums;
  text-align: right;
}

.result-shell {
  display: grid;
  grid-template-columns: 1.25fr 220px;
  gap: 1.25rem;
  padding: 1.35rem 1.4rem;
  align-items: center;
  border-left: 5px solid var(--sage);
}

.result-shell.tone-positive {
  background: linear-gradient(180deg, #FFF9F4 0%, #FBF6F1 100%);
  border-left-color: var(--warm);
}

.result-shell.tone-negative {
  background: linear-gradient(180deg, #F8FBF9 0%, #F4F8F6 100%);
}

.result-class {
  font-family: "Source Serif 4", Georgia, serif;
  font-size: 2.35rem;
  line-height: 1.1;
  font-weight: 600;
  color: var(--navy);
  margin: 0.1rem 0 0.55rem 0;
}

.tone-positive .result-class {
  color: var(--warm-deep);
}

.result-detail,
.meter-note {
  color: var(--muted);
  font-size: 0.95rem;
  line-height: 1.5;
}

.result-meter {
  text-align: center;
  width: 220px;
  justify-self: end;
}

.probability-ring {
  width: 132px;
  height: 132px;
  border-radius: 50%;
  margin: 0.15rem auto 0.65rem auto;
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: "Source Serif 4", Georgia, serif;
  font-size: 1.55rem;
  font-weight: 600;
  color: var(--navy);
  box-shadow: inset 0 0 0 1px rgba(36, 48, 56, 0.04);
}

.meter-label {
  color: var(--sage-deep);
  font-weight: 600;
  font-size: 0.92rem;
}

.tone-positive .meter-label {
  color: var(--warm-deep);
}

.meter-note {
  margin-top: 0.28rem;
  font-size: 0.8rem;
}

.tech {
  padding: 0.95rem 1.15rem 1.05rem;
}

.tech-head {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 1rem;
  margin-bottom: 0.65rem;
}

.tech-status {
  color: var(--sage-deep);
  font-size: 0.8rem;
  font-weight: 600;
}

.tech-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 0.7rem;
}

.tech-grid div {
  background: rgba(255, 255, 255, 0.55);
  border: 1px solid #E7E1D8;
  border-radius: 12px;
  padding: 0.65rem 0.75rem;
}

.tech-grid span {
  display: block;
  color: var(--muted);
  font-size: 0.75rem;
  margin-bottom: 0.22rem;
}

.tech-grid strong {
  color: var(--navy);
  font-size: 0.98rem;
  font-weight: 600;
}

.disclaimer-band {
  box-shadow: none;
  background: rgba(255, 252, 248, 0.55);
  color: var(--sage-deep);
  font-size: 0.8rem;
  line-height: 1.45;
  padding: 0.7rem 0.9rem;
  margin-top: 0.15rem;
}

.stButton > button {
  border-radius: 999px !important;
  padding: 0.5rem 1.15rem !important;
  font-weight: 600 !important;
  min-height: 2.6rem !important;
  transition: background-color 0.16s ease, border-color 0.16s ease, transform 0.16s ease;
}

.stButton > button:hover {
  transform: translateY(-1px);
}

.stButton > button[kind="primary"],
[data-testid="stBaseButton-primary"] {
  background-color: var(--sage) !important;
  color: #FFFFFF !important;
  border: 1.5px solid var(--sage) !important;
}

.stButton > button[kind="primary"]:hover,
[data-testid="stBaseButton-primary"]:hover {
  background-color: var(--sage-deep) !important;
  border-color: var(--sage-deep) !important;
  color: #FFFFFF !important;
}

.stButton > button[kind="secondary"],
[data-testid="stBaseButton-secondary"] {
  background-color: transparent !important;
  color: var(--sage-deep) !important;
  border: 1.5px solid #C9D5CE !important;
}

.stButton > button[kind="secondary"]:hover,
[data-testid="stBaseButton-secondary"]:hover {
  background-color: var(--pale-sage) !important;
  border-color: var(--sage) !important;
  color: var(--navy) !important;
}

div[data-testid="stNumberInput"] {
  margin-bottom: 0;
}

div[data-testid="stNumberInput"] > div {
  background-color: #F3F7F4 !important;
  border: 1px solid #D5E0D8 !important;
  border-radius: 12px !important;
}

div[data-testid="stNumberInput"] input {
  background-color: #F3F7F4 !important;
  color: var(--navy) !important;
  font-size: 0.98rem !important;
  min-height: 2.45rem !important;
}

div[data-testid="stNumberInput"] button {
  background-color: #FFFcf8 !important;
  color: var(--sage-deep) !important;
  border-left: 1px solid #D5E0D8 !important;
}

@media (max-width: 740px) {
  .page-title-lg { font-size: 1.9rem; }
  .page-title-md { font-size: 1.45rem; }
  .flow,
  .summary,
  .result-shell,
  .tech-grid,
  .hero-head,
  .does-track {
    grid-template-columns: 1fr;
  }
  .flow-arrow,
  .does-join,
  .hero .flow::before { display: none; }
  .node-field {
    width: 132px;
    height: 132px;
    justify-self: start;
  }
  .result-class { font-size: 1.85rem; }
  .result-meter { text-align: left; }
  .probability-ring { margin-left: 0; }
  div[data-testid="stHorizontalBlock"] {
    flex-direction: column;
  }
  div[data-testid="stColumn"] {
    width: 100% !important;
    flex: 1 1 100% !important;
  }
  .step-name { font-size: 0.72rem; }
}
</style>
"""
