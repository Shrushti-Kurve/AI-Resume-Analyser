# 📊 Placement & Internship Intelligence Platform

## 🚀 Overview

The Placement & Internship Intelligence Platform is an end-to-end career analytics solution that combines Tableau dashboards, SQL analysis, Python data processing, and an AI-powered Resume Analyzer using Retrieval-Augmented Generation (RAG).

The platform helps students explore hiring trends, salary insights, required skills, placement readiness, and analyze resumes against job descriptions to generate ATS scores and personalized improvement suggestions.

---

## 🎯 Problem Statement

Students often struggle to identify:

* High-demand job roles
* Industry-required skills
* Expected salary ranges
* Geographic hiring opportunities
* Their overall placement readiness
* Resume compatibility with job descriptions

This project addresses these challenges by providing a centralized analytics platform for data-driven career planning and AI-assisted resume evaluation.

---

## ✨ Key Features

### 📌 Executive KPI Dashboard

* Total Companies Hiring
* Total Job Openings
* Average Salary Analysis
* Placement Readiness Score

### 📈 Hiring Demand Analysis

* Most In-Demand Roles
* Job Role Distribution
* Role-wise Hiring Insights

### 💰 Salary Intelligence

* Average Salary by Role
* Top Paying Cities
* Compensation Comparison

### 🛠️ Skill Demand Analysis

* Most Demanded Skills
* Skills Required Across Roles
* Role-Skill Relationship Analysis

### 🌍 Geographic Insights

* Hiring Distribution Across Locations
* Opportunity Hotspot Identification

### 🎓 Career Readiness Assessment

* Placement Readiness Score
* Skill Gap Identification
* Career Planning Recommendations

### 🤖 AI Resume Analyzer (RAG)

* Upload Resume (PDF)
* Upload Job Description (PDF)
* ATS Score Analysis
* Resume–Job Description Matching
* Matching Skills Detection
* Missing Skills Identification
* Strengths & Weaknesses Analysis
* Personalized Resume Suggestions

---

## 📊 Dashboard Preview

### Main Dashboard

![Dashboard](dashboard/Dashboard%201.png)

---

## 🧰 Tech Stack

* 📊 Tableau
* 🗄️ SQL
* 🐍 Python
* 🐼 Pandas
* 📓 Jupyter Notebook
* 🌐 Streamlit
* 🔗 LangChain
* 🧠 Groq Llama 3.1
* 🤗 Hugging Face Embeddings
* 🗃️ ChromaDB
* 📄 PyPDF

---

## 📂 Dataset Information

The platform utilizes placement and job-market datasets containing:

* Company Information
* Job Roles
* Salary Details
* Required Skills
* Hiring Locations
* Career Readiness Metrics
* Resume & Job Description PDFs for AI analysis

---

## 🔍 Key Insights

* Data Analyst roles dominate hiring demand.
* SQL and Excel remain among the most requested skills.
* Data Scientist positions offer higher average salaries.
* Major hiring opportunities are concentrated in cities such as New York, Chicago, and San Francisco.
* Readiness score analysis highlights critical skill gaps for aspiring candidates.
* AI-powered resume analysis identifies missing skills and improves ATS compatibility.

---

## 💡 Business Impact

* Enables data-driven career planning.
* Helps students prioritize high-demand skills.
* Provides salary benchmarking across roles.
* Assists in identifying high-opportunity locations.
* Supports strategic placement preparation.
* Improves resume quality using AI-based recommendations.

---

## 📁 Repository Structure

```text
placement/

├── dashboard/
│   ├── Dashboard 1.png
│   └── dashboard.twbx
│
├── dataset/
│   ├── placement_dataset.csv
│   └── updatedxls.csv
│
├── notebooks/
│
├── sql/
│
├── rag/
│   ├── app.py
│   ├── analyze.py
│   ├── ingest.py
│   ├── requirements.txt
│   ├── resume/
│   ├── job_descriptions/
│   └── vector_db/
│
└── README.md
```

---

## ▶️ Running the AI Resume Analyzer

```bash
cd rag

python -m venv .venv

source .venv/bin/activate     # macOS/Linux

pip install -r requirements.txt

streamlit run app.py
```

The resume analyzer requires a Groq API key. Configure it using either method
before starting the app:

```bash
export GROQ_API_KEY="your-groq-api-key"
streamlit run app.py
```

Or create `.streamlit/secrets.toml` inside `rag/` with:

```toml
GROQ_API_KEY = "your-groq-api-key"
```

Do not commit your API key. The `rag/.gitignore` excludes `.streamlit/`.

---

## 🔮 Future Enhancements

* Resume Rewrite Suggestions
* Download ATS Report as PDF
* Multiple Job Description Comparison
* Placement Prediction using Machine Learning
* AI Career Recommendation System
* Dashboard Deployment
* Interview Question Generator

---

## 👩‍💻 Author

**Shrushti Kurve**

B.Tech Data Science | Data Analytics | Machine Learning | AI | Tableau | SQL | Python# AI-Resume-Analyser
# AI-Resume-Analyser
# AI-Resume-Analyser
# AI-Resume-Analyser
