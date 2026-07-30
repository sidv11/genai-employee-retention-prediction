import streamlit as st
import pandas as pd
import joblib
import textwrap
from ollama import chat


def generate_ai_recommendation(
    probability,
    experience,
    training_hours,
    company_size,
    city_development_index
):
    prompt = f"""
You are an HR retention consultant.

Employee Information:

Job Change Probability: {probability:.2%}

Risk Category:
{"LOW" if probability < 0.30 else "MEDIUM" if probability < 0.60 else "HIGH"}

Experience: {experience} years
Training Hours: {training_hours}
Company Size: {company_size}
City Development Index: {city_development_index}

IMPORTANT:
If risk category is LOW, explain why employee is likely to stay.
If risk category is MEDIUM, explain moderate retention risk.
If risk category is HIGH, explain why employee may leave.

Provide:
1. Risk Analysis
2. Key Factors
3. HR Recommendations

Keep response under 150 words.
"""
    response = chat(
        model="llama3.2",
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]


# ─────────────────────────────────────────
# Page Config
# ─────────────────────────────────────────
st.set_page_config(
    page_title="RetainIQ · Workforce Intelligence",
    page_icon="⬡",
    layout="wide"
)

# ─────────────────────────────────────────
# ENTERPRISE CSS
# ─────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

/* ══ TOKENS ══ */
:root {
  --bg-base:      #04080F;
  --bg-surface:   #080E1A;
  --bg-elevated:  #0C1422;
  --bg-panel:     #101828;
  --border-subtle:#162032;
  --border-dim:   #1D2E44;
  --border-med:   #243549;
  --accent-blue:  #2E6BE6;
  --accent-glow:  #3D7EFF;
  --accent-cyan:  #06B6D4;
  --risk-low:     #10B981;
  --risk-med:     #F59E0B;
  --risk-high:    #EF4444;
  --text-primary: #E8EDF5;
  --text-secondary:#8A9BB5;
  --text-muted:   #445066;
  --text-accent:  #5C8FE8;
  --mono:         'JetBrains Mono', monospace;
  --sans:         'Inter', sans-serif;
}

/* ══ GLOBAL RESET ══ */
*, *::before, *::after { box-sizing: border-box; margin: 0; }
html, body, [class*="css"] { font-family: var(--sans); }

.stApp {
  background: var(--bg-base);
  color: var(--text-primary);
  min-height: 100vh;
}

/* ══ BACKGROUND GRID ══ */
.stApp::before {
  content: '';
  position: fixed;
  inset: 0;
  background-image:
    linear-gradient(rgba(46,107,230,0.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(46,107,230,0.03) 1px, transparent 1px);
  background-size: 48px 48px;
  pointer-events: none;
  z-index: 0;
}

/* subtle radial glow top-left */
.stApp::after {
  content: '';
  position: fixed;
  top: -200px;
  left: -200px;
  width: 700px;
  height: 700px;
  background: radial-gradient(circle, rgba(46,107,230,0.06) 0%, transparent 65%);
  pointer-events: none;
  z-index: 0;
}

/* ══ HIDE STREAMLIT CHROME ══ */
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton, div[data-testid="stToolbar"] { display: none !important; }
div[data-testid="stSidebarNav"] { display: none !important; }

/* ══ SCROLLBAR ══ */
::-webkit-scrollbar { width: 3px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--border-med); border-radius: 2px; }

/* ══ SIDEBAR ══ */
section[data-testid="stSidebar"] {
  background: var(--bg-surface) !important;
  border-right: 1px solid var(--border-subtle) !important;
}
section[data-testid="stSidebar"] > div { padding: 0 !important; }
section[data-testid="stSidebar"] hr {
  border-color: var(--border-subtle) !important;
  margin: 0 !important;
}

/* ══ MAIN CONTENT WRAPPER ══ */
.block-container {
  padding: 0 2.5rem 3rem !important;
  max-width: 1400px !important;
  position: relative;
  z-index: 1;
}

