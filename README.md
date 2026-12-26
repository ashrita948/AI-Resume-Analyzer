# AI Resume Analyzer and Job Recommendation System

## 1. Project Overview

The AI Resume Analyzer and Job Recommendation System is a
Python-based application that analyzes resumes and recommends
suitable job roles based on technical skills.

The system uses Natural Language Processing (NLP), TF-IDF,
cosine similarity, and Gemini AI to provide resume analysis,
skill-gap identification, and personalized learning roadmaps.

## 2. Project Objectives

- Extract text from PDF and DOCX resumes.
- Identify technical skills from resumes.
- Compare resume skills with job requirements.
- Calculate resume-to-role match scores.
- Recommend the top three suitable job roles.
- Identify missing skills.
- Generate personalized learning roadmaps.
- Provide AI-powered career guidance using Gemini.

## 3. Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- TF-IDF
- Cosine Similarity
- Gemini API
- pypdf
- python-docx
- Regular Expressions

## 4. Project Modules

### Resume Parser
Extracts text from PDF and DOCX resumes.

### Text Cleaner
Removes unnecessary symbols and spaces from extracted text.

### Skill Extractor
Identifies technical skills using keyword matching.

### Job Matcher
Compares extracted skills with job requirements and
calculates matching scores.

### Roadmap Generator
Generates a learning roadmap based on missing skills.

### Gemini Analyzer
Uses Gemini AI to generate personalized career guidance,
resume improvement suggestions, and learning recommendations.

### Streamlit Dashboard
Provides an interactive interface for uploading resumes
and viewing analysis results.

## 5. Job Roles Supported

1. Data Analyst
2. Machine Learning Engineer
3. AI Engineer
4. NLP Engineer
5. Computer Vision Engineer

## 6. Working Process/ Workflow

1. User uploads a PDF or DOCX resume.
2. The application extracts resume text.
3. The extracted text is cleaned.
4. Technical skills are identified.
5. Skills are compared with job-role requirements.
6. Skill-coverage scores are calculated.
7. The top three job roles are recommended.
8. Missing skills are identified.
9. A learning roadmap is generated.
10. Gemini AI provides additional career guidance.


## 7. Matching Techniques

### Skill Coverage

Skill Coverage = (Matched Skills / Required Skills) × 100

This percentage measures how many required skills were
detected in the resume.

### TF-IDF

TF-IDF converts text into numerical vectors based on
term frequency and inverse document frequency.

### Cosine Similarity

Cosine similarity measures the similarity between
the resume's extracted skills and job requirements.

The application displays TF-IDF text similarity separately
from the skill-coverage score.

## 8.Usage Instructions

1. Open the Streamlit application.
2. Upload a resume in PDF or DOCX format.
3. Select the desired job role.
4. View the extracted technical skills.
5. Check the resume match score.
6. View the top three recommended job roles.
7. Identify missing skills.
8. View the learning roadmap.
9. Click "Generate AI Feedback" for Gemini recommendations.
10. Download the resume analysis report.


## 9. Expected Output

The application displays:

- Extracted technical skills
- Top three recommended job roles
- Required skill-coverage percentage
- TF-IDF text-similarity percentage
- Missing skills
- Learning roadmap
- Gemini AI career guidance
- Downloadable text analysis report

## 10. Limitations

- Keyword matching may miss skills written differently.
- Image-only PDF resumes may require OCR.
- Match scores are estimates, not hiring probabilities.
- Job-role requirements are based on a small sample dataset.
- Gemini-generated recommendations may require verification.
- The system should not be used for automatic hiring decisions.


## 11. Responsible AI

The application is intended for educational career guidance.

It should not use gender, age, religion, nationality,
disability, or other protected personal characteristics
to determine job suitability.

Uploaded resumes should be handled securely.

## 12. Conclusion

The AI Resume Analyzer and Job Recommendation System
helps students understand their technical skills,
explore suitable job roles, identify skill gaps,
and plan their learning.

By combining NLP techniques with Gemini AI,
the application provides useful educational
career guidance.