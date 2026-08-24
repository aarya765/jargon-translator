"""
B.Tech Jargon Translator
--------------------------------
Translates computer science jargon into everyday analogies a
non-technical parent (or relative) can actually understand.

Built for: MirAI School of Technology — Streamlit & AI Capstone
Category: EdTech & Campus Survival (#7)
"""

import streamlit as st
import google.generativeai as genai
import os
from datetime import datetime

# ---------------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------------
st.set_page_config(
    page_title="B.Tech Jargon Translator",
    page_icon="🎓",
    layout="wide",
)

# ---------------------------------------------------------------
# GEMINI CONFIG
# ---------------------------------------------------------------
API_KEY = os.environ.get("GEMINI_API_KEY", "")

if not API_KEY:
    # Streamlit Cloud secrets fallback
    try:
        API_KEY = st.secrets["GEMINI_API_KEY"]
    except Exception:
        API_KEY = ""

if API_KEY:
    genai.configure(api_key=API_KEY)

MODEL_NAME = "gemini-1.5-flash"  # gemini-pro deprecated

SYSTEM_PROMPT = """You are "Uncle Analogy" — a warm, funny, endlessly patient
translator whose only job is to explain computer science jargon to a
non-technical Indian parent who has NEVER coded in their life.

Rules you must always follow:
1. NEVER use technical words in your explanation (no "server", "API",
   "function", "variable", etc.) unless you immediately explain them
   with a real-world analogy from everyday Indian life
   (restaurants, dabbawalas, banks, kirana stores, weddings, traffic).
2. Keep it to 3-5 sentences. Parents don't want an essay.
3. Match the tone/persona requested: {persona}.
4. If a relatable Indian analogy fits, always prefer it over a generic one.
5. End with ONE short, friendly line reassuring the parent this is a
   normal, useful thing their child is learning — not something to worry about.

The jargon term or concept to explain: "{term}"
Extra context the student gave (optional): "{context}"
"""

PERSONAS = {
    "Chill Uncle at a wedding": "warm, joking, slightly filmy Bollywood-uncle energy",
    "Strict but loving Aaji/Nani": "no-nonsense, uses kitchen and household analogies",
    "Straightforward & simple": "plain, calm, zero jokes, just clear analogies",
}

# ---------------------------------------------------------------
# SESSION STATE (prevents memory loss + avoids re-calling API on every rerun)
# ---------------------------------------------------------------
if "history" not in st.session_state:
    st.session_state.history = []  # list of dicts: term, context, persona, explanation, time

if "last_result" not in st.session_state:
    st.session_state.last_result = None


# ---------------------------------------------------------------
# GEMINI CALL
# ---------------------------------------------------------------
def translate_jargon(term: str, context: str, persona_label: str) -> str:
    if not API_KEY:
        return (
            "⚠️ No Gemini API key found. Add GEMINI_API_KEY to your "
            "environment or Streamlit secrets to enable live translations."
        )

    model = genai.GenerativeModel(MODEL_NAME)
    prompt = SYSTEM_PROMPT.format(
        persona=PERSONAS[persona_label],
        term=term,
        context=context if context else "None provided",
    )

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"⚠️ Something went wrong talking to Gemini: {e}"


# ---------------------------------------------------------------
# SIDEBAR — STATS / KPI CARDS
# ---------------------------------------------------------------
with st.sidebar:
    st.markdown("### 📊 Session Stats")
    total = len(st.session_state.history)
    st.metric("Terms translated", total, delta=f"+{1 if total else 0} this session")

    if st.session_state.history:
        most_recent = st.session_state.history[-1]["term"]
        st.metric("Last term", most_recent)

    st.markdown("---")
    st.markdown("### 🕰️ History")
    if not st.session_state.history:
        st.caption("Nothing translated yet — try one below!")
    else:
        for item in reversed(st.session_state.history[-8:]):
            with st.expander(f"🧩 {item['term']} · {item['time']}"):
                st.write(item["explanation"])

    if st.session_state.history:
        if st.button("🗑️ Clear history", use_container_width=True):
            st.session_state.history = []
            st.rerun()


# ---------------------------------------------------------------
# MAIN LAYOUT
# ---------------------------------------------------------------
st.title("🎓 B.Tech Jargon Translator")
st.caption(
    "For every student who's tried to explain what they study, and every "
    "parent who's nodded politely without understanding a word."
)

col1, col2 = st.columns([2, 1])

with col1:
    with st.form("jargon_form", clear_on_submit=False):
        term = st.text_input(
            "What CS term confused your parents this time?",
            placeholder="e.g. API, Recursion, Cloud Computing, Git, Machine Learning",
        )
        context = st.text_area(
            "Optional: any extra context? (what you were doing when it came up)",
            placeholder="e.g. 'I said this while explaining my internship project'",
            height=80,
        )
        persona_label = st.selectbox("Pick your translator's personality:", list(PERSONAS.keys()))
        submitted = st.form_submit_button("🔮 Translate it!", use_container_width=True)

    if submitted:
        if not term.strip():
            st.warning("Please enter a term first!")
        else:
            with st.spinner("Uncle Analogy is thinking..."):
                explanation = translate_jargon(term, context, persona_label)

            st.session_state.last_result = {
                "term": term,
                "context": context,
                "persona": persona_label,
                "explanation": explanation,
                "time": datetime.now().strftime("%H:%M"),
            }
            st.session_state.history.append(st.session_state.last_result)

    if st.session_state.last_result:
        st.markdown("### 💬 Translation")
        st.info(st.session_state.last_result["explanation"])

with col2:
    st.markdown("### 💡 Try these")
    examples = ["API", "Recursion", "Git branch", "Cloud computing", "Machine Learning", "Database index"]
    for ex in examples:
        st.button(ex, key=f"ex_{ex}", use_container_width=True)

    st.markdown("---")
    st.markdown(
        "**How it works:** Gemini is given a strict system prompt that "
        "forces it to stay in analogy-only mode, matched to the persona "
        "you pick — so the same term gets explained differently by a "
        "'strict Aaji' vs a 'chill wedding uncle'."
    )

st.markdown("---")
st.caption("Built with Streamlit + Gemini 1.5 Flash · MirAI School of Technology Capstone")
