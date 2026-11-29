

import json
import streamlit as st
from workflow import run_edugen


st.set_page_config(
    page_title="EduGen | AI Learning Assistant",
    page_icon="🎓",
    layout="wide"
)

st.markdown("""
<style>
.main-title {
    font-size: 42px;
    font-weight: 800;
    text-align: center;
    color: #4F46E5;
}
.subtitle {
    text-align: center;
    font-size: 17px;
    color: #777;
    margin-bottom: 30px;
}
.stButton > button {
    width: 100%;
    border-radius: 10px;
    height: 45px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)


st.markdown(
    '<div class="main-title">🎓 EduGen</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Powered Educational Content Development System</div>',
    unsafe_allow_html=True
)


with st.sidebar:
    st.header("📚 Lesson Configuration")

    subject = st.text_input(
        "Subject",
        value="Computer Science"
    )

    topic = st.text_input(
        "Topic",
        value="Introduction to Python Programming"
    )

    level = st.selectbox(
        "Student Level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    duration = st.number_input(
        "Lesson Duration (minutes)",
        min_value=10,
        max_value=180,
        value=45,
        step=5
    )

    generate = st.button(
        "🚀 Generate Learning Material",
        type="primary"
    )


if generate:

    if not subject.strip() or not topic.strip():
        st.error("Please enter both subject and topic.")

    else:
        try:
            with st.spinner("EduGen agents are working together..."):

                result = run_edugen(
                    subject=subject,
                    topic=topic,
                    level=level,
                    duration=int(duration)
                )

                st.session_state["edugen_result"] = result

            st.success("Learning material generated successfully!")

        except Exception as error:
            st.error(f"Generation failed: {error}")


if "edugen_result" in st.session_state:

    result = st.session_state["edugen_result"]

    tabs = st.tabs([
        "📋 Curriculum",
        "📖 Learning Content",
        "📝 Assessment",
        "⭐ AI Review",
        "⚙️ Agent Logs"
    ])

    with tabs[0]:

        st.header("Curriculum Plan")

        curriculum = result["curriculum"]

        st.write("**Subject:**", curriculum["subject"])
        st.write("**Topic:**", curriculum["topic"])
        st.write("**Level:**", curriculum["level"])
        st.write("**Duration:**", curriculum["duration"], "minutes")

        st.subheader("Learning Objectives")

        for index, objective in enumerate(
            curriculum["learning_objectives"],
            start=1
        ):
            st.write(f"{index}. {objective}")

        st.subheader("Lesson Structure")

        st.table(curriculum["lesson_structure"])

    with tabs[1]:

        st.header("Educational Learning Content")

        for section, details in result["content"].items():

            with st.expander(section, expanded=True):
                st.markdown(details)

    with tabs[2]:

        st.header("Assessment Questions")

        for index, question in enumerate(
            result["assessment"]["questions"],
            start=1
        ):

            with st.expander(
                f"Question {index}: {question['question']}"
            ):

                for option in question["options"]:
                    st.write("•", option)

                st.markdown(
                    f"**Correct Answer:** {question['answer']}"
                )

                st.markdown(
                    f"**Explanation:** {question['explanation']}"
                )

    with tabs[3]:

        st.header("AI Quality Review")

        review = result["review"]

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Quality Score",
                f"{review['score']}/100"
            )

        with col2:
            st.metric(
                "Review Status",
                review["status"]
            )

        st.progress(review["score"] / 100)

        st.subheader("Strengths")

        for item in review["strengths"]:
            st.write("✅", item)

        st.subheader("Issues")

        if review["issues"]:
            for item in review["issues"]:
                st.write("⚠️", item)
        else:
            st.write("No issues reported.")

        st.subheader("Suggestions")

        for item in review["suggestions"]:
            st.write("💡", item)

        st.subheader("Overall Review")

        st.write(review["message"])

        st.caption(
            "AI review is an automated assessment. "
            "Human verification is recommended."
        )

    with tabs[4]:

        st.header("Agent Execution Logs")

        st.write(
            "Track how the four specialized agents "
            "work together during lesson generation."
        )

        st.metric(
            "Workflow Status",
            result.get("status", "Unknown")
        )

        st.metric(
            "Agents Recorded",
            len({
                log["agent"]
                for log in result.get("logs", [])
            })
        )

        for log in result.get("logs", []):

            st.markdown(
                f"**{log['agent']}** — {log['message']}"
            )

            st.caption(log["timestamp"])

            st.divider()

    st.divider()

    st.header("📥 Download Study Material")

    study_material = []

    study_material.append("EDUGEN - AI GENERATED STUDY MATERIAL")
    study_material.append("=" * 50)

    study_material.append("\nCURRICULUM")
    study_material.append(json.dumps(
        result["curriculum"],
        indent=4
    ))

    study_material.append("\nLEARNING CONTENT")

    for section, details in result["content"].items():
        study_material.append(f"\n{section}\n")
        study_material.append(details)

    study_material.append("\nASSESSMENT")

    for index, question in enumerate(
        result["assessment"]["questions"],
        start=1
    ):

        study_material.append(
            f"\nQ{index}. {question['question']}"
        )

        for option in question["options"]:
            study_material.append(f"- {option}")

        study_material.append(
            f"Answer: {question['answer']}"
        )

        study_material.append(
            f"Explanation: {question['explanation']}"
        )

    study_material.append("\nAI REVIEW")
    study_material.append(json.dumps(
        result["review"],
        indent=4
    ))

    st.download_button(
        label="⬇️ Download Complete Study Material",
        data="\n".join(study_material),
        file_name="EduGen_Study_Material.txt",
        mime="text/plain"
    )

else:

    st.subheader("Welcome to EduGen!")

    st.write(
        "Generate structured lesson plans, detailed educational "
        "content, assessments, and AI-powered quality reviews."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.info("📋 **Curriculum Planning**\n\nCreate structured lesson plans and learning objectives.")

        st.info("📖 **Content Creation**\n\nGenerate detailed educational lessons and examples.")

    with col2:
        st.info("📝 **Assessment Generation**\n\nCreate multiple-choice questions with explanations.")

        st.info("⭐ **Quality Review**\n\nEvaluate generated lessons and assessments.")