/* ══ TOPBAR ══ */
.topbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1.4rem 0 1.2rem;
  border-bottom: 1px solid var(--border-subtle);
  margin-bottom: 2.8rem;
}
.topbar-left { display: flex; align-items: center; gap: 1.2rem; }
.topbar-logo {
  width: 34px; height: 34px;
  background: linear-gradient(135deg, var(--accent-blue), var(--accent-cyan));
  border-radius: 8px;
  display: flex; align-items: center; justify-content: center;
  font-size: 1rem; color: #fff; font-weight: 700;
  box-shadow: 0 0 16px rgba(46,107,230,0.35);
}
.topbar-brand {
  font-family: var(--sans);
  font-size: 1rem;
  font-weight: 700;
  color: var(--text-primary);
  letter-spacing: -0.01em;
}
.topbar-brand span {
  color: var(--text-muted);
  font-weight: 400;
}
.topbar-right {
  display: flex; align-items: center; gap: 0.5rem;
}
.status-dot {
  width: 7px; height: 7px;
  border-radius: 50%;
  background: var(--risk-low);
  box-shadow: 0 0 6px var(--risk-low);
  animation: pulse-dot 2.5s ease-in-out infinite;
}
@keyframes pulse-dot {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.4; }
}
.status-label {
  font-family: var(--mono);
  font-size: 0.68rem;
  color: var(--text-muted);
  letter-spacing: 0.06em;
}

/* ══ PAGE TITLE BLOCK ══ */
.page-title-block {
  margin-bottom: 2.5rem;
}
.page-eyebrow {
  font-family: var(--mono);
  font-size: 0.62rem;
  letter-spacing: 0.2em;
  color: var(--text-accent);
  text-transform: uppercase;
  margin-bottom: 0.55rem;
}
.page-title {
  font-size: 2rem;
  font-weight: 800;
  color: var(--text-primary);
  letter-spacing: -0.03em;
  line-height: 1.15;
  margin-bottom: 0.45rem;
}
.page-title em {
  font-style: normal;
  background: linear-gradient(90deg, var(--accent-glow), var(--accent-cyan));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.page-subtitle {
  font-size: 0.85rem;
  color: var(--text-secondary);
  font-weight: 400;
  line-height: 1.5;
}

/* ══ SECTION HEADER ══ */
.sec-header {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  margin-bottom: 1.4rem;
  padding-bottom: 0.8rem;
  border-bottom: 1px solid var(--border-subtle);
}
.sec-tag {
  font-family: var(--mono);
  font-size: 0.58rem;
  font-weight: 500;
  letter-spacing: 0.2em;
  color: var(--text-accent);
  text-transform: uppercase;
  background: rgba(46,107,230,0.08);
  border: 1px solid rgba(46,107,230,0.18);
  border-radius: 3px;
  padding: 0.18rem 0.5rem;
}
.sec-title {
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--text-secondary);
  letter-spacing: 0.04em;
  text-transform: uppercase;
}

/* ══ INPUT PANELS ══ */
.input-panel {
  background: var(--bg-elevated);
  border: 1px solid var(--border-dim);
  border-radius: 12px;
  padding: 1.6rem;
  margin-bottom: 1rem;
}
.input-panel-title {
  font-family: var(--mono);
  font-size: 0.6rem;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--text-muted);
  margin-bottom: 1.2rem;
  padding-bottom: 0.65rem;
  border-bottom: 1px solid var(--border-subtle);
}

/* ══ FORM LABELS ══ */
div[data-testid="stSelectbox"] label,
div[data-testid="stSlider"] label {
  font-family: var(--sans) !important;
  font-size: 0.7rem !important;
  font-weight: 500 !important;
  letter-spacing: 0.05em !important;
  text-transform: uppercase !important;
  color: var(--text-muted) !important;
}

