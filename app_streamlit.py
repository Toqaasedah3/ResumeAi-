import os, json
import streamlit as st
from dotenv import load_dotenv
from core.pdf_utils import extract_text
from core.chain import extract_structured, build_profile, suggest_paths, learning_plan
from core.llm_client import call_openrouter

# --- Load environment variables from .env ---
load_dotenv()

# مفاتيح البيئة
if not os.getenv("OPENROUTER_API_KEY"):
    st.warning("⚠️ OPENROUTER_API_KEY is missing in your .env file.")
if not os.getenv("OPENROUTER_MODEL"):
    os.environ["OPENROUTER_MODEL"] = "meta-llama/llama-3.1-70b-instruct"

# --- Streamlit page config ---
st.set_page_config(page_title="Resume → Career Paths", page_icon="🧭", layout="centered")

# === Navy & Beige Theme ===
st.markdown("""
<style>
:root{
  /* Palette */
  --navy-900:#0b1b2b;   /* very dark navy */
  --navy-800:#122643;
  --navy-700:#173455;
  --navy-600:#1e4673;
  --beige-100:#F6EDDC;  /* soft beige */
  --beige-200:#EFE3CC;
  --beige-300:#E6D6B8;
  --ink:#0b1b2b;
  --text:#0f1623;
}

/* App background + default text  */
.stApp{
  background: linear-gradient(180deg, var(--navy-900) 0%, var(--navy-800) 60%, var(--navy-700) 100%);
  color: var(--beige-100);
  font-weight: 500;
}
.block-container{ max-width: 960px; padding-top: 2rem; }

/* Headings */
h1,h2,h3{
  color: var(--beige-100);
  letter-spacing:.2px;
  font-weight: 800;
}

/* Header bar */
.app-header{
  display:flex; align-items:center; gap:12px;
  background: rgba(255,255,255,.06);
  border:1px solid rgba(255,255,255,.12);
  padding:.85rem 1rem; border-radius:16px; margin-bottom:1rem;
  box-shadow: 0 8px 26px rgba(0,0,0,.24);
}
.app-badge{
  font-size:.78rem; padding:.15rem .6rem; border-radius:999px;
  background: var(--beige-200); color: var(--ink); font-weight:700;
  border:1px solid rgba(0,0,0,.08);
}

/* Card */
.card{
  border-radius:18px; padding:18px 22px; margin-bottom:16px;
  background: linear-gradient(180deg, rgba(255,255,255,.10), rgba(255,255,255,.06));
  border:1px solid rgba(255,255,255,.16);
  box-shadow: 0 12px 30px rgba(0,0,0,.30);
}
.card h3{ margin:0 0 8px 0; }

/* File uploader / expanders / json boxes */
.stFileUploader, .st-expander, .stJson{
  border-radius:14px;
}
.st-expander{
  background: rgba(255,255,255,.07);
  border:1px solid rgba(255,255,255,.12);
}

/* Buttons: primary = beige, text navy; hover = deeper beige */
.stButton>button{
  background: var(--beige-200);
  color: var(--ink);
  border:1px solid rgba(0,0,0,.10);
  border-radius:12px;
  padding:.6rem 1.1rem;
  font-weight:800;
  letter-spacing:.2px;
  transition:.25s ease;
  box-shadow: 0 6px 16px rgba(0,0,0,.22);
}
.stButton>button:hover{
  background: var(--beige-300);
  transform: translateY(-1px);
}

/* Sidebar */
.css-1d391kg, .stSidebar{
  background: linear-gradient(180deg, var(--navy-800), var(--navy-700));
}
.stSidebar [data-testid="stSidebarNav"] h2{ color: var(--beige-100); }

/* Dividers + footer */
hr{ border:1px solid rgba(255,255,255,.14); }
footer{ text-align:center; color: var(--beige-200); font-size:.85rem; margin-top:2rem; }
</style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown("""
<div class="app-header">
  <h1>🧭 Resume → Career Paths</h1>
  <span class="app-badge">Navy · Beige</span>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="card">
  <h3>💡 How It Works</h3>
  <ul>
    <li>📂 Upload your resume (PDF)</li>
    <li>🧠 Extract structured info (skills, education, experience)</li>
    <li>👤 Build your profile</li>
    <li>🚀 Suggest suitable career paths</li>
    <li>🎯 Generate a 30/60/90-day learning plan</li>
  </ul>
</div>
""", unsafe_allow_html=True)

# --- Session State ---
for k in ("structured","profile","paths","plan"):
    st.session_state.setdefault(k, None)

# --- Sidebar ---
st.sidebar.header("⚙️ Model Settings")
model = st.sidebar.text_input("Model ID", value=os.getenv("OPENROUTER_MODEL"))
os.environ["OPENROUTER_MODEL"] = model
force_json = st.sidebar.checkbox("Force JSON mode (if supported)", value=True)
os.environ["OPENROUTER_FORCE_JSON"] = "1" if force_json else "0"

# --- Step 1: Upload Resume ---
st.markdown("### 📄 Step 1: Upload Resume")
pdf = st.file_uploader("Upload your resume (PDF only)", type=["pdf"])
resume_text = ""
if pdf:
    resume_text = extract_text(pdf.read())
    with st.expander("🔍 Preview extracted text"):
        st.write(resume_text[:3000] + ("..." if len(resume_text) > 3000 else ""))

st.markdown("---")

# --- Step 2: Extract Structured JSON ---
st.markdown("### 🧠 Step 2: Extract Structured JSON")
if st.button("Analyze Resume"):
    if not resume_text.strip():
        st.warning("⚠️ Please upload a resume first.")
    else:
        with st.spinner("Extracting structured data..."):
            st.session_state.structured = extract_structured(resume_text)
        st.success("✅ Structured JSON created successfully.")
        st.json(st.session_state.structured)

# --- Step 3: Build Profile ---
st.markdown("### 👤 Step 3: Build Profile")
if st.button("Generate Profile"):
    if not st.session_state.structured:
        st.warning("⚠️ Run Step 2 first.")
    else:
        with st.spinner("Building profile..."):
            st.session_state.profile = build_profile(st.session_state.structured)
        st.success("✅ Profile generated.")
        st.json(st.session_state.profile)

# --- Step 4: Suggest Career Paths ---
st.markdown("### 🚀 Step 4: Suggest Career Paths")
if st.button("Find Career Paths"):
    if not st.session_state.profile:
        st.warning("⚠️ Run Step 3 first.")
    else:
        with st.spinner("Analyzing career options..."):
            st.session_state.paths = suggest_paths(st.session_state.structured, st.session_state.profile)
        st.success("✅ Career paths ready.")
        st.json(st.session_state.paths)

# --- Step 5: Learning Plan ---
st.markdown("### 🎯 Step 5: Create 30/60/90 Learning Plan")
if st.button("Generate Learning Plan"):
    if not st.session_state.paths:
        st.warning("⚠️ Run Step 4 first.")
    else:
        with st.spinner("Generating learning plan..."):
            st.session_state.plan = learning_plan(st.session_state.structured, st.session_state.profile, st.session_state.paths)
        st.success("✅ Learning plan completed.")
        st.json(st.session_state.plan)
        st.download_button(
            "💾 Download All (JSON)",
            json.dumps({
                "structured": st.session_state.structured,
                "profile": st.session_state.profile,
                "paths": st.session_state.paths,
                "plan": st.session_state.plan
            }, indent=2).encode("utf-8"),
            file_name="resume_career_paths.json",
            mime="application/json"
        )

# --- Footer ---
st.markdown("<footer>✨ Built with ❤️ — Navy & Beige Edition</footer>", unsafe_allow_html=True)
