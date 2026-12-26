import os

from dotenv import load_dotenv
from google import genai


load_dotenv()


def analyze_with_gemini(
    extracted_skills,
    target_role,
    matched_skills,
    missing_skills
):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    client = genai.Client(api_key=api_key)

    prompt = f"""
    You are an educational career guidance assistant.

    Target job role:
    {target_role}

    Skills detected in the resume:
    {extracted_skills}

    Matched skills:
    {matched_skills}

    Skills not detected:
    {missing_skills}

    Provide:

    1. A brief assessment of the candidate's technical skills.
    2. Suggestions for improving the resume.
    3. A practical four-week learning roadmap.
    4. Three beginner-friendly project ideas.
    5. Recommended topics and resources to study.

    Rules:
    - Do not invent qualifications or experience.
    - Do not assume missing keywords prove missing ability.
    - Do not make hiring or rejection decisions.
    - Focus only on job-related skills.
    - Keep the explanation simple and student-friendly.
    """

    try:
        response = client.models.generate_content(
            model=os.getenv(
                "GEMINI_MODEL",
                "gemini-3.5-flash-lite"
            ),
            contents=prompt
        )

        return response.text or "No feedback was generated."

    finally:
        client.close()