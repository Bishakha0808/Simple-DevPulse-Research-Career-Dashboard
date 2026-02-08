import streamlit as st
import pandas as pd
from datetime import datetime

# Page Config - MUST be first
st.set_page_config(page_title="Research & Internship Pulse", layout="wide")

# Initialize session state
if 'applications' not in st.session_state:
    st.session_state.applications = [
        {
            "Program": "IIT Bombay SRFP",
            "Role": "Research Intern",
            "Status": "Submitted",
            "Deadline": "2026-03-15"
        },
        {
            "Program": "TATA Challenge",
            "Role": "SDE Intern",
            "Status": "Shortlisted",
            "Deadline": "Completed"
        },
        {
            "Program": "StratQuest Hackathon",
            "Role": "ML Engineer",
            "Status": "Winner (3rd)",
            "Deadline": "Completed"
        }
    ]

if 'research_notes' not in st.session_state:
    st.session_state.research_notes = []

# --- SIDEBAR ---
st.sidebar.header("📝 New Application")

with st.sidebar.form("app_form", clear_on_submit=True):
    company = st.text_input("Institution / Program", placeholder="e.g. IIT Kharagpur")
    role = st.selectbox("Role", ["Research Intern", "SDE Intern", "ML Engineer"])
    status = st.selectbox("Current Status", ["Draft", "Submitted", "Interview", "Accepted", "Rejected"])
    deadline = st.date_input("Deadline", datetime.now())
    submit_btn = st.form_submit_button("Add to Tracker")

if submit_btn and company:
    new_app = {
        "Program": company,
        "Role": role,
        "Status": status,
        "Deadline": deadline.strftime("%Y-%m-%d")
    }
    st.session_state.applications.append(new_app)
    st.sidebar.success(f"Added {company}!")

# --- MAIN CONTENT ---
st.title("🚀 DevPulse: Research & Career Dashboard")
st.caption("Tracking CSE Semester 6 Goals | KIIT Deemed to be University")

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📌 Application Tracker")
    
    # Convert to DataFrame and display
    df = pd.DataFrame(st.session_state.applications)
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    st.divider()
    
    st.subheader("🧠 Research Lab: Sepsis Prediction")
    st.info("Project: Multimodal Early Sepsis Prediction via Temporal Alignment of Clinical Notes")
    
    research_notes = st.text_area("Daily Research Log", height=150, 
                                   placeholder="What did you work on today?")
    
    if st.button("Save Research Notes"):
        if research_notes:
            note_entry = {
                "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "content": research_notes
            }
            st.session_state.research_notes.append(note_entry)
            st.success("Notes saved!")
        else:
            st.warning("Please write something first!")
    
    # Show recent notes
    if st.session_state.research_notes:
        st.divider()
        st.write("**Recent Research Logs:**")
        for note in reversed(st.session_state.research_notes[-3:]):
            with st.expander(f"📅 {note['date']}"):
                st.write(note['content'])

with col2:
    st.subheader("📊 Progress Metrics")
    
    st.write("**Profile Completion**")
    st.progress(0.75)
    st.caption("75% Complete")
    
    st.write("**Semester 6 Workload**")
    st.progress(0.40)
    st.caption("40% Complete")
    
    st.divider()
    
    st.write("**Quick Stats**")
    total = len(st.session_state.applications)
    st.metric("Total Applications", total)
    
    # Count by status
    status_counts = df['Status'].value_counts().to_dict()
    for status, count in status_counts.items():
        st.write(f"• {status}: {count}")
    
    st.divider()
    
    st.write("**Quick Links**")
    st.link_button("Open GitHub", "https://github.com")
    st.link_button("LinkedIn", "https://linkedin.com")

# Footer
st.divider()
st.caption("💡 Tip: Use the sidebar to add new applications. Data persists during your session!")
