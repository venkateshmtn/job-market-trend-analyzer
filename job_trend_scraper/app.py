import streamlit as st
import pandas as pd
from database.db_setup import SessionLocal, Job
from collections import Counter

st.set_page_config(page_title = "Job_Market_Dashboard", layout = "wide")

st.title("Job Market Trend Dashboard")

# Load data
session = SessionLocal()
jobs = session.query(Job).all()
session.close()

# Convert to DataFrame
data = []
for job in jobs:
    data.append({
        "Title":job.title,
        "Company":job.company,
        "Skills":job.skills,
        "Date":job.created_at
    }
    )
    
df = pd.DataFrame(data)

st.subheader("Dataset Preview")
st.dataframe(df.head(10))


# Extract skills
all_skills=[]
for skills in df["Skills"]:
    if skills:
        all_skills.extend(skills.split(","))

skill_counts = Counter(all_skills)

skill_df = pd.DataFrame(skill_counts.items(), columns=["Skill", "Count"])
skill_df = skill_df.sort_values(by="Count", ascending=False)

st.subheader("Top Skills")
st.dataframe(skill_df.head(10))

# Bar Chart
st.subheader("Skill Demand Chart")
st.bar_chart(skill_df.set_index("Skill"))

# Filter by skill
selected_skill = st.selectbox("Filter by Skill", ["All"] + list(skill_df["Skill"].unique()))

# Apply filter correctly
if selected_skill == "All":
    st.subheader("All Jobs")
    display_df = df.copy()
else:
    st.subheader(f"Jobs requiring {selected_skill}")
    display_df = df[df["Skills"].str.contains(selected_skill, na=False)].copy()

# Display data (ONLY here)
st.dataframe(display_df)


