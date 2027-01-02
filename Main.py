from html import escape

import streamlit as st

st.set_page_config(
    page_title="Pooja P | Data Cleaning & Dashboard Specialist",
    page_icon="📊",
    layout="centered",
)

# ------------------------------------------------------------------ CONTENT
NAME = "Pooja P"
ROLE = "Freelance Data Cleaning & Dashboard Specialist"
BADGES = ["Fresher", "Day Shift Only", "Open to relocate"]
EDUCATION = "B.Com CA (5th Semester)"
COLLEGE = "Sri GVG Visalakshi College for Women (Autonomous), Udumalpet"
LOCATIONS = ["Chennai", "Coimbatore"]
SKILLS = ["Python", "SQL", "Power BI", "Excel (XLOOKUP)", "Tally"]
GITHUB = "https://github.com/Pooja-123-art"
LINKEDIN = "https://www.linkedin.com/in/pooja-achivement"

SERVICES = [
    ("🧹", "Messy Excel / CSV Data Cleaning",
     "Duplicates removed, formatting fixed, XLOOKUP merges done and a clean, ready-to-use report delivered."),
    ("📈", "Interactive Power BI & Excel Dashboards",
     "Clear dashboards for sales, expense and inventory tracking that make your numbers easy to read."),
    ("⚡", "Streamlit Data Analytics Web Apps",
     "Custom web apps that turn your data into interactive analysis you can open from any browser."),
]

PROJECTS = [
    ("AI Data Cleaner", "Python · Streamlit",
     "A web app that automates cleaning of messy datasets.",
     "https://aidatacleaner-wnxpcqzex2umosumqwbmru.streamlit.app/"),
    ("BNPL Risk Guard", "Python · Streamlit · Data Analysis",
     "Risk monitoring dashboard that evaluates customer credit profiles and key risk metrics.",
     "https://bnpl-risk-guards-jybybvjr9ijnngu85tgxg5.streamlit.app/"),
    ("Gen AI Gig Risk Predictor", "Python · Predictive Modeling",
     "Predictive app that assesses gig-economy risk from worker metrics.",
     "https://ai-gig-risk-predictor-9dd5e82hsrxjnbrd4z5w58.streamlit.app/"),
]

EXPERIENCE = [
    {
        "kind": "Job Simulation",
        "org": "Tata (Forage)",
        "title": "GenAI Powered Data Analytics Job Simulation",
        "when": "June 2026",
        "points": [
            "Exploratory data analysis and risk profiling",
            "Delinquency prediction with AI",
            "Data storytelling",
            "AI-driven collections strategy",
        ],
    },
    {"kind": "Internship", "org": "YuvaIntern", "title": "Virtual R Data Analyst Intern",
     "when": "", "points": []},
    {"kind": "Internship", "org": "Balaji Fashion", "title": "Accounting & Data Entry Intern (Tally)",
     "when": "", "points": []},
    {"kind": "Certification", "org": "NPTEL", "title": "Data Science for Engineers",
     "when": "", "points": []},
    {"kind": "Certification", "org": "Infosys Springboard", "title": "Primer Banking",
     "when": "", "points": []},
]

