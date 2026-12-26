import pandas as pd
import streamlit as st

from resume_parser import extract_resume_text
from text_cleaner import clean_text
from skill_extractor import extract_skills
from job_matcher import (
    get_job_matches,
    calculate_text_similarity
)
from roadmap_generator import generate_roadmap
from gemini_analyzer import analyze_with_gemini


st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("AI Resume Analyzer & Job Recommendation System")

st.write(
    "Upload your resume to discover matching job roles, "
    "missing skills, and personalized learning recommendations."
)

st.info(
    "Match scores are educational estimates, "
    "not hiring predictions."
)

uploaded_file = st.file_uploader(
    "Upload your resume",
    type=["pdf", "docx"]
)

jobs_df = pd.read_csv("data/job_roles.csv")

target_role = st.selectbox(
    "Select your target job role",
    jobs_df["job_role"].tolist()
)

if uploaded_file is not None:

    st.success(f"Uploaded: {uploaded_file.name}")

    try:
        resume_text = extract_resume_text(uploaded_file)

        if not resume_text.strip():
            st.error(
                "No readable text was found. "
                "Try a text-based PDF or DOCX file."
            )
            st.stop()

        cleaned_text = clean_text(resume_text)

        extracted_skills = extract_skills(cleaned_text)

        st.subheader("Extracted Skills")

        if extracted_skills:
            st.write(", ".join(extracted_skills))
        else:
            st.warning("No skills were detected.")

        results = get_job_matches(extracted_skills)

        st.subheader("Top 3 Recommended Job Roles")

        for result in results[:3]:
            st.write(
                f"**{result['Job Role']}**: "
                f"{result['Match Score']}% skill coverage"
            )

        chart_data = pd.DataFrame([
            {
                "Job Role": result["Job Role"],
                "Skill Coverage": result["Match Score"]
            }
            for result in results
        ])

        st.subheader("Job Match Chart")

        st.bar_chart(
            chart_data.set_index("Job Role")
        )

        selected_result = next(
            result
            for result in results
            if result["Job Role"] == target_role
        )

        st.subheader("Target Role Analysis")

        st.metric(
            "Required Skill Coverage",
            f"{selected_result['Match Score']}%"
        )

        st.write("**Matched Skills:**")

        st.write(
            selected_result["Matched Skills"]
            or "No matching skills detected."
        )

        st.write("**Missing Skills:**")

        st.write(
            selected_result["Missing Skills"]
            or "All listed required skills were detected."
        )

        job_row = jobs_df[
            jobs_df["job_role"] == target_role
        ].iloc[0]

        job_description = job_row["required_skills"]

        similarity = calculate_text_similarity(
            " ".join(extracted_skills) or "no detected skills",
            job_description
        )

        st.metric(
            "TF-IDF Text Similarity",
            f"{similarity}%"
        )

        st.subheader("Basic Learning Roadmap")

        roadmap = generate_roadmap(
            selected_result["Missing Skills"]
        )

        if roadmap:
            st.dataframe(
                pd.DataFrame(roadmap),
                hide_index=True
            )
        else:
            st.success(
                "No missing skills from the selected role list."
            )

        st.subheader("Gemini AI Career Guidance")

        if st.button("Generate AI Feedback"):

            with st.spinner("Analyzing skills with Gemini..."):

                try:
                    feedback = analyze_with_gemini(
                        extracted_skills,
                        target_role,
                        selected_result["Matched Skills"],
                        selected_result["Missing Skills"]
                    )

                    st.session_state["feedback"] = feedback

                except Exception as error:
                    st.error(
                        f"Gemini request failed: {error}"
                    )

        if "feedback" in st.session_state:

            st.markdown(st.session_state["feedback"])

        report = f"""
AI RESUME ANALYSIS REPORT

Target Role: {target_role}

Detected Skills:
{", ".join(extracted_skills)}

Skill Coverage:
{selected_result["Match Score"]}%

TF-IDF Text Similarity:
{similarity}%

Matched Skills:
{", ".join(selected_result["Matched Skills"])}

Missing Skills:
{", ".join(selected_result["Missing Skills"])}

Learning Roadmap:
{roadmap}

Gemini Feedback:
{st.session_state.get("feedback", "Not generated")}

Note: Scores are educational estimates.
"""

        st.download_button(
            label="Download Analysis Report",
            data=report,
            file_name="resume_analysis_report.txt",
            mime="text/plain"
        )

    except Exception as error:
        st.error(f"Resume analysis failed: {error}")

else:
    st.info("Upload a resume to begin.")