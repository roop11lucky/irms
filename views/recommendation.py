
import streamlit as st
from core.recommender import Recommender

def show():
    st.title("🔍 Top 3 Employee Recommendations")

    project_id = st.text_input("Enter Project ID (e.g., P001)")
    
    if st.button("Get Recommendations") and project_id:
        recommender = Recommender()
        recommendations = recommender.recommend_employees(project_id)
        recommender.close()

        if recommendations:
            st.success(f"Found {len(recommendations)} match(es):")
            for r in recommendations:
                st.write(f"**{r['name']}** ({r['role']} @ {r['location']})")
                st.write(f"- Skills matched: {r['matched_skills']} → {', '.join(r['matched_skill_names'])}")
                st.write(f"- Total Experience: {round(r['total_exp'], 1)} years")
                st.write(f"- Available from: {r['available_from']}")
                st.markdown("---")
        else:
            st.warning("No matching employees found.")