/* ══ SELECTBOX ══ */
div[data-testid="stSelectbox"] > div > div {
  background: var(--bg-panel) !important;
  border: 1px solid var(--border-dim) !important;
  border-radius: 7px !important;
  color: var(--text-primary) !important;
  font-family: var(--sans) !important;
  font-size: 0.86rem !important;
  transition: border-color 0.2s, box-shadow 0.2s;
}
div[data-testid="stSelectbox"] > div > div:hover {
  border-color: var(--accent-blue) !important;
}
div[data-testid="stSelectbox"] > div > div:focus-within {
  border-color: var(--accent-glow) !important;
  box-shadow: 0 0 0 3px rgba(46,107,230,0.15) !important;
}
[data-baseweb="popover"] {
  background: var(--bg-panel) !important;
  border: 1px solid var(--border-med) !important;
  border-radius: 10px !important;
  backdrop-filter: blur(12px);
}
[data-baseweb="menu"] { background: transparent !important; }
[role="option"]:hover { background: rgba(46,107,230,0.1) !important; color: var(--accent-glow) !important; }

/* ══ SLIDER ══ */
div[data-testid="stSlider"] > div > div > div {
  background: var(--border-dim) !important;
}
div[data-testid="stSlider"] > div > div > div > div {
  background: linear-gradient(90deg, var(--accent-blue), var(--accent-glow)) !important;
}
.stSlider [role="slider"] {
  background: var(--accent-glow) !important;
  border: 2px solid var(--bg-base) !important;
  box-shadow: 0 0 0 3px rgba(61,126,255,0.3), 0 0 12px rgba(61,126,255,0.4) !important;
}
div[data-testid="stSlider"] p {
  font-family: var(--mono) !important;
  font-size: 0.75rem !important;
  color: var(--text-secondary) !important;
}

/* ══ BUTTON ══ */
div[data-testid="stButton"] > button {
  background: linear-gradient(135deg, #1A4FBF 0%, #2E6BE6 50%, #3D7EFF 100%) !important;
  color: #FFFFFF !important;
  border: none !important;
  border-radius: 8px !important;
  padding: 0.9rem 2rem !important;
  font-family: var(--sans) !important;
  font-size: 0.78rem !important;
  font-weight: 700 !important;
  letter-spacing: 0.12em !important;
  text-transform: uppercase !important;
  cursor: pointer !important;
  transition: all 0.2s ease !important;
  box-shadow: 0 4px 24px rgba(46,107,230,0.3), inset 0 1px 0 rgba(255,255,255,0.08) !important;
  position: relative;
}
div[data-testid="stButton"] > button:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 8px 32px rgba(46,107,230,0.45), inset 0 1px 0 rgba(255,255,255,0.1) !important;
}
div[data-testid="stButton"] > button:active { transform: translateY(0) !important; }

/* ══ METRIC CARDS ══ */
div[data-testid="stMetric"] {
  background: var(--bg-elevated) !important;
  border: 1px solid var(--border-dim) !important;
  border-radius: 12px !important;
  padding: 1.5rem 1.8rem !important;
  position: relative;
  overflow: hidden;
}
div[data-testid="stMetric"]::before {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 2px;
  background: linear-gradient(90deg, var(--accent-blue), var(--accent-cyan));
}
div[data-testid="stMetric"] label {
  font-family: var(--mono) !important;
  font-size: 0.6rem !important;
  font-weight: 500 !important;
  letter-spacing: 0.18em !important;
  text-transform: uppercase !important;
  color: var(--text-muted) !important;
}
div[data-testid="stMetric"] [data-testid="stMetricValue"] {
  font-family: var(--sans) !important;
  font-size: 2.3rem !important;
  font-weight: 800 !important;
  color: var(--text-primary) !important;
  letter-spacing: -0.03em !important;
}

