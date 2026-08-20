import streamlit as st
import pandas as pd
from ai_engine import LearningPathEngine

# Page Layout Configuration
st.set_page_config(
    page_title="PathFinder AI - Learning Path Recommender",
    page_icon="🎓",
    layout="wide"
)

# Initialize Engine & Session State
engine = LearningPathEngine()

if "profile_created" not in st.session_state:
    st.session_state.profile_created = False
if "user_profile" not in st.session_state:
    st.session_state.user_profile = {}
if "roadmap" not in st.session_state:
    st.session_state.roadmap = {}

# Sidebar Navigation
st.sidebar.title("🚀 PathFinder AI")
st.sidebar.markdown("---")
nav = st.sidebar.radio("Navigation Menu", [
    "💬 Onboarding & Chat AI", 
    "📊 Learning Dashboard", 
    "🗺️ Adaptive Roadmap", 
    "🔍 Explainable AI (XAI)"
])

# 1. Onboarding & Chat Interface
if nav == "💬 Onboarding & Chat AI":
    st.title("💬 AI-Powered Learner Profiling & Goal Setting")
    st.write("Interact with our conversational onboarding agent to tailor your custom learning journey.")
    
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Full Name", "Alex Turner")
        experience = st.selectbox("Current Experience Level", ["Beginner", "Intermediate", "Advanced"])
    with col2:
        goal = st.text_input("Target Career Goal", "AI/ML Engineer")
        weekly_hours = st.slider("Available Study Hours per Week", 5, 40, 15)
        
    interests = st.multiselect("Areas of Interest", ["Natural Language Processing", "Computer Vision", "Web Development", "Data Science"], ["Computer Vision"])

    if st.button("Generate Personalized Path 🚀", type="primary"):
        st.session_state.user_profile = {
            "name": name,
            "experience": experience,
            "goal": goal,
            "weekly_hours": weekly_hours,
            "interests": interests
        }
        st.session_state.roadmap = engine.analyze_profile_and_generate_path(goal, experience, interests)
        st.session_state.profile_created = True
        st.success("🎉 Your customized learning path has been successfully generated! Navigate to the Dashboard or Roadmap tab.")

# 2. Learning Dashboard
elif nav == "📊 Learning Dashboard":
    st.title("📊 Personalized Learning Dashboard")
    
    if not st.session_state.profile_created:
        st.warning("⚠️ Please complete the Onboarding & Goal Setting step first!")
    else:
        profile = st.session_state.user_profile
        roadmap = st.session_state.roadmap
        
        st.subheader(f"Welcome back, {profile.get('name')}! 👋")
        
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Target Role", roadmap.get("target_role"))
        col2.metric("Estimated Duration", roadmap.get("estimated_duration"))
        col3.metric("Weekly Commitment", f"{profile.get('weekly_hours')} hrs/wk")
        col4.metric("Skill Match Score", "94%")
        
        st.markdown("---")
        st.subheader("📈 Skill Proficiency Analysis")
        chart_data = pd.DataFrame({
            "Skill Domain": ["Python", "Machine Learning", "Mathematics", "Deep Learning", "MLOps"],
            "Current Level (%)": [75, 40, 55, 30, 20]
        }).set_index("Skill Domain")
        st.bar_chart(chart_data)

# 3. Adaptive Roadmap
elif nav == "🗺️ Adaptive Roadmap":
    st.title("🗺️ Interactive & Adaptive Milestone Roadmap")
    
    if not st.session_state.profile_created:
        st.warning("⚠️ Please complete the Onboarding step first!")
    else:
        st.write("Here is your step-by-step path structured dynamically based on your profile.")
        
        # Adaptive adjustment check
        status = st.selectbox("Simulate Learner Progress Status:", ["On Track (Normal Progression)", "Struggling with Concepts (Trigger Adaptation)"])
        if "Struggling" in status:
            st.session_state.roadmap = engine.dynamic_adaptive_adjustment(st.session_state.roadmap, status)
            st.info("🔄 AI Engine detected friction and dynamically adjusted your path with a remedial refresher milestone!")

        milestones = st.session_state.roadmap.get("milestones", [])
        for m in milestones:
            with st.expander(f"Milestone {m['id']}: {m['title']} (Duration: {m['duration']})"):
                st.write(f"**Recommended Courses:** {', '.join(m['courses'])}")
                st.write(f"**Hands-on Projects:** {', '.join(m['projects'])}")
                st.write(f"**Learning Resources:** {', '.join(m['resources'])}")
                if st.button(f"Mark Milestone {m['id']} as Complete ✅", key=f"btn_{m['id']}"):
                    st.balloons()
                    st.success(f"Great job completing Milestone {m['id']}!")

# 4. Explainable AI (XAI) Assistant
elif nav == "🔍 Explainable AI (XAI)":
    st.title("🔍 Explainable AI (XAI) Transparency Insights")
    st.write("Understand *why* our recommendation algorithm chose specific paths and milestones for your unique career trajectory.")
    
    if not st.session_state.profile_created:
        st.warning("⚠️ Please complete the Onboarding step first to view personalized XAI insights.")
    else:
        milestones = st.session_state.roadmap.get("milestones", [])
        selected_milestone = st.selectbox("Select a Milestone to inspect explanation:", [m['title'] for m in milestones])
        
        if st.button("Generate XAI Explanation"):
            explanation = engine.explain_recommendation(selected_milestone, st.session_state.user_profile)
            st.info(explanation)
            st.markdown("""
            **Key Factors Evaluated by AI Model:**
            * Historical success rates of learners with similar background.
            * Industry skill demand weights for target role.
            * Time availability constraints vs course volume.
            """)