# ---------------------------------------------------------------------- CSS
CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;800&display=swap');
#MainMenu, footer, header[data-testid="stHeader"], [data-testid="stToolbar"]{display:none !important;}
.stApp{background:radial-gradient(900px 500px at 12% -5%, rgba(109,94,252,.28), transparent 60%),radial-gradient(800px 500px at 95% 5%, rgba(34,211,238,.18), transparent 60%),#0b1020;}
.block-container{max-width:980px;padding:2.2rem 1.1rem 3rem;}
.pf, .pf *{font-family:'Inter',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;box-sizing:border-box;}
.pf{color:#e6ebf5;}
.pf a, .pf a:visited, .pf a:hover{text-decoration:none !important;}
.hero{padding:30px 26px;border-radius:24px;border:1px solid rgba(255,255,255,.12);background:linear-gradient(145deg,rgba(255,255,255,.08),rgba(255,255,255,.03));box-shadow:0 20px 60px rgba(0,0,0,.35);}
.eyebrow{font-size:.8rem;letter-spacing:.14em;text-transform:uppercase;color:#7dd3fc;font-weight:600;margin:0 0 10px;}
.hero h1{font-size:clamp(2.1rem,7vw,3.6rem);line-height:1.05;font-weight:800;margin:0 0 10px;color:#ffffff;letter-spacing:-.03em;}
.grad{background:linear-gradient(90deg,#a78bfa,#22d3ee);-webkit-background-clip:text;background-clip:text;color:transparent;}
.role{font-size:1.1rem;color:#c7d2e6;margin:0 0 16px;max-width:620px;}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin:0;}
.pill{display:inline-block;padding:6px 13px;border-radius:999px;font-size:.82rem;font-weight:600;color:#dbe4f5;background:rgba(148,163,184,.14);border:1px solid rgba(148,163,184,.28);}
.pill.acc{color:#0b1020;background:linear-gradient(90deg,#a78bfa,#22d3ee);border-color:transparent;}
.btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px;}
.btn, .btn:visited{display:inline-block;padding:12px 20px;border-radius:12px;font-weight:700;font-size:.95rem;color:#ffffff !important;background:linear-gradient(135deg,#6d5efc,#22d3ee);box-shadow:0 8px 24px rgba(109,94,252,.35);}
.btn:hover{filter:brightness(1.1);}
.btn.ghost, .btn.ghost:visited{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.22);box-shadow:none;}
.sec{margin:40px 0 6px;font-size:1.5rem;font-weight:800;color:#ffffff;letter-spacing:-.02em;}
.sub{margin:0 0 16px;color:#9fb0cc;font-size:.95rem;}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;}
.card{padding:20px;border-radius:18px;border:1px solid rgba(255,255,255,.12);background:rgba(255,255,255,.05);}
.card h3{margin:0 0 6px;font-size:1.08rem;font-weight:700;color:#ffffff;}
.card p{margin:0;color:#b6c3da;font-size:.93rem;line-height:1.55;}
.ic{display:inline-flex;width:42px;height:42px;align-items:center;justify-content:center;border-radius:12px;font-size:1.25rem;background:rgba(109,94,252,.22);margin-bottom:12px;}
.stack{display:block;font-size:.8rem;color:#7dd3fc;font-weight:600;margin:0 0 8px;}
.card .btn{margin-top:16px;padding:10px 16px;font-size:.88rem;}
.k{font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:#7dd3fc;font-weight:700;margin-bottom:6px;display:block;}
.v{font-size:1.02rem;color:#ffffff;font-weight:600;margin:0 0 2px;}
.exp{display:flex;flex-direction:column;gap:14px;}
.exp .card ul{margin:10px 0 0;padding-left:18px;color:#b6c3da;font-size:.92rem;line-height:1.6;}
.meta{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-bottom:8px;}
.foot{margin-top:40px;text-align:center;color:#8193b0;font-size:.82rem;}
@media (max-width:600px){
.block-container{padding:1.2rem .8rem 2.5rem;}
.hero{padding:22px 18px;border-radius:20px;}
.btn{width:100%;text-align:center;}
.card .btn{width:auto;}
.sec{font-size:1.3rem;margin-top:32px;}
}
</style>"""


# ------------------------------------------------------------------ HELPERS
def pills(items, accent=False):
    cls = "pill acc" if accent else "pill"
    return '<div class="pills">' + "".join(f'<span class="{cls}">{escape(i)}</span>' for i in items) + "</div>"


def link_btn(label, url, ghost=False):
    cls = "btn ghost" if ghost else "btn"
    return (f'<a class="{cls}" href="{escape(url, quote=True)}" target="_blank" '
            f'rel="noopener noreferrer">{escape(label)}</a>')


def service_card(icon, title, text):
    return (f'<div class="card"><span class="ic">{icon}</span><h3>{escape(title)}</h3>'
            f'<p>{escape(text)}</p></div>')


def project_card(title, stack, text, url):
    return (f'<div class="card"><span class="stack">{escape(stack)}</span><h3>{escape(title)}</h3>'
            f'<p>{escape(text)}</p>{link_btn("Open live app", url)}</div>')


def exp_card(e):
    when = f'<span class="pill">{escape(e["when"])}</span>' if e["when"] else ""
    pts = ""
    if e["points"]:
        pts = "<ul>" + "".join(f"<li>{escape(p)}</li>" for p in e["points"]) + "</ul>"
    return (f'<div class="card"><div class="meta"><span class="pill acc">{escape(e["kind"])}</span>{when}</div>'
            f'<h3>{escape(e["title"])}</h3><p>{escape(e["org"])}</p>{pts}</div>')


# --------------------------------------------------------------------- PAGE
first, last = NAME.split(" ", 1)
hero = (
    '<div class="pf"><div class="hero">'
    '<p class="eyebrow">Portfolio</p>'
    f'<h1>{escape(first)} <span class="grad">{escape(last)}</span></h1>'
    f'<p class="role">{escape(ROLE)}</p>'
    + pills(BADGES, accent=True)
    + '<div class="btns">' + link_btn("GitHub", GITHUB) + link_btn("LinkedIn", LINKEDIN, ghost=True) + "</div>"
    "</div></div>"
)

about = (
    '<div class="pf"><div class="grid" style="margin-top:14px">'
    f'<div class="card"><span class="k">Education</span><p class="v">{escape(EDUCATION)}</p><p>{escape(COLLEGE)}</p></div>'
    f'<div class="card"><span class="k">Preferred Locations</span><p class="v">{escape(" · ".join(LOCATIONS))}</p><p>Open to relocate</p></div>'
    "</div></div>"
)

skills = (
    '<div class="pf"><p class="sec">Tools &amp; Skills</p>'
    '<p class="sub">What I work with</p>' + pills(SKILLS) + "</div>"
)

services = (
    '<div class="pf"><p class="sec">Services</p><p class="sub">How I can help your business</p>'
    '<div class="grid">' + "".join(service_card(*s) for s in SERVICES) + "</div></div>"
)

projects = (
    '<div class="pf"><p class="sec">Live Projects</p><p class="sub">Working apps you can open right now</p>'
    '<div class="grid">' + "".join(project_card(*p) for p in PROJECTS) + "</div></div>"
)

experience = (
    '<div class="pf"><p class="sec">Experience, Simulations &amp; Certifications</p>'
    '<p class="sub">Hands-on learning and training</p>'
    '<div class="exp">' + "".join(exp_card(e) for e in EXPERIENCE) + "</div></div>"
)

connect = (
    '<div class="pf"><p class="sec">Let&#39;s connect</p>'
    '<p class="sub">Find me on GitHub and LinkedIn</p>'
    '<div class="btns" style="margin-top:0">' + link_btn("GitHub", GITHUB) + link_btn("LinkedIn", LINKEDIN, ghost=True) + "</div>"
    f'<p class="foot">{escape(NAME)} · Chennai · Coimbatore</p></div>'
)

st.markdown(CSS, unsafe_allow_html=True)
for block in (hero, about, skills, services, projects, experience, connect):
    st.markdown(block, unsafe_allow_html=True)
