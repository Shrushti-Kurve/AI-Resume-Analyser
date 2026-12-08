import os
import re
import tempfile
import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError

from langchain_groq import ChatGroq
from groq import NotFoundError
from pypdf import PdfReader


def get_groq_api_key() -> str | None:
    api_key = os.environ.get("GROQ_API_KEY")
    if api_key:
        return api_key

    try:
        return st.secrets.get("GROQ_API_KEY")
    except StreamlitSecretNotFoundError:
        return None


st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Inter:wght@400;500;600;700;800&display=swap');

        .stApp {
            background:
                radial-gradient(circle at top left, rgba(234, 223, 208, 0.75), transparent 30%),
                radial-gradient(circle at top right, rgba(214, 198, 180, 0.45), transparent 26%),
                linear-gradient(180deg, #fffdf9 0%, #f7f1e8 52%, #efe6d9 100%);
            color: #4c4036;
            font-family: 'Inter', sans-serif;
        }

        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2.5rem;
            max-width: 1180px;
        }

        .hero-wrap {
            margin-bottom: 1.4rem;
        }

        .hero-card {
            background: linear-gradient(135deg, rgba(255, 254, 251, 0.94) 0%, rgba(249, 241, 230, 0.94) 100%);
            border: 1px solid rgba(125, 92, 68, 0.14);
            border-radius: 30px;
            padding: 2rem 2rem 1.7rem;
            box-shadow: 0 24px 60px rgba(99, 73, 53, 0.10);
            backdrop-filter: blur(10px);
        }

        .eyebrow {
            text-transform: uppercase;
            letter-spacing: 0.22em;
            font-size: 0.72rem;
            color: #8b6d59;
            margin-bottom: 0.5rem;
            font-weight: 700;
        }

        .hero-title {
            font-family: 'Cormorant Garamond', serif;
            font-size: clamp(3.2rem, 5vw, 4.8rem);
            line-height: 0.92;
            color: #483126;
            margin: 0 0 0.55rem;
        }

        .hero-subtitle {
            font-size: 1.06rem;
            line-height: 1.72;
            color: #6b5647;
            max-width: 68ch;
            margin: 0;
        }

        .section-label {
            text-transform: uppercase;
            letter-spacing: 0.18em;
            font-size: 0.72rem;
            font-weight: 800;
            color: #8b6d59;
            margin-bottom: 0.7rem;
        }

        .section-title {
            font-family: 'Cormorant Garamond', serif;
            font-size: 1.9rem;
            line-height: 1;
            color: #4b3629;
            margin: 0 0 0.45rem;
        }

        .section-note {
            color: #6f5a4c;
            line-height: 1.7;
            margin: 0;
        }

        .panel-card {
            background: rgba(255, 252, 248, 0.88);
            border: 1px solid rgba(125, 92, 68, 0.12);
            border-radius: 26px;
            padding: 1.3rem 1.35rem;
            box-shadow: 0 18px 40px rgba(99, 73, 53, 0.08);
            transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease;
            height: 100%;
        }

        .panel-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 22px 48px rgba(99, 73, 53, 0.12);
            border-color: rgba(125, 92, 68, 0.18);
        }

        .panel-heading {
            display: flex;
            align-items: center;
            gap: 0.55rem;
            margin-bottom: 0.95rem;
            color: #4a372b;
            font-weight: 800;
            font-size: 1rem;
        }

        .panel-icon {
            width: 2rem;
            height: 2rem;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            border-radius: 999px;
            background: linear-gradient(135deg, rgba(124, 95, 74, 0.14), rgba(168, 132, 103, 0.18));
            color: #6b4d3b;
            font-size: 1rem;
        }

        .upload-card {
            background: linear-gradient(180deg, rgba(255, 252, 247, 0.96) 0%, rgba(248, 240, 230, 0.98) 100%);
            border: 1px solid rgba(125, 92, 68, 0.12);
            border-radius: 24px;
            padding: 1rem 1rem 0.85rem;
            box-shadow: 0 14px 32px rgba(99, 73, 53, 0.07);
        }

        .stFileUploader, .stButton, .stSpinner {
            border-radius: 22px;
        }

        section[data-testid="stFileUploader"] {
            background: rgba(255, 252, 247, 0.82);
            border: 1px solid rgba(123, 94, 74, 0.16);
            border-radius: 22px;
            padding: 1.1rem 1.05rem 0.85rem;
            box-shadow: 0 12px 30px rgba(99, 73, 53, 0.06);
        }

        section[data-testid="stFileUploader"] label {
            color: #5d4638;
            font-weight: 700;
        }

        div[data-testid="stFileUploaderDropzone"] {
            background: linear-gradient(180deg, #fffaf4 0%, #f3e6d8 100%);
            border: 1.5px dashed rgba(131, 100, 78, 0.35);
            border-radius: 18px;
        }

        div[data-testid="stFileUploaderDropzone"] div,
        div[data-testid="stFileUploaderDropzone"] p,
        div[data-testid="stFileUploaderDropzone"] span {
            color: #5d4638;
        }

        div[data-testid="stButton"] button {
            background: linear-gradient(135deg, #7c5f4a 0%, #a88467 100%);
            color: #fff8f1;
            border: none;
            border-radius: 999px;
            padding: 0.8rem 1.4rem;
            font-weight: 700;
            box-shadow: 0 14px 30px rgba(106, 76, 54, 0.22);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }

        div[data-testid="stButton"] button:hover {
            transform: translateY(-1px);
            box-shadow: 0 18px 34px rgba(106, 76, 54, 0.28);
        }

        div[data-testid="stButton"] button[kind="secondary"] {
            background: transparent;
            color: #6b4d3b;
            border: 1px solid rgba(125, 92, 68, 0.18);
            box-shadow: none;
        }

        div[data-testid="stButton"] button[kind="secondary"]:hover {
            background: rgba(255, 250, 244, 0.92);
            box-shadow: 0 14px 28px rgba(99, 73, 53, 0.12);
        }

        .status-box {
            background: rgba(255, 250, 244, 0.72);
            border: 1px solid rgba(125, 92, 68, 0.14);
            border-radius: 20px;
            padding: 1rem 1.1rem;
            color: #6a5748;
            box-shadow: 0 12px 28px rgba(99, 73, 53, 0.06);
        }

        .analysis-panel {
            background: rgba(255, 248, 241, 0.84);
            border: 1px solid rgba(125, 92, 68, 0.14);
            border-radius: 24px;
            padding: 1.2rem 1.3rem;
            box-shadow: 0 18px 40px rgba(99, 73, 53, 0.09);
        }

        .analysis-panel h1, .analysis-panel h2, .analysis-panel h3 {
            font-family: 'Cormorant Garamond', serif;
            color: #4b3629;
        }

        .analysis-panel p, .analysis-panel li, .analysis-panel strong {
            color: #5d4638;
        }

        .result-shell {
            background: rgba(255, 250, 244, 0.84);
            border: 1px solid rgba(125, 92, 68, 0.14);
            border-radius: 26px;
            padding: 1.3rem 1.35rem;
            box-shadow: 0 18px 40px rgba(99, 73, 53, 0.09);
        }

        .result-shell h1, .result-shell h2, .result-shell h3 {
            font-family: 'Cormorant Garamond', serif;
            color: #4b3629;
        }

        .result-shell p, .result-shell li {
            color: #5d4638;
            line-height: 1.7;
        }

        .result-note {
            color: #7a6352;
            font-size: 0.95rem;
        }

        .score-card {
            background: linear-gradient(180deg, rgba(255, 251, 245, 0.98) 0%, rgba(247, 239, 228, 0.98) 100%);
            border-radius: 28px;
            border: 1px solid rgba(125, 92, 68, 0.14);
            padding: 1.25rem 1.3rem;
            box-shadow: 0 18px 40px rgba(99, 73, 53, 0.10);
            height: 100%;
        }

        .score-value {
            font-family: 'Cormorant Garamond', serif;
            font-size: clamp(3rem, 5vw, 4.6rem);
            line-height: 0.9;
            color: #4a372b;
            margin: 0;
        }

        .score-caption {
            color: #6d5648;
            font-weight: 600;
            margin-top: 0.2rem;
            margin-bottom: 0.9rem;
        }

        .score-track {
            height: 14px;
            background: rgba(107, 86, 71, 0.14);
            border-radius: 999px;
            overflow: hidden;
            box-shadow: inset 0 1px 3px rgba(74, 55, 43, 0.10);
        }

        .score-fill {
            height: 100%;
            border-radius: 999px;
            transition: width 0.35s ease;
        }

        .score-green {
            background: linear-gradient(90deg, #7bb071 0%, #4f8a5d 100%);
        }

        .score-orange {
            background: linear-gradient(90deg, #f0a45d 0%, #d9822d 100%);
        }

        .score-red {
            background: linear-gradient(90deg, #da6e62 0%, #b94e44 100%);
        }

        .analysis-panel-card {
            background: rgba(255, 252, 248, 0.9);
            border: 1px solid rgba(125, 92, 68, 0.12);
            border-radius: 26px;
            padding: 1.2rem 1.25rem;
            box-shadow: 0 16px 36px rgba(99, 73, 53, 0.08);
            height: 100%;
        }

        .analysis-panel-card h1,
        .analysis-panel-card h2,
        .analysis-panel-card h3,
        .analysis-panel-card h4 {
            font-family: 'Cormorant Garamond', serif;
            color: #4b3629;
        }

        .analysis-panel-card p,
        .analysis-panel-card li,
        .analysis-panel-card strong {
            color: #5d4638;
            line-height: 1.7;
        }

        div[data-testid="stMarkdownContainer"] p,
        div[data-testid="stMarkdownContainer"] li,
        div[data-testid="stMarkdownContainer"] span {
            color: #5d4638;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-wrap">
        <div class="hero-card">
            <div class="eyebrow"></div>
            <div class="hero-title">🤖 AI Resume Analyzer</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="section-label"></div>
    <div class="section-title">Add your documents</div>
    <p class="section-note"></p>
    """,
    unsafe_allow_html=True,
)

upload_left, upload_right = st.columns(2, gap="large")
with upload_left:
    st.markdown(
        """
        <div class="upload-card">
            <div class="panel-heading"><span class="panel-icon">📄</span><span>Upload Resume</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    resume = st.file_uploader("Resume PDF", type="pdf", label_visibility="collapsed")

with upload_right:
    st.markdown(
        """
        <div class="upload-card">
            <div class="panel-heading"><span class="panel-icon">💼</span><span>Upload Job Description</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    jd = st.file_uploader("Job Description PDF", type="pdf", label_visibility="collapsed")

st.markdown("<div style='height: 0.35rem;'></div>", unsafe_allow_html=True)

analyze_pressed = st.button("🚀 Analyze Resume", use_container_width=True)

if analyze_pressed:

    if resume is None or jd is None:
        st.warning("Please upload both PDFs to continue.")
        st.stop()

    groq_api_key = get_groq_api_key()
    if not groq_api_key:
        st.error(
            "Groq API key is not configured. Set `GROQ_API_KEY` in your "
            "environment or add it to `.streamlit/secrets.toml`."
        )
        st.stop()

    with tempfile.TemporaryDirectory() as temp_dir:

        resume_path = os.path.join(temp_dir, "resume.pdf")
        jd_path = os.path.join(temp_dir, "jd.pdf")

        with open(resume_path, "wb") as f:
            f.write(resume.read())

        with open(jd_path, "wb") as f:
            f.write(jd.read())

        st.info("Preparing your documents for analysis.")

        try:
            resume_text = "\n\n".join(
                page.extract_text() or "" for page in PdfReader(resume_path).pages
            ).strip()
        except Exception as e:
            st.error(f"Resume PDF Error:\n{e}")
            st.stop()

        try:
            jd_text = "\n\n".join(
                page.extract_text() or "" for page in PdfReader(jd_path).pages
            ).strip()
        except Exception as e:
            st.error(f"Job Description PDF Error:\n{e}")
            st.stop()

        if not resume_text:
            st.error("No readable text was found in the resume PDF.")
            st.stop()
        if not jd_text:
            st.error("No readable text was found in the job description PDF.")
            st.stop()

        prompt = f"""
You are an ATS Resume Analyzer.

Compare only the candidate's resume with the job description. Keep the two sources
separate: requirements in the job description are not evidence that the candidate
has those skills. Use only facts stated in the documents; do not invent experience,
skills, qualifications, or achievements. Treat a requirement as missing only when
it is not supported by the resume, and distinguish "not stated" from "does not have."

Calculate the ATS Score from 0 to 100 based on how well the resume demonstrates
the job's stated required and preferred qualifications. Do not award points for
information that appears only in the job description. Keep the score consistent
with the missing skills and weaknesses.

Return the answer in this exact structure:
ATS Score: <integer from 0 to 100>
Matching Skills: <comma-separated list, or None identified>
Missing Skills: <comma-separated list, or None identified>
Strengths: <short paragraph grounded in the resume>
Weaknesses: <short paragraph grounded in the comparison>
Suggestions: <specific, truthful improvements; do not suggest claiming skills the resume does not support>

RESUME (candidate evidence):
{resume_text}

JOB DESCRIPTION (role requirements):
{jd_text}
"""

        llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0,
            api_key=groq_api_key,
        )

        with st.spinner("Analyzing your Resume using AI..."):
            try:
                response = llm.invoke(prompt)
            except NotFoundError:
                st.error(
                    "Groq could not find the configured model. Check that "
                    "`openai/gpt-oss-20b` is available to your Groq account."
                )
                st.stop()

        st.success("Analysis Complete!")

        def extract_section(text, label):
            pattern = rf"{label}:\s*(.*?)(?=\n[A-Z][A-Za-z ]+:|\Z)"
            match = re.search(pattern, text, re.S)
            return match.group(1).strip() if match else "Not provided"

        def extract_score(text):
            score_match = re.search(r"ATS Score:\s*(\d{1,3})", text, re.I)
            if score_match:
                return max(0, min(100, int(score_match.group(1))))
            return None

        ats_score = extract_score(response.content)
        if ats_score is None:
            st.error(
                "The AI response did not include a valid ATS Score. "
                "Review the complete analysis below instead of showing an incorrect score."
            )
            st.markdown(response.content)
            st.stop()

        matching_skills = extract_section(response.content, "Matching Skills")
        missing_skills = extract_section(response.content, "Missing Skills")
        strengths = extract_section(response.content, "Strengths")
        weaknesses = extract_section(response.content, "Weaknesses")
        suggestions = extract_section(response.content, "Suggestions")

        score_color = "#7bb071" if ats_score >= 80 else "#d9822d" if ats_score >= 60 else "#b94e44"
        score_class = "score-green" if ats_score >= 80 else "score-orange" if ats_score >= 60 else "score-red"

        st.markdown("<div class='section-label'>Analysis Dashboard</div>", unsafe_allow_html=True)

        score_col, status_col = st.columns([1.25, 1.75], gap="large")
        with score_col:
            st.markdown(
                f"""
                <div class="score-card">
                    <div class="panel-heading"><span class="panel-icon">🏁</span><span>ATS Score</span></div>
                    <p class="score-value">{ats_score}</p>
                    <div class="score-caption">/100 overall match score</div>
                    <div class="score-track">
                        <div class="score-fill {score_class}" style="width: {ats_score}%;"></div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.metric("ATS Score", f"{ats_score}/100")

        with status_col:
            st.markdown(
                """
                <div class="panel-card">
                    <div class="panel-heading"><span class="panel-icon">✨</span><span>Match Summary</span></div>
                    <p class="section-note">A quick snapshot of the strongest signals found in the resume and job description.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if ats_score >= 80:
                st.success("Strong match. The resume aligns well with the job description.")
            elif ats_score >= 60:
                st.warning("Moderate match. A few skills or keywords should be strengthened.")
            else:
                st.error("Low match. The resume needs significant alignment with the role.")
            st.info("Green: 80+ | Orange: 60-79 | Red: Below 60")

        st.markdown("<div style='height: 0.35rem;'></div>", unsafe_allow_html=True)

        row_two_left, row_two_right = st.columns(2, gap="large")
        with row_two_left:
            st.markdown(
                f"""
                <div class="analysis-panel-card">
                    <div class="panel-heading"><span class="panel-icon">✅</span><span>Matching Skills</span></div>
                    <div>{matching_skills}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with row_two_right:
            st.markdown(
                f"""
                <div class="analysis-panel-card">
                    <div class="panel-heading"><span class="panel-icon">⚠️</span><span>Missing Skills</span></div>
                    <div>{missing_skills}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("<div style='height: 0.35rem;'></div>", unsafe_allow_html=True)

        row_three_left, row_three_right = st.columns(2, gap="large")
        with row_three_left:
            st.markdown(
                f"""
                <div class="analysis-panel-card">
                    <div class="panel-heading"><span class="panel-icon">💪</span><span>Strengths</span></div>
                    <div>{strengths}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with row_three_right:
            st.markdown(
                f"""
                <div class="analysis-panel-card">
                    <div class="panel-heading"><span class="panel-icon">🧭</span><span>Weaknesses</span></div>
                    <div>{weaknesses}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("<div style='height: 0.35rem;'></div>", unsafe_allow_html=True)

        st.markdown(
            f"""
            <div class="analysis-panel-card">
                <div class="panel-heading"><span class="panel-icon">💡</span><span>Suggestions</span></div>
                <div>{suggestions}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.download_button(
            label="⬇️ Download Report",
            data=response.content,
            file_name="resume_analysis.txt",
            mime="text/plain",
            use_container_width=True,
        )

        with st.expander("Show Complete AI Analysis"):
            st.markdown(response.content)