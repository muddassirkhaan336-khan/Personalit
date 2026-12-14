import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import time

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="MindScope AI",
    page_icon="🧠",
    layout="wide"
)

# ==================================================
# HELPER FUNCTIONS
# ==================================================

def score_label(score):

    if score <= 2:
        return "Very Low"

    elif score <= 4:
        return "Low"

    elif score == 5:
        return "Average"

    elif score <= 7:
        return "Good"

    elif score <= 9:
        return "High"

    else:
        return "Exceptional"


def score_badge(score):

    if score <= 2:
        color = "#EF4444"

    elif score <= 4:
        color = "#F97316"

    elif score == 5:
        color = "#EAB308"

    elif score <= 7:
        color = "#06B6D4"

    elif score <= 9:
        color = "#3B82F6"

    else:
        color = "#22C55E"

    return f"""
    <div style="
    background:rgba(255,255,255,0.07);
    backdrop-filter:blur(12px);
    border:1px solid rgba(255,255,255,0.1);
    border-left:4px solid {color};
    padding:10px;
    border-radius:15px;
    color:white;
    font-weight:600;
    margin-bottom:12px;
    ">
    ⭐ {score}/10 • {score_label(score)}
    </div>
    """


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

#MainMenu{
visibility:hidden;
}

footer{
visibility:hidden;
}

header{
visibility:hidden;
}

/* Main App */

.stApp{
background:#0A0F1C;
color:white;
}

/* Hero */

.hero{

padding:40px;

border-radius:30px;

background:
linear-gradient(
135deg,
#8B5CF6,
#06B6D4
);

box-shadow:
0px 0px 40px rgba(
139,
92,
246,
0.30
);

margin-bottom:25px;
}

/* Section Title */

.section-title{

font-size:28px;
font-weight:800;

padding-left:15px;

border-left:5px solid #8B5CF6;

margin-top:15px;
margin-bottom:15px;
}

/* Cards */

.result-card{

background:#111827;

padding:25px;

border-radius:25px;

border:1px solid #1F2937;

box-shadow:
0px 0px 25px rgba(
139,
92,
246,
0.18
);

}

/* Buttons */

.stButton > button{

width:100%;

height:60px;

border-radius:15px;

border:none;

font-weight:700;

background:
linear-gradient(
135deg,
#8B5CF6,
#06B6D4
);

color:white;
}

/* Progress */

.stProgress > div > div > div > div{

background:
linear-gradient(
90deg,
#8B5CF6,
#06B6D4
);
}

/* Slider */

.stSlider > div > div > div > div{
background:
linear-gradient(
90deg,
#8B5CF6,
#06B6D4
);
}

/* Tabs */