/* ══ ALERT OVERRIDES ══ */
div[data-testid="stAlert"] {
  border-radius: 10px !important;
  border: none !important;
  border-left: none !important;
  font-family: var(--sans) !important;
}
.stSuccess > div {
  background: rgba(16,185,129,0.06) !important;
  border: 1px solid rgba(16,185,129,0.2) !important;
  border-left: 3px solid var(--risk-low) !important;
  border-radius: 10px !important;
}
.stSuccess p, .stSuccess div { color: #6EE7B7 !important; font-size: 0.88rem !important; line-height: 1.65 !important; }
.stWarning > div {
  background: rgba(245,158,11,0.06) !important;
  border: 1px solid rgba(245,158,11,0.2) !important;
  border-left: 3px solid var(--risk-med) !important;
  border-radius: 10px !important;
}
.stWarning p, .stWarning div { color: #FCD34D !important; font-size: 0.88rem !important; line-height: 1.65 !important; }
.stError > div {
  background: rgba(239,68,68,0.06) !important;
  border: 1px solid rgba(239,68,68,0.2) !important;
  border-left: 3px solid var(--risk-high) !important;
  border-radius: 10px !important;
}
.stError p, .stError div { color: #FCA5A5 !important; font-size: 0.88rem !important; line-height: 1.65 !important; }
.stInfo > div {
  background: rgba(46,107,230,0.05) !important;
  border: 1px solid rgba(46,107,230,0.18) !important;
  border-left: 3px solid var(--accent-blue) !important;
  border-radius: 10px !important;
}
.stInfo p, .stInfo div { color: #93C5FD !important; font-size: 0.88rem !important; line-height: 1.65 !important; }

/* ══ DIVIDER ══ */
hr {
  border: none !important;
  border-top: 1px solid var(--border-subtle) !important;
  margin: 2.2rem 0 !important;
}

/* ══ SPINNER ══ */
.stSpinner > div { border-top-color: var(--accent-glow) !important; }

/* ══ CAPTION ══ */
.stCaption, div[data-testid="caption"] {
  color: var(--text-muted) !important;
  font-family: var(--mono) !important;
  font-size: 0.65rem !important;
  letter-spacing: 0.06em !important;
}

/* ══ COLUMN ══ */
div[data-testid="column"] { padding: 0 0.6rem !important; }

/* ══ RESULT DASHBOARD ══ */
.result-dashboard {
  background: var(--bg-elevated);
  border: 1px solid var(--border-dim);
  border-radius: 14px;
  overflow: hidden;
  margin-top: 0.5rem;
}
.result-dashboard-header {
  padding: 1.2rem 1.8rem;
  border-bottom: 1px solid var(--border-subtle);
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: var(--bg-panel);
}
.result-dashboard-header-left {
  display: flex; align-items: center; gap: 0.8rem;
}
.result-dashboard-title {
  font-family: var(--mono);
  font-size: 0.65rem;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--text-muted);
}
.result-timestamp {
  font-family: var(--mono);
  font-size: 0.62rem;
  color: var(--text-muted);
  opacity: 0.6;
}

/* risk badge */
.risk-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.3rem 0.9rem;
  border-radius: 20px;
  font-family: var(--mono);
  font-size: 0.65rem;
  font-weight: 600;
  letter-spacing: 0.12em;
  text-transform: uppercase;
}
.risk-badge.low  { background: rgba(16,185,129,0.1); border: 1px solid rgba(16,185,129,0.3); color: #6EE7B7; }
.risk-badge.med  { background: rgba(245,158,11,0.1); border: 1px solid rgba(245,158,11,0.3); color: #FCD34D; }
.risk-badge.high { background: rgba(239,68,68,0.1);  border: 1px solid rgba(239,68,68,0.3);  color: #FCA5A5; }
.risk-badge-dot { width: 6px; height: 6px; border-radius: 50%; }
.risk-badge.low  .risk-badge-dot { background: #10B981; box-shadow: 0 0 5px #10B981; }
.risk-badge.med  .risk-badge-dot { background: #F59E0B; box-shadow: 0 0 5px #F59E0B; }
.risk-badge.high .risk-badge-dot { background: #EF4444; box-shadow: 0 0 5px #EF4444; animation: blink 1.2s ease-in-out infinite; }
@keyframes blink { 0%,100% {opacity:1} 50% {opacity:0.3} }

/* probability arc */
.prob-arc-wrap {
  padding: 2rem 1.8rem;
  display: flex;
  gap: 2.5rem;
  align-items: center;
}
.prob-arc {
  flex-shrink: 0;
  position: relative;
  width: 160px; height: 90px;
}
.prob-arc svg { width: 160px; height: 90px; }
.prob-value {
  position: absolute;
  bottom: 2px; left: 50%;
  transform: translateX(-50%);
  font-family: var(--sans);
  font-size: 1.5rem;
  font-weight: 800;
  color: var(--text-primary);
  letter-spacing: -0.03em;
  white-space: nowrap;
}
.prob-label {
  position: absolute;
  bottom: -14px; left: 50%;
  transform: translateX(-50%);
  font-family: var(--mono);
  font-size: 0.55rem;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--text-muted);
  white-space: nowrap;
}
.prob-detail {
  flex: 1;
}
.prob-detail-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.55rem 0;
  border-bottom: 1px solid var(--border-subtle);
}
.prob-detail-row:last-child { border-bottom: none; }
.prob-detail-key {
  font-family: var(--mono);
  font-size: 0.65rem;
  color: var(--text-muted);
  letter-spacing: 0.08em;
}
.prob-detail-val {
  font-family: var(--sans);
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-primary);
}

/* signal bars */
.signal-section {
  padding: 1.2rem 1.8rem;
  border-top: 1px solid var(--border-subtle);
}
.signal-label {
  font-family: var(--mono);
  font-size: 0.58rem;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--text-muted);
  margin-bottom: 1rem;
}
.signal-row {
  display: flex;
  align-items: center;
  gap: 0.9rem;
  margin-bottom: 0.65rem;
}
.signal-name {
  font-family: var(--sans);
  font-size: 0.75rem;
  color: var(--text-secondary);
  width: 160px;
  flex-shrink: 0;
}
.signal-bar-track {
  flex: 1;
  height: 3px;
  background: var(--border-subtle);
  border-radius: 2px;
  overflow: hidden;
}
.signal-bar-fill {
  height: 100%;
  border-radius: 2px;
  background: linear-gradient(90deg, var(--accent-blue), var(--accent-cyan));
  transition: width 0.8s cubic-bezier(0.4,0,0.2,1);
}
.signal-pct {
  font-family: var(--mono);
  font-size: 0.65rem;
  color: var(--text-muted);
  width: 32px;
  text-align: right;
}

/* AI panel */
.ai-panel {
  background: linear-gradient(135deg, rgba(46,107,230,0.04), rgba(6,182,212,0.04));
  border: 1px solid rgba(46,107,230,0.18);
  border-radius: 12px;
  overflow: hidden;
}
.ai-panel-header {
  padding: 0.9rem 1.4rem;
  border-bottom: 1px solid rgba(46,107,230,0.12);
  display: flex;
  align-items: center;
  gap: 0.6rem;
  background: rgba(46,107,230,0.04);
}
.ai-icon {
  width: 22px; height: 22px;
  background: linear-gradient(135deg, var(--accent-blue), var(--accent-cyan));
  border-radius: 5px;
  display: flex; align-items: center; justify-content: center;
  font-size: 0.65rem; color: #fff;
}
.ai-panel-title {
  font-family: var(--mono);
  font-size: 0.6rem;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: var(--text-accent);
}
.ai-model-tag {
  margin-left: auto;
  font-family: var(--mono);
  font-size: 0.55rem;
  letter-spacing: 0.1em;
  color: var(--text-muted);
  background: rgba(46,107,230,0.08);
  border: 1px solid rgba(46,107,230,0.15);
  border-radius: 3px;
  padding: 0.15rem 0.45rem;
}
.ai-body {
  padding: 1.3rem 1.4rem;
  font-size: 0.88rem;
  color: var(--text-secondary);
  line-height: 1.7;
}

/* sidebar components */
.sb-logo-block {
  padding: 1.6rem 1.4rem 1.2rem;
  border-bottom: 1px solid var(--border-subtle);
}
.sb-brand {
  display: flex; align-items: center; gap: 0.7rem; margin-bottom: 0.3rem;
}
.sb-hex {
  width: 28px; height: 28px;
  background: linear-gradient(135deg, var(--accent-blue), var(--accent-cyan));
  border-radius: 6px;
  display: flex; align-items: center; justify-content: center;
  font-size: 0.75rem; color: #fff; font-weight: 800;
  box-shadow: 0 0 10px rgba(46,107,230,0.3);
}
.sb-name {
  font-family: var(--sans);
  font-size: 0.92rem;
  font-weight: 700;
  color: var(--text-primary);
  letter-spacing: -0.01em;
}
.sb-tagline {
  font-family: var(--mono);
  font-size: 0.58rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--text-muted);
}
.sb-section {
  padding: 1.2rem 1.4rem;
  border-bottom: 1px solid var(--border-subtle);
}
.sb-section-label {
  font-family: var(--mono);
  font-size: 0.56rem;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: var(--text-muted);
  margin-bottom: 0.9rem;
}
.sb-algo-chip {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  background: rgba(46,107,230,0.08);
  border: 1px solid rgba(46,107,230,0.2);
  border-radius: 5px;
  padding: 0.35rem 0.7rem;
  font-family: var(--mono);
  font-size: 0.65rem;
  color: var(--text-accent);
  margin-bottom: 1rem;
}
.sb-metrics-grid {
  display: grid; grid-template-columns: 1fr 1fr; gap: 0.5rem;
}
.sb-metric-card {
  background: var(--bg-elevated);
  border: 1px solid var(--border-dim);
  border-radius: 8px;
  padding: 0.75rem;
}
.sb-metric-card.wide { grid-column: span 2; }
.sb-metric-label {
  font-family: var(--mono);
  font-size: 0.54rem;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--text-muted);
  margin-bottom: 0.3rem;
}
.sb-metric-bar-track {
  height: 2px; background: var(--border-subtle); border-radius: 1px; margin-bottom: 0.4rem; overflow: hidden;
}
.sb-metric-bar-fill {
  height: 100%; border-radius: 1px;
  background: linear-gradient(90deg, var(--accent-blue), var(--accent-cyan));
}
.sb-metric-val {
  font-family: var(--sans);
  font-size: 1.1rem;
  font-weight: 700;
  color: var(--text-primary);
}
.sb-objective {
  font-size: 0.78rem;
  color: var(--text-muted);
  line-height: 1.65;
}
.sb-footer {
  padding: 1rem 1.4rem;
  margin-top: auto;
}
.sb-footer-text {
  font-family: var(--mono);
  font-size: 0.55rem;
  letter-spacing: 0.08em;
  color: var(--text-muted);
  opacity: 0.5;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
# Load Model & Encoders
# ─────────────────────────────────────────
model = joblib.load("models/employee_retention_model.pkl")
encoders = joblib.load("models/label_encoders.pkl")

# ─────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sb-logo-block">
        <div class="sb-brand">
            <div class="sb-hex">⬡</div>
            <div class="sb-name">RetainIQ</div>
        </div>
        <div class="sb-tagline">Workforce Intelligence Platform</div>
    </div>

    <div class="sb-section">
        <div class="sb-section-label">Model Registry</div>
        <div class="sb-algo-chip">⬡ LightGBM + SMOTE</div>
        <div class="sb-metrics-grid">
            <div class="sb-metric-card">
                <div class="sb-metric-label">Accuracy</div>
                <div class="sb-metric-bar-track"><div class="sb-metric-bar-fill" style="width:78.4%"></div></div>
                <div class="sb-metric-val">78.4%</div>
            </div>
            <div class="sb-metric-card">
                <div class="sb-metric-label">ROC-AUC</div>
                <div class="sb-metric-bar-track"><div class="sb-metric-bar-fill" style="width:79.6%"></div></div>
                <div class="sb-metric-val">79.6%</div>
            </div>
            <div class="sb-metric-card wide">
                <div class="sb-metric-label">Recall</div>
                <div class="sb-metric-bar-track"><div class="sb-metric-bar-fill" style="width:67.9%"></div></div>
                <div class="sb-metric-val">67.9%</div>
            </div>
        </div>
    </div>

    <div class="sb-section">
        <div class="sb-section-label">Objective</div>
        <div class="sb-objective">
            Predict retention risk and surface AI-generated retention strategies for proactive workforce management.
        </div>
    </div>

    <div class="sb-footer">
        <div class="sb-footer-text">RETAINIQ v1.0 · CAPSTONE BUILD</div>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────
# TOPBAR
# ─────────────────────────────────────────
st.markdown("""
<div class="topbar">
    <div class="topbar-left">
        <div class="topbar-logo">⬡</div>
        <div class="topbar-brand">RetainIQ <span>/ Retention Engine</span></div>
    </div>
    <div class="topbar-right">
        <div class="status-dot"></div>
        <div class="status-label">MODEL ONLINE</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
# PAGE TITLE
# ─────────────────────────────────────────
st.markdown("""
<div class="page-title-block">
    <div class="page-eyebrow">// workforce analytics · retention intelligence</div>
    <div class="page-title">Employee <em>Retention</em> Predictor</div>
    <div class="page-subtitle">Input employee parameters to generate a machine-learning risk score and AI-powered retention brief.</div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────
# INPUT SECTION
# ─────────────────────────────────────────
st.markdown("""
<div class="sec-header">
    <div class="sec-tag">01</div>
    <div class="sec-title">Employee Profile</div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="input-panel"><div class="input-panel-title">Demographic & Background</div>', unsafe_allow_html=True)
    city = st.selectbox("City", encoders["city"].classes_)
    gender = st.selectbox("Gender", encoders["gender"].classes_)
    relevent_experience = st.selectbox("Relevant Experience", encoders["relevent_experience"].classes_)
    enrolled_university = st.selectbox("Enrolled University", encoders["enrolled_university"].classes_)
    education_level = st.selectbox("Education Level", encoders["education_level"].classes_)
    major_discipline = st.selectbox("Major Discipline", encoders["major_discipline"].classes_)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="input-panel"><div class="input-panel-title">Employment Metrics</div>', unsafe_allow_html=True)
    experience = st.slider("Years of Experience", min_value=0, max_value=21, value=5)
    company_size = st.selectbox("Company Size", encoders["company_size"].classes_)
    company_type = st.selectbox("Company Type", encoders["company_type"].classes_)
    last_new_job = st.slider("Years Since Last Job Change", min_value=0, max_value=5, value=1)
    city_development_index = st.slider("City Development Index", min_value=0.40, max_value=1.00, value=0.75)
    training_hours = st.slider("Training Hours", min_value=1, max_value=350, value=50)
    st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────
# RUN BUTTON
# ─────────────────────────────────────────
st.markdown("<div style='margin-top:1.4rem;'></div>", unsafe_allow_html=True)
run = st.button("⬡  Run Retention Analysis", use_container_width=True)

# ─────────────────────────────────────────
# PREDICTION
# ─────────────────────────────────────────
if run:
    input_data = pd.DataFrame([{
        "city": encoders["city"].transform([city])[0],
        "city_development_index": city_development_index,
        "gender": encoders["gender"].transform([gender])[0],
        "relevent_experience": encoders["relevent_experience"].transform([relevent_experience])[0],
        "enrolled_university": encoders["enrolled_university"].transform([enrolled_university])[0],
        "education_level": encoders["education_level"].transform([education_level])[0],
        "major_discipline": encoders["major_discipline"].transform([major_discipline])[0],
        "experience": experience,
        "company_size": encoders["company_size"].transform([company_size])[0],
        "company_type": encoders["company_type"].transform([company_type])[0],
        "last_new_job": last_new_job,
        "training_hours": training_hours
    }])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    # derive risk tier
    if probability < 0.30:
        risk_tier = "low"
        risk_label = "LOW RISK"
        risk_color = "#10B981"
        arc_color = "#10B981"
        verdict = "Likely to Stay"
    elif probability < 0.60:
        risk_tier = "med"
        risk_label = "MEDIUM RISK"
        risk_color = "#F59E0B"
        arc_color = "#F59E0B"
        verdict = "Monitor Closely"
    else:
        risk_tier = "high"
        risk_label = "HIGH RISK"
        risk_color = "#EF4444"
        arc_color = "#EF4444"
        verdict = "Likely to Leave"

    pct = probability * 100
    # SVG arc: semicircle gauge (r=60, cx=80, cy=80)
    # full arc circumference for semicircle = pi*r = 188.5
    circ = 188.5
    fill = circ * probability

    st.divider()

    # ── SECTION HEADER ──
    st.markdown("""<div class="sec-header"><div class="sec-tag">02</div><div class="sec-title">Risk Assessment Output</div></div>""", unsafe_allow_html=True)

    c1,c2=st.columns([1,2])
    with c1:
        st.metric("Retention Risk", f"{pct:.1f}%")
        st.markdown(f"**{risk_label}**")
        st.markdown(f"**Verdict:** {verdict}")
    with c2:
        st.markdown("### Employee Summary")
        st.write(f"- Probability: **{probability:.4f}**")
        st.write(f"- Experience: **{experience} years**")
        st.write(f"- Training Hours: **{training_hours}**")
        st.write(f"- City Development Index: **{city_development_index:.2f}**")
        st.write("### Top Predictive Signals")
        st.progress(0.92,text="Training Hours")
        st.progress(0.85,text="City Development Index")
        st.progress(0.74,text="City")
        st.progress(0.68,text="Experience")
        st.progress(0.55,text="Company Size")

    # ── RISK CLASSIFICATION ALERT ──
    st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)

    if probability < 0.30:
        st.success(f"**LOW RISK · {probability:.2%}** — Employee is unlikely to seek a job change.")
    elif probability < 0.60:
        st.warning(f"**MEDIUM RISK · {probability:.2%}** — Employee may consider a job change in the future.")
    else:
        st.error(f"**HIGH RISK · {probability:.2%}** — Employee is likely to seek a job change.")

    # ── AI ADVISOR ──
    st.divider()

    st.markdown("""
    <div class="sec-header">
        <div class="sec-tag">03</div>
        <div class="sec-title">AI Retention Advisor</div>
    </div>
    """, unsafe_allow_html=True)

    with st.spinner("Generating advisory brief..."):
        ai_response = generate_ai_recommendation(
            probability, experience, training_hours,
            company_size, city_development_index
        )

    st.markdown("""<div class="ai-panel"><div class="ai-panel-header"><div class="ai-icon">⬡</div><div class="ai-panel-title">Advisory Brief</div><div class="ai-model-tag">llama3.2</div></div></div>""", unsafe_allow_html=True)
    st.markdown(ai_response)


# ─────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────
st.divider()
st.caption("RETAINIQ · CAPSTONE PROJECT · LIGHTGBM + SMOTE · EMPLOYEE RETENTION PREDICTION SYSTEM")