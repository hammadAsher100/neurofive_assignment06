import streamlit as st
from .ai import ResumeCopilot

st.set_page_config(page_title="Resume Copilot", page_icon="📄", layout="wide")

DEFAULT_RESUME = '''Hammad Khan
Software Engineering Student | AI & ML Engineer

SUMMARY
Software engineering student building AI and machine learning applications with Python.
Experienced with computer vision, NLP, RAG, APIs, Docker, and cloud deployment.

SKILLS
Python, C++, C#, Java, SQL, FastAPI, Django, Streamlit, Docker, Git, PostgreSQL,
scikit-learn, XGBoost, TensorFlow, PyTorch, LangChain, RAG, REST APIs, AWS

PROJECTS
MediMind AI
Built an AI health information platform using Django, FastAPI, PostgreSQL, Qdrant,
Docker, MLflow, Prometheus, Grafana, and Nginx. Added ML prediction workflows and
plain language explanations.

Knee Abnormality Detection
Developed a computer vision pipeline for knee MRI classification. Performed dataset
audits, cross validation, ensemble experiments, feature extraction, and inference
optimization.

AI & Data Science Projects
Built projects covering deep learning, NLP, computer vision, retrieval augmented
generation, and AI deployment.
'''
DEFAULT_JOB = '''AI Engineer Intern

We are looking for an AI Engineer Intern to help build production oriented AI features.

Responsibilities:
• Build Python based AI and machine learning applications
• Work with LLM APIs and structured model outputs
• Develop REST APIs and integrate AI services into applications
• Experiment with retrieval augmented generation and vector databases
• Containerize applications with Docker
• Collaborate using Git and write maintainable code
• Deploy services to cloud infrastructure

Preferred:
• Experience with FastAPI or Django
• Familiarity with PostgreSQL
• Experience with machine learning and deep learning
• Understanding of evaluation, testing, and production AI workflows
'''

def main():
    st.markdown(
        '<h1>📄 Resume Copilot</h1><p>Evidence based AI feedback for your next application.</p>',
        unsafe_allow_html=True,
    )
    st.divider()

    left, right = st.columns(2)
    with left:
        st.subheader("Your resume")
        resume = st.text_area("Resume", value=DEFAULT_RESUME, height=430)
    with right:
        st.subheader("Target role")
        job_description = st.text_area("Job description", value=DEFAULT_JOB, height=430)

    seniority = st.selectbox("Target seniority", ["Intern", "Junior", "Mid level", "Senior"])
    analyze = st.button("Analyze Resume", type="primary", use_container_width=True)

    if not analyze:
        return

    if len(resume.strip()) < 100 or len(job_description.strip()) < 100:
        st.error("Please provide a complete resume and job description.")
        return

    try:
        with st.spinner("Analyzing resume against the role..."):
            result = ResumeCopilot().analyze(resume, job_description, seniority)
    except Exception as exc:
        st.error(str(exc))
        return

    st.divider()
    st.subheader("AI Analysis")
    c1, c2 = st.columns([2, 1])
    with c1:
        st.metric("Estimated role alignment", f"{result.match_score}/100")
        st.progress(result.match_score / 100)
    with c2:
        st.metric("Improvement priority", result.priority)

    st.info(result.summary)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### What is already strong")
        for item in result.strengths:
            st.markdown(f"• {item}")
    with c2:
        st.markdown("### Keywords to strengthen")
        if result.missing_keywords:
            for item in result.missing_keywords:
                st.markdown(f"• `{item}`")
        else:
            st.write("No major keyword gaps identified.")

    st.markdown("### Priority actions")
    for i, action in enumerate(result.improvement_actions, 1):
        st.markdown(f"**{i}.** {action}")

    st.markdown("### Suggested bullet rewrites")
    for rewrite in result.bullet_rewrites:
        with st.expander(rewrite.original[:100]):
            st.markdown("**Improved**")
            st.write(rewrite.improved)
            st.caption(rewrite.reason)

    st.markdown("### Interview talking points")
    for point in result.interview_talking_points:
        st.markdown(f"• {point}")

    st.caption("AI feedback is advisory. Verify every statement before using it in an application.")
