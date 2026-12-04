import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Hanee Patel | Data Analyst Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

BASE_DIR = Path(__file__).parent

# ---------- Custom CSS ----------
st.markdown(
    """
    <style>
    .block-container {padding-top: 1.5rem; max-width: 1100px;}
    #MainMenu, footer {visibility: hidden;}

    .hero {
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 50%, #db2777 100%);
        padding: 3.5rem 2.5rem;
        border-radius: 24px;
        color: white;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .hero h1 {font-size: 3rem; margin: 0; color: white;}
    .hero h3 {font-weight: 400; margin: .5rem 0 1rem 0; color: #f3e8ff;}
    .hero p {max-width: 700px; margin: 0 auto; font-size: 1.05rem; color: #ede9fe;}

    .badge {
        display: inline-block;
        background: rgba(255,255,255,.18);
        padding: .35rem .9rem;
        border-radius: 999px;
        margin: .25rem;
        font-size: .9rem;
        color: white;
    }
    .section-title {
        font-size: 2rem;
        font-weight: 700;
        margin: 2.5rem 0 .3rem 0;
    }
    .section-sub {color: #6b7280; margin-bottom: 1.2rem;}

    .stat-card {
        background: #f5f3ff;
        border-radius: 16px;
        padding: 1.3rem;
        text-align: center;
    }
    .stat-card h2 {margin: 0; color: #4f46e5; font-size: 2.2rem;}
    .stat-card p {margin: 0; color: #4b5563;}

    .step-card {
        background: #fdf2f8;
        border-radius: 16px;
        padding: 1.2rem;
        text-align: center;
        height: 100%;
    }
    .step-card .icon {font-size: 2rem;}
    .step-card h4 {margin: .4rem 0 .2rem 0; color: #be185d;}
    .step-card p {margin: 0; font-size: .9rem; color: #4b5563;}

    .tag {
        display: inline-block;
        background: #ede9fe;
        color: #5b21b6;
        padding: .2rem .7rem;
        border-radius: 999px;
        font-size: .8rem;
        margin: .15rem .2rem .15rem 0;
        font-weight: 600;
    }

    .sk-wrap {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
        gap: 1.2rem;
    }
    .sk-panel {
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-top: 4px solid #6d28d9;
        border-radius: 14px;
        padding: 1.2rem 1.4rem 0.8rem 1.4rem;
        box-shadow: 0 2px 10px rgba(17, 24, 39, .05);
    }
    .sk-panel.p2 {border-top-color: #be185d;}
    .sk-panel.p3 {border-top-color: #0f766e;}
    .sk-head {
        font-size: .78rem;
        font-weight: 700;
        letter-spacing: .12em;
        text-transform: uppercase;
        color: #6b7280;
        margin-bottom: .4rem;
    }
    .sk-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: .7rem 0;
        border-bottom: 1px solid #f3f4f6;
    }
    .sk-row:last-child {border-bottom: none;}
    .sk-name {font-weight: 600; color: #1f2937;}
    .dots {display: flex; gap: 5px;}
    .dot {width: 11px; height: 11px; border-radius: 50%; background: #e5e7eb;}
    .dot.on {background: #6d28d9;}
    .p2 .dot.on {background: #be185d;}
    .p3 .dot.on {background: #0f766e;}
    .sk-legend {color: #9ca3af; font-size: .8rem; margin-top: .8rem;}

    .footer {
        text-align: center;
        color: #9ca3af;
        margin-top: 3rem;
        padding: 1.5rem 0;
        border-top: 1px solid #e5e7eb;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

LINKEDIN = "https://www.linkedin.com/in/hanee-patel-3a5957362/"
GITHUB = "https://github.com/hanipatel2510"
EMAIL = "hneepatel@gmail.com"

# ---------- HERO ----------
st.markdown(
    """
    <div class="hero">
        <p style="font-size:1.1rem;">👋 Hello, I'm</p>
        <h1>Hanee Patel</h1>
        <h3>Aspiring Data Analyst</h3>
        <p>I turn raw data into clear insights and interactive dashboards
        that help people make better decisions.</p>
        <br>
        <span class="badge">🐍 Python</span>
        <span class="badge">📗 Excel</span>
        <span class="badge">📊 Power BI</span>
        <span class="badge">🗄️ SQL</span>
        <span class="badge">🚀 Streamlit</span>
    </div>
    """,
    unsafe_allow_html=True,
)

b1, b2, b3, _ = st.columns([1, 1, 1, 3])
b1.link_button("🔗 LinkedIn", LINKEDIN, use_container_width=True)
b2.link_button("💻 GitHub", GITHUB, use_container_width=True)
b3.link_button("📧 Email Me", f"mailto:{EMAIL}", use_container_width=True)

# ---------- STATS ----------
st.write("")
s1, s2, s3, s4 = st.columns(4)
stats = [
    ("4", "Projects Built"),
    ("2", "Live Web Apps"),
    ("5", "Tools & Skills"),
    ("100%", "Passion for Data"),
]
for col, (num, label) in zip([s1, s2, s3, s4], stats):
    col.markdown(
        f'<div class="stat-card"><h2>{num}</h2><p>{label}</p></div>',
        unsafe_allow_html=True,
    )

# ---------- ABOUT ----------
st.markdown('<div class="section-title">👩‍💻 About Me</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-sub">A little about who I am and what I do</div>',
    unsafe_allow_html=True,
)
a1, a2 = st.columns([3, 2])
with a1:
    st.write(
        "I am a data analytics learner who loves finding stories hidden inside data. "
        "I build hands-on projects with real-world datasets using Python, Excel, "
        "Power BI and Streamlit, from cleaning messy data to presenting clear visuals."
    )
    st.write(
        "I believe a good analysis is not only about numbers. It should be easy to "
        "understand and useful for the person reading it. That is why I focus on "
        "clean dashboards and simple explanations."
    )
with a2:
    with st.container(border=True):
        st.markdown("**🎯 What I'm focusing on**")
        st.markdown(
            "- Data cleaning & analysis\n"
            "- Interactive dashboards\n"
            "- Exploratory Data Analysis (EDA)\n"
            "- Telling stories with data"
        )

# ---------- PROCESS ----------
st.markdown('<div class="section-title">⚙️ How I Work</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-sub">My simple 5-step approach to every project</div>',
    unsafe_allow_html=True,
)
steps = [
    ("📥", "Collect", "Gather the right data"),
    ("🧹", "Clean", "Fix errors & missing values"),
    ("🔍", "Analyze", "Find patterns & insights"),
    ("📊", "Visualize", "Build charts & dashboards"),
    ("📢", "Share", "Present clear conclusions"),
]
for col, (icon, title, desc) in zip(st.columns(5), steps):
    col.markdown(
        f'<div class="step-card"><div class="icon">{icon}</div>'
        f"<h4>{title}</h4><p>{desc}</p></div>",
        unsafe_allow_html=True,
    )

# ---------- SKILLS ----------
st.markdown('<div class="section-title">🛠️ Skills</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-sub">Tools and technologies I work with</div>',
    unsafe_allow_html=True,
)

skill_groups = [
    ("p1", "Data Analysis", [("Excel", 4), ("Python", 3), ("Pandas", 3), ("SQL", 2)]),
    ("p2", "Visualization", [("Power BI", 4), ("Excel Dashboards", 4), ("Matplotlib", 3)]),
    ("p3", "Apps & Tools", [("Streamlit", 3), ("GitHub", 3), ("VS Code", 4)]),
]

panels = ""
for cls, title, items in skill_groups:
    rows = ""
    for name, level in items:
        dots = "".join(
            f'<span class="dot {"on" if i < level else ""}"></span>' for i in range(5)
        )
        rows += (
            f'<div class="sk-row"><span class="sk-name">{name}</span>'
            f'<span class="dots">{dots}</span></div>'
        )
    panels += (
        f'<div class="sk-panel {cls}"><div class="sk-head">{title}</div>{rows}</div>'
    )

st.markdown(f'<div class="sk-wrap">{panels}</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sk-legend">● ● ● ● ● = Expert &nbsp;|&nbsp; ● ● ● = Comfortable &nbsp;|&nbsp; ● ● = Learning</div>',
    unsafe_allow_html=True,
)

# ---------- PROJECTS ----------
st.markdown('<div class="section-title">🚀 Projects</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-sub">Some of the things I have built</div>',
    unsafe_allow_html=True,
)

p1, p2 = st.columns(2)
with p1:
    with st.container(border=True):
        st.markdown("### 📚 Bookstore Project")
        st.markdown(
            '<span class="tag">Python</span><span class="tag">Streamlit</span>',
            unsafe_allow_html=True,
        )
        st.write("A Streamlit web app that displays and explores bookstore data.")
        c1, c2 = st.columns(2)
        c1.link_button(
            "🚀 Live App",
            "https://bookstore-project-bcts7jkbqzamvshs3vnhye.streamlit.app/",
            use_container_width=True,
        )
        c2.link_button(
            "💻 Code",
            "https://github.com/hanipatel2510/bookstore-project",
            use_container_width=True,
        )
with p2:
    with st.container(border=True):
        st.markdown("### 🚢 Titanic EDA")
        st.markdown(
            '<span class="tag">Python</span><span class="tag">EDA</span>'
            '<span class="tag">Streamlit</span>',
            unsafe_allow_html=True,
        )
        st.write("EDA of the Titanic dataset to find survival factors.")
        c1, c2 = st.columns(2)
        c1.link_button(
            "🚀 Live App",
            "https://titanic-eda-survival-analysis-wqf2e9jbckrraekuibacin.streamlit.app/",
            use_container_width=True,
        )
        c2.link_button(
            "💻 Code",
            "https://github.com/hanipatel2510/titanic-eda-survival-analysis",
            use_container_width=True,
        )

# ---------- PROJECTS (row 2: Power BI + Excel) ----------
from pathlib import Path

_HERE = Path(__file__).parent


def show_image(filename):
    """Show an image from the app folder. If the file is missing, skip quietly."""
    path = _HERE / filename
    if not path.exists():
        return
    for opts in ({"width": "stretch"}, {"use_container_width": True}, {}):
        try:
            st.image(str(path), **opts)
            return
        except TypeError:
            continue


st.markdown(
    """
    <style>
    .kpi-row {display: grid; grid-template-columns: repeat(3, 1fr); gap: .6rem; margin: .6rem 0 .8rem 0;}
    .kpi {background: #f5f3ff; border-radius: 12px; padding: .6rem .4rem; text-align: center;}
    .kpi b {display: block; font-size: 1.15rem; color: #4f46e5;}
    .kpi span {font-size: .72rem; color: #6b7280;}
    </style>
    """,
    unsafe_allow_html=True,
)

p3, p4 = st.columns(2)
with p3:
    with st.container(border=True):
        st.markdown("### 📊 Superstore Sales Dashboard")
        st.markdown(
            '<span class="tag">Power BI</span><span class="tag">KPI Cards</span>'
            '<span class="tag">Slicers</span><span class="tag">Dashboard Design</span>',
            unsafe_allow_html=True,
        )
        st.write(
            "An interactive Power BI report on the Superstore dataset, "
            "built to explore sales, profit and orders across regions and categories."
        )
        st.markdown(
            """
            <div class="kpi-row">
                <div class="kpi"><b>1.50M</b><span>Total sales</span></div>
                <div class="kpi"><b>178.57K</b><span>Total profit</span></div>
                <div class="kpi"><b>25K</b><span>Total quantity</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            "- 3-page report: Home, Dashboard and Order Details\n"
            "- 4 KPI cards: sales, profit, quantity and average discount\n"
            "- Charts for sales by product category and regional profit\n"
            "- Region and Category slicers for interactive filtering"
        )
        show_image("powerbi_dashboard.png")
with p4:
    with st.container(border=True):
        st.markdown("### 🛒 E-Commerce Analytics")
        st.markdown(
            '<span class="tag">Excel</span><span class="tag">Formulas</span>'
            '<span class="tag">Pivot Tables</span><span class="tag">What-If</span>',
            unsafe_allow_html=True,
        )
        st.write(
            "An end-to-end Excel project on 40,000 e-commerce orders, "
            "from data cleaning to an interactive dashboard."
        )
        st.markdown(
            """
            <div class="kpi-row">
                <div class="kpi"><b>40,000</b><span>Orders analysed</span></div>
                <div class="kpi"><b>₹83.6 Cr</b><span>Total revenue</span></div>
                <div class="kpi"><b>27%</b><span>Profit margin</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            "- Cleaned raw data: text, dates and null values\n"
            "- Formula-driven KPIs, SUMIFS and lookup engine\n"
            "- Pivot tables and charts by region and product\n"
            "- What-If scenarios and revenue forecast"
        )
        show_image("excel_dashboard.png")

# ---------- CONTACT ----------
st.markdown('<div class="section-title">📬 Let\'s Connect</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-sub">Open to learning, internships and collaboration</div>',
    unsafe_allow_html=True,
)
m1, m2, m3 = st.columns(3)
with m1:
    with st.container(border=True):
        st.markdown("#### 📧 Email")
        st.write(EMAIL)
        st.link_button("Send Email", f"mailto:{EMAIL}", use_container_width=True)
with m2:
    with st.container(border=True):
        st.markdown("#### 🔗 LinkedIn")
        st.write("Let's connect professionally")
        st.link_button("Open LinkedIn", LINKEDIN, use_container_width=True)
with m3:
    with st.container(border=True):
        st.markdown("#### 💻 GitHub")
        st.write("See my code and projects")
        st.link_button("Open GitHub", GITHUB, use_container_width=True)

# ---------- FOOTER ----------
st.markdown(
    '<div class="footer">Designed & built by Hanee Patel using Streamlit ❤️</div>',
    unsafe_allow_html=True,
)
