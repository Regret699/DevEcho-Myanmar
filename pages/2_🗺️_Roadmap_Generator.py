import streamlit as st

st.markdown("""
    <style>
    .stApp { background-color: #0B132B; color: #FFFFFF; }
    h1, h2, h3 { color: #FFB000 !important; }
    </style>
""", unsafe_allow_html=True)

st.title("🗺️ Personalized Career Roadmap")
st.subheader("Select your target role to generate a localized study path")

# Roadmap raw data matrix
roadmaps = {
    "Flutter Mobile Developer": [
        "Phase 1: Basic Programming Concepts (Dart Language foundations)",
        "Phase 2: UI Engineering (Stateless/Stateful widgets, Layouts, Assets)",
        "Phase 3: State Management (Provider, Bloc, or Riverpod patterns)",
        "Phase 4: Backend Integration (Working with REST APIs and Firebase data stores)"
    ],
    "React Frontend Engineer": [
        "Phase 1: Web Essentials (HTML5 semantics, modern layout systems via CSS/Tailwind)",
        "Phase 2: JavaScript Mastery (ES6 syntax, async operations, API fetching)",
        "Phase 3: React Fundamentals (Components, hooks like useState/useEffect, props)",
        "Phase 4: Production Deployment (Git version control, Vercel/Netlify cloud hosting)"
    ],
    "Backend Python Developer": [
        "Phase 1: Python Essentials (Data structures, Object-Oriented Programming principles)",
        "Phase 2: Databases & SQL (SQLite foundations, designing relational tables)",
        "Phase 3: Web Frameworks (Building backend APIs using Flask or Django)",
        "Phase 4: System Deployment (Server management, containerization essentials)"
    ]
}

selected_role = st.selectbox("🎯 Choose Your Career Goal Path:", list(roadmaps.keys()))

st.markdown("---")
st.markdown(f"### 📋 {selected_role} Milestones Checklist")
st.write("Check off items as you master them:")

# Create interactive checkboxes
compiled_plan = f"DEVECHO MYANMAR OFFICIAL STUDY PLAN\nRole: {selected_role}\n=================================\n\n"
for milestone in roadmaps[selected_role]:
    is_checked = st.checkbox(milestone)
    status = "[X]" if is_checked else "[ ]"
    compiled_plan += f"{status} {milestone}\n"

st.markdown("---")
st.subheader("📥 Offline Portability Hub")
st.write("Don't have constant internet access? Click below to save your roadmap checklist as a document so you can study offline at any time.")

# Download compiled checklist natively 
st.download_button(
    label="⬇️ Download Study Plan for Offline Use",
    data=compiled_plan,
    file_name=f"{selected_role.lower().replace(' ', '_')}_roadmap.txt",
    mime="text/plain"
)