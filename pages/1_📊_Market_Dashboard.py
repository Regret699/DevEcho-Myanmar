import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from collections import Counter

# Set up page styling
st.markdown("""
    <style>
    .stApp { background-color: #0B132B; color: #FFFFFF; }
    h1, h2, h3 { color: #FFB000 !important; }
    </style>
""", unsafe_allow_html=True)

st.title("📊 Myanmar IT Job Market Insights")
st.subheader("Real-time data tracking for Yangon, Mandalay, and Remote tech roles")

# Connect to the database created in Phase 1
conn = sqlite3.connect("devecho.db")
df = pd.read_sql_query("SELECT * FROM jobs", conn)
conn.close()

# Top row metrics
total_jobs = len(df)
st.metric(label="Total Tracked Local Jobs", value=total_jobs)

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🔥 Top Demanded Skills")
    # Split the skills strings and count frequencies
    all_skills = []
    for skills_str in df['skills_required']:
        all_skills.extend([s.strip() for s in skills_str.split(',')])
    
    skill_counts = Counter(all_skills)
    skill_df = pd.DataFrame(skill_counts.items(), columns=['Skill', 'Demand Level']).sort_values(by='Demand Level', ascending=False)
    
    # Render interactive chart
    fig_skills = px.bar(skill_df, x='Demand Level', y='Skill', orientation='h', color='Demand Level',
                        color_continuous_scale=['#FFB000', '#00B4D8'])
    fig_skills.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', font_color="#FFF")
    st.plotly_chart(fig_skills, use_container_width=True)

with col2:
    st.subheader("📍 Job Hub Locations")
    location_counts = df['location'].value_counts().reset_index()
    location_counts.columns = ['Location', 'Jobs Available']
    
    # Render interactive pie chart
    fig_loc = px.pie(location_counts, values='Jobs Available', names='Location', hole=0.4,
                     color_discrete_sequence=['#FFB000', '#00B4D8', '#90E0EF'])
    fig_loc.update_layout(paper_bgcolor='rgba(0,0,0,0)', font_color="#FFF")
    st.plotly_chart(fig_loc, use_container_width=True)

st.markdown("---")
st.subheader("🔍 Explore Available Roles")
st.dataframe(df)