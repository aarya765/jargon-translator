# 🎓 B.Tech Jargon Translator

```
$ whoami
> a b.tech student who just said "I'm optimizing the API's cursor-based
  pagination" at dinner and watched their parents' souls leave their bodies

$ ./jargon-translator --fix parents_confusion
> loading Gemini 1.5 Flash...
> loading 3 uncle/aaji personas...
> ready.
```

**Live app:** `<https://jargon-translator-juuewdbqujbgg9kfdii4ds.streamlit.app/>`

---

## 🧩 What it does

Every CS student has a moment where they say "I deployed a serverless
function" and a parent nods politely, understanding nothing. This app
fixes that.

You type in a term (API, recursion, Git branch, whatever) and pick a
"translator persona" — a chill wedding uncle, a strict-but-loving
Aaji, or a plain no-jokes explainer. Gemini then explains the term
using **only everyday Indian analogies** — restaurants, dabbawalas,
kirana stores, weddings — never technical language.

---

## ⚙️ Tech stack

| Layer | Tech |
|---|---|
| UI | Streamlit |
| AI | Google Gemini 1.5 Flash |
| Language | Python 3.11 |
| Deployment | Streamlit Community Cloud |

---

## 🏗️ System architecture

```mermaid
flowchart LR
    A[User Input<br/>term + context + persona] -->|st.form| B[Session State<br/>st.session_state.history]
    B --> C[Prompt Builder<br/>f-string + system prompt]
    C --> D[Gemini 1.5 Flash API]
    D --> E[Response Parser]
    E --> F[UI Render<br/>st.info + sidebar history]
    F --> B

    style D fill:#4285f4,color:#fff
    style B fill:#ff4b4b,color:#fff
```

**Data flow, in plain terms:**
1. User fills a `st.form` (term, optional context, persona) — wrapped in
   a form specifically so Gemini isn't re-called on every keystroke/rerun.
2. On submit, the app builds a strict system prompt via an f-string,
   injecting the term, context, and chosen persona's tone.
3. The prompt is sent to Gemini 1.5 Flash, which is instructed to reply
   in analogy-only mode, 3-5 sentences, no jargon.
4. The response is stored in `st.session_state.history` so it survives
   Streamlit reruns, and shown both in the main panel and the sidebar log.

---

## 🚀 Run it locally

```bash
git clone <your-repo-url>
cd jargon-translator
pip install -r requirements.txt

# add your key
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# then edit secrets.toml and paste your Gemini API key

streamlit run app.py
```

## ☁️ Deploy on Streamlit Community Cloud

1. Push this repo to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io) → New app.
3. Point it at `app.py`.
4. Under **App settings → Secrets**, add:
   ```
   GEMINI_API_KEY = "your-key-here"
   ```
5. Deploy. Done.

---

## 📐 Design decisions

- **`st.form` instead of live inputs** — prevents an API call firing on
  every keystroke; only fires once, on submit.
- **`st.session_state`** — keeps translation history across reruns,
  which Streamlit would otherwise wipe on every interaction.
- **Persona system** — same term, three different explanation styles,
  to demonstrate the prompt actually adapts to context rather than
  returning a static/generic response.
- **KPI cards (`st.metric`)** in the sidebar — quick session stats
  (terms translated, last term) for a "product" feel rather than a bare
  script.

---

## 🎬 Demo terms to try

`API` · `Recursion` · `Git branch` · `Cloud computing` · `Machine Learning` · `Database index`

---

Built for the **MirAI School of Technology — Streamlit & AI Capstone**
(Category B: EdTech & Campus Survival, Problem #7)
