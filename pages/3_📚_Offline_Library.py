import streamlit as st

st.markdown("""
    <style>
    .stApp { background-color: #0B132B; color: #FFFFFF; }
    h1, h2, h3 { color: #FFB000 !important; }
    </style>
""", unsafe_allow_html=True)

st.title("📚 Local Resource Manager & Utility Hub")

tab1, tab2 = st.tabs(["📂 Download Tracker", "🔤 Myanmar Font Verification"])

with tab1:
    st.subheader("Track Saved Offline Tutorial Materials")
    st.write("Keep a running log of videos and PDFs downloaded to your local hard drives:")
    
    # Form input layout
    with st.form("resource_form", clear_on_submit=True):
        res_name = st.text_input("Resource / Tutorial Title:")
        res_type = st.selectbox("Category Type:", ["PDF Document", "Video Lecture", "Code Project Zip"])
        submitted = st.form_submit_button("Log to Library")
        
        if submitted and res_name:
            st.success(f"Successfully logged '{res_name}' to your local study session index tracker!")

with tab2:
    st.subheader("Smart Script Alignment Tool")
    st.write("Ensure your text encoding renders correctly between varied document structures:")
    
    user_text = st.text_area("Type or paste local strings to test layout rendering outputs:")
    if user_text:
        st.info("🔄 Processing Normalization Visual Outputs:")
        st.markdown(f"**Render Output:** {user_text}")