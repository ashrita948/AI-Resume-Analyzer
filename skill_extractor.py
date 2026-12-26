import re
import pandas as pd

from text_cleaner import clean_text


def extract_skills(resume_text):
    skills_df = pd.read_csv("data/skill_dictionary.csv")

    cleaned_resume = clean_text(resume_text)

    found_skills = []

    aliases = {
        "Machine Learning": ["machine learning", "ml"],
        "Deep Learning": ["deep learning"],
        "scikit-learn": ["scikit-learn", "sklearn"],
        "Hugging Face": ["hugging face", "huggingface"],
        "Power BI": ["power bi", "powerbi"],
        "API": ["api", "apis"],
    }

    for skill in skills_df["skill"].dropna():
        skill = str(skill)

        variations = aliases.get(skill, [skill.lower()])

        for variation in variations:
            pattern = (
                r"(?<![a-z0-9+#.])"
                + re.escape(variation.lower())
                + r"(?![a-z0-9+#.])"
            )

            if re.search(pattern, cleaned_resume):
                found_skills.append(skill)
                break

    return sorted(set(found_skills))