import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def get_job_matches(extracted_skills):
    jobs = pd.read_csv("data/job_roles.csv")

    resume_skills = set(extracted_skills)

    results = []

    for _, row in jobs.iterrows():
        required = [
            skill.strip()
            for skill in row["required_skills"].split(",")
        ]

        matched = [
            skill for skill in required
            if skill in resume_skills
        ]

        missing = [
            skill for skill in required
            if skill not in resume_skills
        ]

        coverage = (
            len(matched) / len(required) * 100
            if required else 0
        )

        results.append({
            "Job Role": row["job_role"],
            "Match Score": round(coverage, 2),
            "Matched Skills": matched,
            "Missing Skills": missing
        })

    return sorted(
        results,
        key=lambda x: x["Match Score"],
        reverse=True
    )


def calculate_text_similarity(resume_text, job_description):
    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform([
        resume_text,
        job_description
    ])

    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )[0][0]

    return round(float(similarity) * 100, 2)