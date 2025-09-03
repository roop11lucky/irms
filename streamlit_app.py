
import streamlit as st
from views import dashboard, project_form, recommendation, candidate_search, alerts_view

st.set_page_config(page_title="IRMS - Internal Resource Management", layout="wide")

st.sidebar.title("📊 IRMS Navigation")
page = st.sidebar.radio("Go to", ["Dashboard", "Add Project", "Recommendations", "Candidate Search", "Alerts"])

if page == "Dashboard":
    dashboard.show()
elif page == "Add Project":
    project_form.show()
elif page == "Recommendations":
    recommendation.show()
elif page == "Candidate Search":
    candidate_search.show()
elif page == "Alerts":
    alerts_view.show()
