import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except:
        st.error("Groq API Key not configured")
        st.stop()

client = Groq(api_key=api_key)

st.set_page_config(
    page_title="Study Plan Generator",
    page_icon="🎓",
    layout="wide"
)

st.markdown("""
<style>

.stApp{
background:#0e1117;
}

.main-title{
text-align:center;
font-size:48px;
font-weight:bold;
color:white;
}

.sub-title{
text-align:center;
color:#9ca3af;
margin-bottom:30px;
}

.stButton > button{
width:100%;
height:50px;
font-size:18px;
font-weight:bold;
border-radius:12px;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
'<p class="main-title">🎓 Study Plan Generator</p>',
unsafe_allow_html=True
)

st.markdown(
'<p class="sub-title">Generate Personalized Learning Roadmaps with AI</p>',
unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:

    goal = st.text_input(
        "Learning Goal",
        placeholder="Learn Data Structures and Algorithms"
    )

    level = st.selectbox(
        "Current Level",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

with col2:

    hours = st.selectbox(
        "Hours Per Day",
        ["1","2","3","4","5","6"]
    )

    duration = st.selectbox(
        "Duration (Days)",
        ["7","14","30","60","90"]
    )

study_style = st.selectbox(
    "Study Style",
    [
        "Theory First",
        "Practice First",
        "Balanced Learning",
        "Project Based"
    ]
)

if st.button("🚀 Generate Study Plan"):

    if not goal:
        st.warning("Please enter a learning goal.")
        st.stop()

    prompt = f"""
Create a personalized study plan.

Goal: {goal}
Level: {level}
Hours Per Day: {hours}
Duration: {duration}
Study Style: {study_style}

Generate:

1. Learning Roadmap
2. Weekly Milestones
3. Daily Study Plan
4. Revision Strategy
5. Final Checklist
6. Learning Tips

Make it practical and easy to follow.
"""

    with st.spinner("Generating Study Plan..."):

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role":"user",
                    "content":prompt
                }
            ],
            temperature=0.5
        )

        study_plan = response.choices[0].message.content

    st.success("Study Plan Generated Successfully")

    st.markdown(study_plan)

    st.download_button(
        "📥 Download Study Plan",
        study_plan,
        file_name="study_plan.txt",
        mime="text/plain"
    )