import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import time

st.set_page_config(
    page_title="MindScope AI",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>

#MainMenu{visibility:hidden;}
footer{visibility:hidden;}
header{visibility:hidden;}

.stApp{
background:#0A0F1C;
color:white;
}

.hero{
padding:40px;
border-radius:30px;
background:linear-gradient(
135deg,
#8B5CF6,
#06B6D4
);
box-shadow:0 0 50px rgba(139,92,246,.35);
margin-bottom:25px;
}

.section-title{
font-size:28px;
font-weight:700;
color:white;
margin-bottom:15px;
}

.metric-card{
background:#111827;
padding:20px;
border-radius:20px;
border:1px solid #1F2937;
}

.result-card{
background:#111827;
padding:25px;
border-radius:25px;
border:1px solid #1F2937;
box-shadow:0px 0px 30px rgba(139,92,246,.15);
}

.stButton > button{
background:linear-gradient(
135deg,
#8B5CF6,
#06B6D4
);
color:white;
border:none;
border-radius:15px;
height:55px;
font-weight:bold;
width:100%;
}

.stButton > button:hover{
transform:translateY(-3px);
}

</style>
""", unsafe_allow_html


with tab1:

    socializing = st.slider(
        "I enjoy meeting new people",
        1,10,5
    )

    communication = st.slider(
        "I communicate confidently",
        1,10,5
    )

    empathy = st.slider(
        "I understand others well",
        1,10,5
    )

    teamwork = st.slider(
        "I enjoy teamwork",
        1,10,5
    )

with tab2:

    reading = st.slider(
        "I enjoy learning",
        1,10,5
    )

    creativity = st.slider(
        "I create new ideas",
        1,10,5
    )

    adaptability = st.slider(
        "I adapt easily",
        1,10,5
    )

    stress = st.slider(
        "I stay calm under pressure",
        1,10,5
    )

with tab3:

    leadership = st.slider(
        "I lead others confidently",
        1,10,5
    )

    confidence = st.slider(
        "I trust my decisions",
        1,10,5
    )

    decision = st.slider(
        "I make difficult decisions",
        1,10,5
    )

    risk = st.slider(
        "I take calculated risks",
        1,10,5
    )

with tab4:

    exercise = st.slider(
        "I maintain healthy habits",
        1,10,5
    )

    planning = st.slider(
        "I plan tasks carefully",
        1,10,5
    )

    goal = st.slider(
        "I set long-term goals",
        1,10,5
    )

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
    (traits_score/150)*100
)

st.progress(completion)

st.write(
    f"Assessment Completion: {completion}%"
)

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

        time.sleep(0.5)

    leadership_score = leadership * 10
    creativity_score = creativity * 10
    confidence_score = confidence * 10
    communication_score = communication * 10
    empathy_score = empathy * 10
    discipline_score = planning * 10
    teamwork_score = teamwork * 10

    metrics = {

        "Leadership": leadership_score,
        "Creativity": creativity_score,
        "Confidence": confidence_score,
        "Communication": communication_score,
        "Empathy": empathy_score,
        "Discipline": discipline_score,
        "Teamwork": teamwork_score

    }

    avg = int(
        sum(metrics.values()) /
        len(metrics)
    )

    if avg >= 85:
        personality = "Visionary Leader"

    elif avg >= 75:
        personality = "Strategic Thinker"

    elif avg >= 65:
        personality = "Creative Innovator"

    else:
        personality = "Balanced Explorer"

    st.markdown(
    f"""
    <div class='result-card'>
    <h1>🎯 {personality}</h1>
    <h3>AI Confidence Score: {avg}%</h3>
    </div>
    """,
    unsafe_allow_html=True
    )

    st.write("")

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

    st.subheader("📊 Personality Radar")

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

    st.subheader("🎯 Career Match Analysis")

    career_df = pd.DataFrame({

        "Career":[

            "Data Scientist",
            "Software Engineer",
            "Business Analyst",
            "Product Manager",
            "Project Manager"

        ],

        "Match":[

            92,
            90,
            88,
            84,
            82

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
        font_color="white"
    )

    st.plotly_chart(
        career_fig,
        use_container_width=True
    )

    st.subheader("🤖 AI Confidence Meter")

    gauge = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=avg,
            title={"text":"Personality Confidence"},
            gauge={
                "axis":{"range":[0,100]},
                "bar":{"color":"#8B5CF6"}
            }
        )
    )

    st.plotly_chart(
        gauge,
        use_container_width=True
    )

    colA,colB = st.columns(2)

    with colA:

        st.subheader("✅ Strengths")

        for name,val in metrics.items():

            if val >= 80:
                st.success(name)

    with colB:

        st.subheader("⚠ Areas To Improve")

        for name,val in metrics.items():

            if val < 70:
                st.warning(name)

    st.subheader("🚀 Growth Roadmap")

    st.success("Month 1 ➜ Improve Communication")
    st.success("Month 2 ➜ Build Leadership Presence")
    st.success("Month 3 ➜ Strategic Thinking Exercises")
    st.success("Month 4 ➜ Career Skill Development")

    report = pd.DataFrame({
        "Trait": list(metrics.keys()),
        "Score": list(metrics.values())
    })

    st.download_button(
        "📄 Download Personality Report",
        report.to_csv(index=False),
        file_name="mindscope_report.csv",
        mime="text/csv"
    )

    st.success(
        "✅ Personality DNA Successfully Generated"
    )