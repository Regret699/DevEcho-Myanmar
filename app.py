import streamlit as st
from database import init_db

# Automatically spin up and seed the database on web app launch
init_db()

# Configure the browser tab layout properties
st.set_page_config(
    page_title="DevEcho Myanmar",
    page_icon="🇲🇲",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Theming via injecting UI rules safely
st.markdown("""
    <style>
    .stApp {
        background-color: #0B132B;
        color: #FFFFFF;
    }
    h1, h2, h3 {
        color: #FFB000 !important;
    }
    div.stAlert p {
        color: #0B132B !important;
    }
    </style>
""", unsafe_allow_html=True)

# Application Sidebar Configuration
st.sidebar.title("🇲🇲 DevEcho Myanmar")
st.sidebar.markdown("---")
st.sidebar.info("💡 **Tip:** Once you add files inside a folder named `pages`, they will seamlessly show up here as menu tabs automatically.")

# Main Application Dashboard Welcome Banner
st.title("🚀 Welcome to DevEcho Myanmar")
st.subheader("The Pure-Python Data Dashboard for Local IT Students")

st.markdown("""
---
### 🎯 The Goal
Navigating the local tech ecosystem as an IT student can be challenging due to fast-evolving market shifts, unpredictable electricity access, or data restrictions. 

**DevEcho** addresses these gaps using 100% Python-driven insights:
* **📊 Market Trends at a Glance:** Instantly spot exactly which backend frameworks or mobile frameworks are yielding the highest demand across localized hubs like Yangon and Mandalay.
* **🗺️ Personalized Roadmaps:** Generate custom skill matrices tailored to your chosen specialization.
* **📥 PDF Offline Portability:** Export your generated roadmap to a localized PDF, ensuring you can keep studying seamlessly even during offline down times.
""")

st.success("✅ Phase 1 Environment Loaded Successfully! The SQLite instance is running perfectly behind the scenes.")