.stTabs [data-baseweb="tab"]{
font-size:16px;
font-weight:600;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# HERO
# ==================================================

st.markdown("""
<div class='hero'>

<h1>
🧠 MindScope AI
</h1>

<h3>
AI Personality Intelligence Platform
</h3>

<p>
Discover personality traits,
leadership potential,
behaviour patterns,
career alignment,
and personal growth opportunities.
</p>

</div>
""", unsafe_allow_html=True)

# ==================================================
# HEADER
# ==================================================

st.markdown(
"""
<div class='section-title'>
📝 Personality Assessment
</div>
""",
unsafe_allow_html=True
)

# ==================================================
# TABS
# ==================================================

tab1, tab2, tab3, tab4 = st.tabs([
    "👥 Social Intelligence",
    "🧠 Personality Core",
    "🚀 Leadership",
    "🎯 Growth & Goals"
])



# ==================================================
# SOCIAL INTELLIGENCE
# ==================================================

with tab1:

    socializing = st.slider(
        "👥 I enjoy meeting new people",
        1, 10, 5
    )

    st.markdown(
        score_badge(socializing),
        unsafe_allow_html=True
    )

    communication = st.slider(
        "🗣️ I communicate confidently",
        1, 10, 5
    )

    st.markdown(
        score_badge(communication),
        unsafe_allow_html=True
    )

    empathy = st.slider(
        "❤️ I understand others well",
        1, 10, 5
    )

    st.markdown(
        score_badge(empathy),
        unsafe_allow_html=True
    )

    teamwork = st.slider(
        "🤝 I enjoy teamwork",
        1, 10, 5
    )

    st.markdown(
        score_badge(teamwork),
        unsafe_allow_html=True
    )

# ==================================================
# PERSONALITY CORE
# ==================================================

with tab2:

    reading = st.slider(
        "📚 I enjoy learning new things",
        1, 10, 5
    )

    st.markdown(
        score_badge(reading),
        unsafe_allow_html=True
    )

    creativity = st.slider(
        "🎨 I create new ideas",
        1, 10, 5
    )

    st.markdown(
        score_badge(creativity),
        unsafe_allow_html=True
    )

    adaptability = st.slider(
        "🔄 I adapt easily to change",
        1, 10, 5
    )

    st.markdown(
        score_badge(adaptability),
        unsafe_allow_html=True
    )

    stress = st.slider(
        "🧘 I stay calm under pressure",
        1, 10, 5
    )

    st.markdown(
        score_badge(stress),
        unsafe_allow_html=True
    )

# ==================================================
# LEADERSHIP
# ==================================================

with tab3:

    leadership = st.slider(
        "👑 I lead others confidently",
        1, 10, 5
    )

    st.markdown(
        score_badge(leadership),
        unsafe_allow_html=True
    )

    confidence = st.slider(
        "💪 I trust my decisions",
        1, 10, 5
    )

    st.markdown(
        score_badge(confidence),
        unsafe_allow_html=True
    )

    decision = st.slider(
        "🎯 I make difficult decisions",
        1, 10, 5
    )

    st.markdown(
        score_badge(decision),
        unsafe_allow_html=True
    )

    risk = st.slider(
        "⚡ I take calculated risks",
        1, 10, 5
    )

    st.markdown(
        score_badge(risk),
        unsafe_allow_html=True
    )

# ==================================================
# GROWTH & GOALS
# ==================================================

with tab4:

    exercise = st.slider(
        "🏃 I maintain healthy habits",
        1, 10, 5
    )

    st.markdown(
        score_badge(exercise),
        unsafe_allow_html=True
    )

    planning = st.slider(
        "📅 I plan tasks carefully",
        1, 10, 5
    )

    st.markdown(
        score_badge(planning),
        unsafe_allow_html=True
    )

    goal = st.slider(
        "🚀 I set long-term goals",
        1, 10, 5
    )

    st.markdown(
        score_badge(goal),
        unsafe_allow_html=True
    )

# ==================================================
# COMPLETION SCORE
# ==================================================

traits_score = (

    socializing +
    communication +
    empathy +
    teamwork +

    reading +
    creativity +
    adaptability +
    stress +

    leadership +
    confidence +
    decision +
    risk +

    exercise +
    planning +
    goal

)

completion = int(
    (traits_score / 150) * 100
)

st.markdown(
"""
<div class='section-title'>
📊 Assessment Progress
</div>
""",
unsafe_allow_html=True
)

st.progress(completion)

st.success(
    f"Assessment Completion: {completion}%"
)

st.write("")



# ==================================================
# AI ANALYSIS BUTTON
# ==================================================

if st.button("🚀 GENERATE PERSONALITY DNA"):

    status = st.empty()

    progress_bar = st.progress(0)

    steps = [
        "🔍 Scanning Behaviour Patterns...",
        "🧠 Analysing Personality DNA...",
        "📊 Evaluating Leadership Traits...",
        "🤝 Measuring Social Intelligence...",
        "🎨 Calculating Creativity Index...",
        "🎯 Predicting Career Matches...",
        "📈 Building Growth Roadmap...",
        "✅ Generating Final Report..."
    ]

    for i, step in enumerate(steps):

        status.info(step)

        progress_bar.progress(
            int((i + 1) / len(steps) * 100)
        )

        time.sleep(0.4)

    # ==========================================
    # METRICS
    # ==========================================

    leadership_score = leadership * 10
    creativity_score = creativity * 10
    confidence_score = confidence * 10
    communication_score = communication * 10
    empathy_score = empathy * 10
    teamwork_score = teamwork * 10
    discipline_score = planning * 10

    metrics = {
        "Leadership": leadership_score,
        "Creativity": creativity_score,
        "Confidence": confidence_score,
        "Communication": communication_score,
        "Empathy": empathy_score,
        "Teamwork": teamwork_score,
        "Discipline": discipline_score
    }

    avg = int(
        sum(metrics.values())
        /
        len(metrics)
    )

    # ==========================================
    # PERSONALITY ENGINE
    # ==========================================

    if avg >= 90:
        personality = "Visionary Architect"

    elif avg >= 80:
        personality = "Strategic Leader"

    elif avg >= 70:
        personality = "Creative Innovator"

    elif avg >= 60:
        personality = "Balanced Explorer"

    else:
        personality = "Growth Seeker"

    # ==========================================
    # RESULT HEADER
    # ==========================================

    st.markdown(
        f"""
        <div class='result-card'>

        <h1>
        🎯 {personality}
        </h1>

        <h3>
        AI Confidence Score : {avg}%
        </h3>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    # ==========================================
    # KPI CARDS
    # ==========================================

    c1,c2,c3,c4 = st.columns(4)

    c1.metric(
        "Leadership",
        f"{leadership_score}%"
    )

    c2.metric(
        "Creativity",
        f"{creativity_score}%"
    )

    c3.metric(
        "Confidence",
        f"{confidence_score}%"
    )

    c4.metric(
        "Communication",
        f"{communication_score}%"
    )

    # ==========================================
    # RADAR CHART
    # ==========================================

    st.subheader("📊 Personality DNA Radar")

    radar = go.Figure()

    radar.add_trace(
        go.Scatterpolar(
            r=list(metrics.values()),
            theta=list(metrics.keys()),
            fill="toself",
            fillcolor="rgba(139,92,246,.4)",
            line=dict(
                color="#8B5CF6",
                width=3
            )
        )
    )

    radar.update_layout(
        paper_bgcolor="#111827",
        plot_bgcolor="#111827",
        font_color="white",
        showlegend=False,
        height=550
    )

    st.plotly_chart(
        radar,
        use_container_width=True
    )

    # ==========================================
    # CAREER MATCHES
    # ==========================================

    st.subheader("💼 Career Match Analysis")

    career_df = pd.DataFrame({

        "Career":[

            "Data Scientist",
            "Software Engineer",
            "Business Analyst",
            "Product Manager",
            "Project Manager",
            "Entrepreneur",
            "Marketing Specialist"

        ],

        "Match":[

            min(100, creativity_score + 10),
            min(100, discipline_score + 5),
            min(100, confidence_score + 8),
            min(100, leadership_score + 5),
            min(100, leadership_score + 2),
            min(100, confidence_score + 12),
            min(100, communication_score + 15)

        ]

    })

    career_fig = px.bar(
        career_df,
        x="Match",
        y="Career",
        orientation="h",
        color="Match",
        color_continuous_scale="purples"
    )

    career_fig.update_layout(
        paper_bgcolor="#111827",
        plot_bgcolor="#111827",
        font_color="white",
        height=500
    )

    st.plotly_chart(
        career_fig,
        use_container_width=True
    )

    # ==========================================
    # AI CONFIDENCE METER
    # ==========================================

    st.subheader("🤖 AI Confidence Meter")

    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=avg,
            title={
                "text":"AI Assessment Confidence"
            },
            gauge={
                "axis":{
                    "range":[0,100]
                },
                "bar":{
                    "color":"#8B5CF6"
                },
                "steps":[
                    {
                        "range":[0,50],
                        "color":"#7F1D1D"
                    },
                    {
                        "range":[50,75],
                        "color":"#92400E"
                    },
                    {
                        "range":[75,100],
                        "color":"#14532D"
                    }
                ]
            }
        )
    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )

    # ==========================================
    # STRENGTHS / IMPROVEMENTS
    # ==========================================

    col1,col2 = st.columns(2)

    with col1:

        st.subheader("✅ Key Strengths")

        for name,val in metrics.items():

            if val >= 80:
                st.success(name)

    with col2:

        st.subheader("⚠ Growth Areas")

        for name,val in metrics.items():

            if val < 70:
                st.warning(name)

    # ==========================================
    # ROADMAP
    # ==========================================

    st.subheader("🚀 Personal Growth Roadmap")

    st.success("Month 1 → Improve Communication Skills")
    st.success("Month 2 → Leadership Practice")
    st.success("Month 3 → Strategic Thinking Exercises")
    st.success("Month 4 → Build Career-Specific Skills")

    # ==========================================
    # INSIGHTS
    # ==========================================

    st.subheader("🧠 AI Insights")

    st.info(f"""
Personality Type: {personality}

Overall Assessment Score: {avg}%

This personality profile indicates a strong potential for
leadership, learning, personal growth and future career development.

Focus on your strongest traits while continuously improving weaker areas.
""")

    # ==========================================
    # REPORT DOWNLOAD
    # ==========================================

    report_df = pd.DataFrame({

        "Trait": list(metrics.keys()),
        "Score": list(metrics.values())

    })

    st.download_button(
        "📄 Download Personality Report",
        report_df.to_csv(index=False),
        file_name="mindscope_report.csv",
        mime="text/csv"
    )

    st.success(
        "✅ Personality DNA Successfully Generated"
    )

# ==================================================

















# ==================================================
# HOW TO USE
# ==================================================
# HOW TO USE
# ==================================================

st.markdown("---")

with st.expander("📖 How To Use MindScope AI"):

    st.subheader("Step 1")
    st.write(
        "Move each slider according to your personality, habits and behaviour."
    )

    st.subheader("Step 2")
    st.write("Complete all assessment sections:")

    st.markdown("""
    - 👥 Social Intelligence
    - 🧠 Personality Core
    - 🚀 Leadership
    - 🎯 Growth & Goals
    """)

    st.subheader("Step 3")
    st.write(
        "Click **🚀 GENERATE PERSONALITY DNA**"
    )

    st.subheader("Step 4")
    st.write("View your results:")

    st.markdown("""
    - 🎯 Personality Type
    - 📊 AI Confidence Score
    - 🧬 Personality Radar Graph
    - 💼 Career Match Analysis
    - 🚀 Growth Roadmap
    """)

    st.subheader("Step 5")
    st.write(
        "Download your report using the **📄 Download Personality Report** button."
    )

    st.subheader("Score Guide")

    score_guide = pd.DataFrame({
        "Score": [
            "1-2",
            "3-4",
            "5",
            "6-7",
            "8-9",
            "10"
        ],
        "Meaning": [
            "Very Low",
            "Low",
            "Average",
            "Good",
            "High",
            "Exceptional"
        ]
    })

    st.table(score_guide)

    st.subheader("Required Libraries")

    st.code(
        """
streamlit
pandas
numpy
plotly
        """,
        language="text"
    )

    st.subheader("Run Application")

    st.code(
        "streamlit run app.py",
        language="bash"
    )