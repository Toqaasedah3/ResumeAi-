# 🧭 Resume Career Paths App

A web app built with **Streamlit** that analyzes resumes (PDF files) and suggests personalized career paths using **LLM models** via **OpenRouter** or **Together AI**.

---

## 🚀 Live Demo
Try it here:  
👉 [https://cldqcjug9x43vujynqxnts.streamlit.app](https://clqdcjug9x43vujvnqxnts.streamlit.app/)

---

## 🧠 Features
- 📂 Upload your resume (PDF)
- 🧩 Extract structured info (skills, education, experience)
- 🧑‍💼 Build a candidate profile
- 🚀 Suggest suitable career paths
- 🎯 Generate a 30/60/90-day learning plan

---

## 🧰 Tech Stack
- **Python 3.12**
- **Streamlit**
- **OpenRouter API / Together AI**
- **pypdf**, **dotenv**, **httpx**
- **LLMs**: `meta-llama/llama-3.1-70b-instruct`

---

## ⚙️ Setup (for local use)
```bash
# 1. Clone this repository
git clone https://github.com/Toqaasedah3/ResumeAi-.git

# 2. Install dependencies
pip install -r requirements.txt

# 3. Create a .env file with:
OPENROUTER_API_KEY=your_key_here
OPENROUTER_MODEL=meta-llama/llama-3.1-70b-instruct

# 4. Run the app
streamlit run app_streamlit.py
