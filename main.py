import streamlit as st

st.set_page_config(
    page_title="Pooja P | Data Cleaning & Dashboard Portfolio",
    page_icon="📊",
    layout="wide",
)

st.title("Pooja P — Data Cleaning & Dashboard Freelancer")
st.caption(
    "B.Com CA (5th Semester) • Sri GVG Visalakshi College for Women (Autonomous), Udumalpet • Day Shift Only"
)
st.write("Target Locations: Chennai, Coimbatore (Open to relocate)")
st.write("Tools: Python, SQL, Power BI, Excel (XLOOKUP), Tally")

col_a, col_b = st.columns(2)
with col_a:
    st.link_button("GitHub Profile", "https://github.com/Pooja-123-art")
with col_b:
    st.link_button("LinkedIn Profile", "https://www.linkedin.com/in/pooja-achivement")

st.divider()

st.subheader("Services")
st.markdown(
    """
    - **Messy Excel / CSV Data Cleaning:** Duplicate removal, formatting, XLOOKUP merges, clean reporting
    - **Interactive Power BI & Excel Dashboards:** Sales, expense, and inventory tracking with filters
    - **Streamlit Data Analytics Apps:** Quick browser-based tools for data workflows
    """
)

st.subheader("Live Projects")
p1, p2, p3 = st.columns(3)

with p1:
    st.markdown("### AI Data Cleaner")
    st.write("Streamlit web app for automated data cleaning workflows.")
    st.link_button("Open Live App", "https://aidatacleaner-wnxpcqzex2umosumqwbmru.streamlit.app/")

with p2:
    st.markdown("### BNPL Risk Guard")
    st.write("Interactive risk analytics dashboard for BNPL monitoring.")
    st.link_button("Open Live App", "https://bnpl-risk-guards-jybybvjr9ijnngu85tgxg5.streamlit.app/")

with p3:
    st.markdown("### Gen AI Gig Risk Predictor")
    st.write("Risk prediction web application for gig economy analytics.")
    st.link_button("Open Live App", "https://ai-gig-risk-predictor-9dd5e82hsrxjnbrd4z5w58.streamlit.app/")

st.divider()

st.subheader("Experience, Simulations & Certifications")
st.markdown(
    """
    - **GenAI Powered Data Analytics Job Simulation — Tata (Forage)** (June 2026): Exploratory data analysis & risk profiling, delinquency prediction with AI, data storytelling, AI-driven collections strategy[span_0](start_span)[span_0](end_span)
    - **Virtual R Data Analyst Intern** — YuvaIntern
    - **Accounting & Data Entry Intern** — Balaji Fashion (Tally)
    - **NPTEL Certification** — Data Science for Engineers
    - **Infosys Springboard** — Primer Banking
    """
)
