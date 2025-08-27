import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load the API key from .env file
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


def analyse_resume_gemini(resume_text, job_description):
    prompt = f"""
    You are an AI hiring assistant. Given the following job description and resume content,
    analyze how well the candidate fits the role. Provide:
    - A matching score out of 100
    - Summary of the candidate's strengths
    - Any missing qualifications
    - A final recommendation (e.g., "Recommended for interview", "Needs more experience", etc.)

    Job Description:
    {job_description}

    Resume:
    {resume_text}
    """

    model = genai.GenerativeModel("gemini-pro")
    response = model.generate_content(prompt)
    return response.text
