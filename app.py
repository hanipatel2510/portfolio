import streamlit as st

st.set_page_config(page_title="Hanee Patel | Portfolio", page_icon="💼", layout="wide")

# ---------- Sidebar ----------
st.sidebar.title("📌 Navigation")
page = st.sidebar.radio("Go to", ["Home", "About & Skills", "Projects", "Contact"])
st.sidebar.markdown("---")
st.sidebar.markdown("[🔗 LinkedIn](https://www.linkedin.com/in/hanee-patel-3a5957362/)")
st.sidebar.markdown("[💻 GitHub](https://github.com/hanipatel2510)")

# ---------- HOME ----------
if page == "Home":
    st.title("Hi, I'm Hanee Patel 👋")
    st.subheader("Aspiring Data Analyst | Python • Excel • Power BI • SQL")
    st.write(
        "I enjoy turning raw data into meaningful insights and building "
        "clear, interactive dashboards. This portfolio showcases my projects and skills."
    )
    st.info("👈 Use the sidebar to explore my projects and skills.")

# ---------- ABOUT & SKILLS ----------
elif page == "About & Skills":
    st.header("About Me")
    st.write(
        "I am learning data analytics and building hands-on projects "
        "using real-world datasets with Python, Excel, Power BI and Streamlit."
    )

    st.header("Skills")
    skills = {"Python": 70, "Excel": 85, "Power BI": 75, "SQL": 65, "Streamlit": 70}
    for skill, level in skills.items():
        st.write(f"**{skill}**")
        st.progress(level)

# ---------- PROJECTS ----------
elif page == "Projects":
    st.header("My Projects")

    st.subheader("📚 Bookstore Project")
    st.write("A Streamlit web app that displays and explores bookstore data.")
    st.link_button("🚀 Live App", "https://bookstore-project-bcts7jkbqzamvshs3vnhye.streamlit.app/")
    st.link_button("💻 Code", "https://github.com/hanipatel2510/bookstore-project")

    st.divider()

    st.subheader("🚢 Titanic EDA - Survival Analysis")
    st.write("Exploratory data analysis of the Titanic dataset to understand the factors that affected survival.")
    st.link_button("🚀 Live App", "https://titanic-eda-survival-analysis-wqf2e9jbckrraekuibacin.streamlit.app/")
    st.link_button("💻 Code", "https://github.com/hanipatel2510/titanic-eda-survival-analysis")

    st.divider()

    st.subheader("📊 Superstore Power BI Dashboard")
    st.write("A sales dashboard built in Power BI with KPI cards, charts and slicers.")

    st.divider()

    st.subheader("📈 Excel Data Intelligence Dashboard")
    st.write("An Excel dashboard analyzing 250 customer transactions using formulas.")

# ---------- CONTACT ----------
elif page == "Contact":
    st.header("Contact Me")
    st.write("📧 hneepatel@gmail.com")
    st.write("🔗 [LinkedIn](https://www.linkedin.com/in/hanee-patel-3a5957362/)")
    st.write("💻 [GitHub](https://github.com/hanipatel2510)")